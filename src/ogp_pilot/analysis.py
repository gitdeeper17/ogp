"""
analysis.py — v1.3-minimal (frozen spec).

Reads:
  runs/<base_seed>/data.npz                                  (from train.py)
  runs/<base_seed>/<q|c>/d<D>/seed_<b>/latents.npz           (Z_test, Z_test_B1, Z_test_B2)

Computes:
  D_f_pre, D_f_post from latents; D_true from data.npz
  e_pre, e_post, m, s_f
  P_viol_env (primary), V_mean (secondary)
  Wilcoxon one-sided on Delta_Q^(P)   (alpha = 0.05)
  TOST on Theta^(P) with delta = 0.02, bootstrap 10,000, CI 90%

No R_excess. No factor on D_H.
"""
from __future__ import annotations

import argparse
import csv
import json
import pathlib
import sys
from typing import Dict

import numpy as np
from scipy.stats import wilcoxon

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

TAU_M = 0.02
EPSILON = 0.02
DELTA = 0.02
N_SEEDS = 15
BASE_SEED_START = 1_300_000
PRIMARY_LATENT_DIM = 8
BOOT = 10_000
ALPHA = 0.05
BOOT_SEED = 12345


def _pair_dist(Z: np.ndarray, i: np.ndarray, j: np.ndarray) -> np.ndarray:
    d = Z[i] - Z[j]
    return np.sqrt(np.clip((d * d).sum(axis=-1), 0.0, None))


def _pairs_from_dnpz(data: Dict, system: str, tag: str):
    """Return (i, j, D_true_post) for tag in {'B1','B2'}."""
    prefix = "q" if system == "q" else "c"
    key_i = f"{prefix}_test_{tag}_pairs__i"
    key_j = f"{prefix}_test_{tag}_pairs__j"
    key_d = f"{prefix}_test_{tag}_pairs__D_post"
    return data[key_i], data[key_j], data[key_d]


def _compute_seed_branch(data: Dict,
                         lat: Dict,
                         system: str) -> Dict:
    """Compute B1 and B2 metrics for one system / one seed."""
    out = {}
    Z_pre = lat["Z_test"]
    Z_B1 = lat["Z_test_B1"]
    Z_B2 = lat["Z_test_B2"]

    for tag, Z_post in (("B1", Z_B1), ("B2", Z_B2)):
        i, j, D_true_post = _pairs_from_dnpz(data, system, tag)
        Df_pre = _pair_dist(Z_pre, i, j)
        Df_post = _pair_dist(Z_post, i, j)
        out[tag] = {
            "i": i, "j": j,
            "Df_pre": Df_pre,
            "Df_post": Df_post,
            "D_true_post": D_true_post,
        }
    return out


def _env_metrics(branch: Dict, D_true_pre: np.ndarray) -> Dict:
    """Given a branch (Df_pre, Df_post, D_true_post) + D_true_pre,
    compute P_viol_env, V_mean, and n_env."""
    Df_pre = branch["Df_pre"]
    Df_post = branch["Df_post"]
    D_true_post = branch["D_true_post"]

    e_pre = Df_pre - D_true_pre
    e_post = Df_post - D_true_post
    m = D_true_pre - D_true_post
    s_f = Df_post - Df_pre

    env = (m >= TAU_M) & (np.abs(e_pre) <= EPSILON) & (np.abs(e_post) <= EPSILON)
    n_env = int(env.sum())
    n_viol = int(((s_f > 0) & env).sum())
    P = (n_viol / n_env) if n_env > 0 else float("nan")
    V = float(np.maximum(0.0, s_f).mean())
    return {"P_viol_env": P, "V_mean": V, "n_env": n_env, "n_viol_env": n_viol}


def _bootstrap_ci(samples: np.ndarray, n_boot: int = BOOT,
                  seed: int = BOOT_SEED) -> tuple:
    rng = np.random.default_rng(seed)
    n = samples.size
    idx = rng.integers(0, n, size=(n_boot, n))
    means = samples[idx].mean(axis=1)
    lo, hi = np.percentile(means, [5, 95])
    return float(lo), float(hi)


def _wilcoxon_one_sided(x: np.ndarray, alpha: float = ALPHA) -> Dict:
    try:
        r = wilcoxon(x, alternative="greater")
        return {"stat": float(r.statistic), "p": float(r.pvalue),
                "alpha": alpha, "reject_H0": bool(r.pvalue < alpha)}
    except ValueError:
        return {"stat": float("nan"), "p": float("nan"),
                "alpha": alpha, "reject_H0": False}


def _tost(theta: np.ndarray, delta: float = DELTA,
          n_boot: int = BOOT, seed: int = BOOT_SEED) -> Dict:
    lo, hi = _bootstrap_ci(theta, n_boot=n_boot, seed=seed)
    return {"mean": float(theta.mean()),
            "ci90": [lo, hi],
            "delta": float(delta),
            "passes": bool(-delta < lo and hi < delta)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--latent-dim", type=int, default=PRIMARY_LATENT_DIM)
    args = ap.parse_args()
    D = args.latent_dim

    runs_root = ROOT / "runs"
    results_dir = ROOT / "results"
    results_dir.mkdir(exist_ok=True)

    per_seed = {"q": [], "c": []}

    for b in range(N_SEEDS):
        base_seed = BASE_SEED_START + b
        run_dir = runs_root / str(base_seed)

        data_path = run_dir / "data.npz"
        if not data_path.exists():
            raise FileNotFoundError(f"data.npz missing: {data_path}")
        data = dict(np.load(data_path, allow_pickle=True))

        for system in ("q", "c"):
            lat_path = run_dir / system / f"d{D}" / f"seed_{b}" / "latents.npz"
            if not lat_path.exists():
                raise FileNotFoundError(f"latents.npz missing: {lat_path}")
            lat = dict(np.load(lat_path, allow_pickle=True))

            branches = _compute_seed_branch(data, lat, system)

            # True pre distances for the same pair indices
            key_pre_post = None
            # data.npz has no *_D_pre directly; recompute from state pairs via data.distance.
            # We must recompute D_true_pre from states using the same distance function.
            # Import from data for consistency:
            from data import bures_from_bloch, hellinger_from_arc

            if system == "q":
                states_pre = data["q_test"]
                dist_fn = bures_from_bloch
            else:
                states_pre = data["c_test"]
                dist_fn = hellinger_from_arc

            seed_out = {}
            for tag in ("B1", "B2"):
                br = branches[tag]
                D_true_pre = dist_fn(states_pre[br["i"]], states_pre[br["j"]])
                seed_out[tag] = _env_metrics(br, D_true_pre)
            seed_out["seed"] = b
            per_seed[system].append(seed_out)

    # Build per-seed differences
    dQ, dC, th = [], [], []
    for b in range(N_SEEDS):
        qb = per_seed["q"][b]
        cb = per_seed["c"][b]
        dq = qb["B2"]["P_viol_env"] - qb["B1"]["P_viol_env"]
        dc = cb["B2"]["P_viol_env"] - cb["B1"]["P_viol_env"]
        dQ.append(dq); dC.append(dc); th.append(dq - dc)
    dQ = np.array(dQ); dC = np.array(dC); th = np.array(th)

    w = _wilcoxon_one_sided(dQ)
    tost = _tost(th)

    # Secondary descriptive (not tested)
    VdQ = np.array([
        per_seed["q"][b]["B2"]["V_mean"] - per_seed["q"][b]["B1"]["V_mean"]
        for b in range(N_SEEDS)
    ])
    VdC = np.array([
        per_seed["c"][b]["B2"]["V_mean"] - per_seed["c"][b]["B1"]["V_mean"]
        for b in range(N_SEEDS)
    ])

    result = {
        "latent_dim": D,
        "n_seeds": N_SEEDS,
        "base_seed_start": BASE_SEED_START,
        "thresholds": {"tau_m": TAU_M, "eps": EPSILON, "delta": DELTA},
        "Delta_Q": dQ.tolist(),
        "Delta_C": dC.tolist(),
        "Theta": th.tolist(),
        "wilcoxon": w,
        "tost": tost,
        "secondary_V_mean_Delta_Q": VdQ.tolist(),
        "secondary_V_mean_Delta_C": VdC.tolist(),
        "per_seed": per_seed,
    }

    with open(results_dir / "analysis.json", "w") as f:
        json.dump(result, f, indent=2)

    with open(results_dir / "summary.csv", "w", newline="") as f:
        wri = csv.writer(f)
        wri.writerow(["seed", "Delta_Q", "Delta_C", "Theta"])
        for b in range(N_SEEDS):
            wri.writerow([b, float(dQ[b]), float(dC[b]), float(th[b])])

    print(json.dumps({
        "wilcoxon": w,
        "tost": tost,
        "Delta_Q_mean": float(dQ.mean()),
        "Delta_C_mean": float(dC.mean()),
        "Theta_mean": float(th.mean()),
    }, indent=2))


if __name__ == "__main__":
    main()
