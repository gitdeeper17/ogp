"""
train.py — training loop for Operational Geometry Preservation (v1.3-minimal).

PyTorch; intended for Google Colab.
Reads frozen config from configs/v1.3-minimal.yaml and preregistration.md.

Usage (Colab):
    python src/train.py --seed-index 0
    python src/train.py --all-seeds
    python src/train.py --all-seeds --latent-dim 8
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time

import numpy as np
import torch
import torch.nn as nn

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from model import StateEncoder, pair_distance, make_seed_bundle   # noqa: E402
from data import DatasetConfig, build_datasets, save_datasets     # noqa: E402
from data import depolarize, bitflip_arc, LAMBDA_WEAK, LAMBDA_STRONG  # noqa: E402

HIDDEN_DIM = 128
LATENT_DIM_DEFAULT = 8
BATCH_PAIRS = 1024
LR = 1e-3
MAX_EPOCHS = 300
PATIENCE = 20
N_SEEDS = 15
BASE_SEED_START = 1_300_000


def _npz_path(run_dir: pathlib.Path) -> pathlib.Path:
    return run_dir / "data.npz"


def load_or_build_datasets(base_seed: int, run_dir: pathlib.Path):
    p = _npz_path(run_dir)
    if p.exists():
        z = np.load(p, allow_pickle=True)
        return {k: z[k] for k in z.files}
    cfg = DatasetConfig(base_seed=base_seed)
    data = build_datasets(cfg)
    run_dir.mkdir(parents=True, exist_ok=True)
    save_datasets(data, str(run_dir))
    return data


def _to_tensor(x: np.ndarray) -> torch.Tensor:
    return torch.from_numpy(np.ascontiguousarray(x)).float()


def train_one(system: str, data: dict, base_seed: int, latent_dim: int,
              out_dir: pathlib.Path, device: str = "cpu") -> dict:
    if system == "q":
        input_dim = 3
        train_states = data["q_train"]
        val_states = data["q_val"]
        test_states = data["q_test"]
        id_states = data["q_id"]
        tr_i = data["q_train_pairs__i"]
        tr_j = data["q_train_pairs__j"]
        tr_Dt = data["q_train_pairs__D_post"]
        va_i = data["q_val_pairs__i"]
        va_j = data["q_val_pairs__j"]
        va_Dt = data["q_val_pairs__D_post"]
    elif system == "c":
        input_dim = 2
        train_states = data["c_train"]
        val_states = data["c_val"]
        test_states = data["c_test"]
        id_states = data["c_id"]
        tr_i = data["c_train_pairs__i"]
        tr_j = data["c_train_pairs__j"]
        tr_Dt = data["c_train_pairs__D_post"]
        va_i = data["c_val_pairs__i"]
        va_j = data["c_val_pairs__j"]
        va_Dt = data["c_val_pairs__D_post"]
    else:
        raise ValueError(system)

    bundle = make_seed_bundle(base_seed)
    model_seed = bundle.q_model_seed if system == "q" else bundle.c_model_seed

    torch.manual_seed(model_seed)
    model = StateEncoder(input_dim=input_dim, latent_dim=latent_dim,
                         hidden_dim=HIDDEN_DIM, seed=model_seed).to(device)
    opt = torch.optim.Adam(model.parameters(), lr=LR)
    loss_fn = nn.MSELoss()

    X_train = _to_tensor(train_states).to(device)
    X_val = _to_tensor(val_states).to(device)
    X_test = _to_tensor(test_states).to(device)
    X_id = _to_tensor(id_states).to(device)

    tr_i_t = torch.from_numpy(tr_i).long().to(device)
    tr_j_t = torch.from_numpy(tr_j).long().to(device)
    tr_Dt_t = _to_tensor(tr_Dt).to(device)
    va_i_t = torch.from_numpy(va_i).long().to(device)
    va_j_t = torch.from_numpy(va_j).long().to(device)
    va_Dt_t = _to_tensor(va_Dt).to(device)

    n_train = tr_i_t.shape[0]
    rng = np.random.default_rng(base_seed + 999)

    best_val = float("inf")
    best_state = None
    no_improve = 0
    history = []

    for epoch in range(1, MAX_EPOCHS + 1):
        model.train()
        perm = rng.permutation(n_train)
        losses = []
        for start in range(0, n_train, BATCH_PAIRS):
            idx = perm[start:start + BATCH_PAIRS]
            bi = tr_i_t[idx]; bj = tr_j_t[idx]; dt = tr_Dt_t[idx]
            zi = model(X_train[bi]); zj = model(X_train[bj])
            pred = pair_distance(zi, zj)
            loss = loss_fn(pred, dt)
            opt.zero_grad(); loss.backward(); opt.step()
            losses.append(loss.item())

        model.eval()
        with torch.no_grad():
            vzi = model(X_val[va_i_t]); vzj = model(X_val[va_j_t])
            val_loss = loss_fn(pair_distance(vzi, vzj), va_Dt_t).item()

        history.append({"epoch": epoch,
                        "train_loss": float(np.mean(losses)),
                        "val_loss": float(val_loss)})

        if val_loss < best_val - 1e-6:
            best_val = val_loss
            best_state = {k: v.detach().cpu().clone()
                          for k, v in model.state_dict().items()}
            no_improve = 0
        else:
            no_improve += 1
            if no_improve >= PATIENCE:
                break

    if best_state is not None:
        model.load_state_dict(best_state)

    out_dir.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), out_dir / "model.pt")
    with open(out_dir / "history.json", "w") as f:
        json.dump(history, f)

    model.eval()
    with torch.no_grad():
        Z_train = model(X_train).cpu().numpy()
        Z_val = model(X_val).cpu().numpy()
        Z_test = model(X_test).cpu().numpy()
        Z_id = model(X_id).cpu().numpy()
        # post-channel test latents (B1 weak, B2 strong)
        if system == 'q':
            post_B1 = depolarize(test_states, LAMBDA_WEAK)
            post_B2 = depolarize(test_states, LAMBDA_STRONG)
        else:
            post_B1 = bitflip_arc(test_states, 0.025)
            post_B2 = bitflip_arc(test_states, 0.20)
        X_B1 = _to_tensor(post_B1).to(device)
        X_B2 = _to_tensor(post_B2).to(device)
        Z_test_B1 = model(X_B1).cpu().numpy()
        Z_test_B2 = model(X_B2).cpu().numpy()

    np.savez_compressed(out_dir / "latents.npz",
                        Z_train=Z_train, Z_val=Z_val,
                        Z_test=Z_test, Z_id=Z_id,
                        Z_test_B1=Z_test_B1, Z_test_B2=Z_test_B2)

    return {
        "system": system,
        "base_seed": base_seed,
        "latent_dim": latent_dim,
        "model_seed": model_seed,
        "best_val_loss": best_val,
        "n_epochs": len(history),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-index", type=int, default=None)
    ap.add_argument("--all-seeds", action="store_true")
    ap.add_argument("--latent-dim", type=int, default=LATENT_DIM_DEFAULT)
    ap.add_argument("--system", choices=["q", "c", "both"], default="both")
    ap.add_argument("--device", default="cpu")
    args = ap.parse_args()

    systems = ["q", "c"] if args.system == "both" else [args.system]

    if args.all_seeds:
        indices = list(range(N_SEEDS))
    elif args.seed_index is not None:
        indices = [args.seed_index]
    else:
        raise SystemExit("Provide --seed-index b or --all-seeds")

    runs_root = ROOT / "runs"
    runs_root.mkdir(exist_ok=True)

    summary = []
    for b in indices:
        base_seed = BASE_SEED_START + b
        run_dir = runs_root / str(base_seed)
        data = load_or_build_datasets(base_seed, run_dir)
        for sysname in systems:
            out_dir = run_dir / sysname / f"d{args.latent_dim}" / f"seed_{b}"
            t0 = time.time()
            res = train_one(sysname, data, base_seed,
                            latent_dim=args.latent_dim,
                            out_dir=out_dir, device=args.device)
            res["wall_seconds"] = time.time() - t0
            summary.append(res)
            print(json.dumps(res))

    with open(runs_root / "train_summary.json", "w") as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
