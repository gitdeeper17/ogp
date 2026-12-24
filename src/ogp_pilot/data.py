"""
data.py — state sampling, channels, distances, pair construction.
Frozen spec: v1.3-minimal.

Ranges (frozen):
  pre  : [0.90, 1.00]   (both quantum r and classical |s|)
  B1   : [0.855, 0.95]  (lambda=0.05 / q=0.025)
  B2   : [0.54, 0.60]   (lambda=0.40 / q=0.20)

Numerical tolerances:
  - m >= -EPS_TOL
  - D_pre >= 0, D_post >= 0
  - F_sq clipped to [0, 1]
"""
from __future__ import annotations
import csv
import os
from dataclasses import asdict, dataclass, field
from typing import Callable, Dict, Tuple

import numpy as np

EPS_TOL = 1e-9

# ---------------- frozen constants ----------------

PRE_MIN = 0.90
PRE_MAX = 1.00

LAMBDA_WEAK = 0.05
LAMBDA_STRONG = 0.40
Q_WEAK = 0.025
Q_STRONG = 0.20

TAU_M = 0.02
EPSILON = 0.02

# ---------------- sampling ----------------


def sample_quantum(n: int, seed: int,
                   r_min: float = PRE_MIN, r_max: float = PRE_MAX) -> np.ndarray:
    """Uniform direction on S^2, radius uniform in [r_min, r_max].
    Returns Bloch vectors (n, 3)."""
    rng = np.random.default_rng(int(seed))
    cos_theta = rng.uniform(-1.0, 1.0, size=n)
    sin_theta = np.sqrt(np.clip(1.0 - cos_theta * cos_theta, 0.0, 1.0))
    phi = rng.uniform(0.0, 2.0 * np.pi, size=n)
    r = rng.uniform(r_min, r_max, size=n)
    x = r * sin_theta * np.cos(phi)
    y = r * sin_theta * np.sin(phi)
    z = r * cos_theta
    return np.stack([x, y, z], axis=1).astype(np.float64)


def sample_classical(n: int, seed: int,
                     s_min: float = PRE_MIN, s_max: float = PRE_MAX) -> np.ndarray:
    """Uniform s in [-1,-s_min] U [s_min,1], returned as arc embedding
    u(p) = (sqrt(p), sqrt(1-p)), with p = (1+s)/2. Returns (n, 2)."""
    rng = np.random.default_rng(int(seed))
    signs = rng.integers(0, 2, size=n)
    mag = rng.uniform(s_min, s_max, size=n)
    s = np.where(signs == 0, -mag, mag)
    p = (1.0 + s) / 2.0
    return np.stack([np.sqrt(p), np.sqrt(1.0 - p)], axis=1).astype(np.float64)


# ---------------- channels ----------------


def depolarize(r: np.ndarray, lam: float) -> np.ndarray:
    return r * (1.0 - lam)


def bitflip_arc(u: np.ndarray, q: float) -> np.ndarray:
    p = u[:, 0] ** 2
    s = 2.0 * p - 1.0
    s_post = (1.0 - 2.0 * q) * s
    p_post = (1.0 + s_post) / 2.0
    return np.stack([np.sqrt(p_post), np.sqrt(1.0 - p_post)], axis=1)


# ---------------- distances ----------------


def bures_from_bloch(r1: np.ndarray, r2: np.ndarray) -> np.ndarray:
    dot = (r1 * r2).sum(axis=-1)
    n1 = (r1 * r1).sum(axis=-1)
    n2 = (r2 * r2).sum(axis=-1)
    F_sq = 0.5 * (1.0 + dot + np.sqrt(np.clip((1.0 - n1) * (1.0 - n2), 0.0, None)))
    F_sq = np.clip(F_sq, 0.0, 1.0)
    return np.sqrt(np.clip(2.0 - 2.0 * np.sqrt(F_sq), 0.0, None))


def hellinger_from_arc(u1: np.ndarray, u2: np.ndarray) -> np.ndarray:
    inner = (u1 * u2).sum(axis=-1)
    return np.sqrt(np.clip(2.0 - 2.0 * inner, 0.0, None))


# ---------------- pair construction ----------------


def make_pair_indices(n_states: int, n_pairs: int, seed: int) -> Tuple[np.ndarray, np.ndarray]:
    """Random pairs (i, j) with i != j, uniform without replacement per draw."""
    rng = np.random.default_rng(int(seed))
    i = rng.integers(0, n_states, size=n_pairs)
    j = rng.integers(0, n_states - 1, size=n_pairs)
    j = np.where(j >= i, j + 1, j)
    return i.astype(np.int64), j.astype(np.int64)


def build_pairs(pre_states: np.ndarray,
                post_fn: Callable[[np.ndarray], np.ndarray],
                distance_fn: Callable[[np.ndarray, np.ndarray], np.ndarray],
                n_pairs: int,
                pair_seed: int) -> Dict[str, np.ndarray]:
    """Construct random pairs, compute D_pre, D_post, m, pass_tau_m."""
    i, j = make_pair_indices(pre_states.shape[0], n_pairs, pair_seed)
    pre_i, pre_j = pre_states[i], pre_states[j]
    post_states = post_fn(pre_states)
    post_i, post_j = post_states[i], post_states[j]

    D_pre = distance_fn(pre_i, pre_j)
    D_post = distance_fn(post_i, post_j)
    m = D_pre - D_post
    return {
        "i": i, "j": j,
        "D_pre": D_pre,
        "D_post": D_post,
        "m": m,
        "pass_tau_m": (m >= TAU_M - EPS_TOL),
    }


# ---------------- seed bundle (mirror of model.py) ----------------


@dataclass(frozen=True)
class SeedBundle:
    base_seed: int
    q_data_seed: int
    c_data_seed: int
    q_model_seed: int
    c_model_seed: int


def make_seed_bundle(base_seed: int) -> SeedBundle:
    """MUST match model.make_seed_bundle."""
    ss = np.random.SeedSequence(int(base_seed))
    vals = [int(c.generate_state(1, dtype=np.uint32)[0]) for c in ss.spawn(4)]
    return SeedBundle(
        base_seed=int(base_seed),
        q_data_seed=vals[0], c_data_seed=vals[1],
        q_model_seed=vals[2], c_model_seed=vals[3],
    )


# ---------------- dataset assembly ----------------


@dataclass
class DatasetConfig:
    n_train_states: int = 200_000
    n_val_states: int = 20_000
    n_test_states: int = 50_000
    n_id_states: int = 50_000
    n_train_pairs: int = 200_000
    n_val_pairs: int = 20_000
    n_test_pairs: int = 50_000
    n_id_pairs: int = 50_000
    base_seed: int = 1_300_000
    seed_offset_train: int = 0
    seed_offset_val: int = 1
    seed_offset_test: int = 2
    seed_offset_id: int = 3
    seed_offset_pairs: int = 100
    version: str = "v1.3-minimal"


def _derive_seed(bundle: SeedBundle, offset: int) -> int:
    # deterministic sub-seed from a parent seed + integer offset
    ss = np.random.SeedSequence([bundle.q_data_seed, int(offset)])
    return int(ss.generate_state(1, dtype=np.uint32)[0])


def _derive_seed_c(bundle: SeedBundle, offset: int) -> int:
    ss = np.random.SeedSequence([bundle.c_data_seed, int(offset)])
    return int(ss.generate_state(1, dtype=np.uint32)[0])


def build_datasets(cfg: DatasetConfig) -> Dict[str, np.ndarray]:
    """Generate the full frozen dataset (quantum + classical branches)."""
    b = make_seed_bundle(cfg.base_seed)

    out: Dict[str, np.ndarray] = {}

    # --- state pools ---
    out["q_train"] = sample_quantum(cfg.n_train_states,
                                    _derive_seed(b, cfg.seed_offset_train))
    out["q_val"] = sample_quantum(cfg.n_val_states,
                                  _derive_seed(b, cfg.seed_offset_val))
    out["q_test"] = sample_quantum(cfg.n_test_states,
                                   _derive_seed(b, cfg.seed_offset_test))
    out["q_id"] = sample_quantum(cfg.n_id_states,
                                 _derive_seed(b, cfg.seed_offset_id))

    out["c_train"] = sample_classical(cfg.n_train_states,
                                      _derive_seed_c(b, cfg.seed_offset_train))
    out["c_val"] = sample_classical(cfg.n_val_states,
                                    _derive_seed_c(b, cfg.seed_offset_val))
    out["c_test"] = sample_classical(cfg.n_test_states,
                                     _derive_seed_c(b, cfg.seed_offset_test))
    out["c_id"] = sample_classical(cfg.n_id_states,
                                   _derive_seed_c(b, cfg.seed_offset_id))

    # --- quantum pairs ---
    q_pairs_train = build_pairs(
        out["q_train"], lambda r: depolarize(r, LAMBDA_WEAK),
        bures_from_bloch, cfg.n_train_pairs,
        _derive_seed(b, cfg.seed_offset_pairs + 0),
    )
    q_pairs_val = build_pairs(
        out["q_val"], lambda r: depolarize(r, LAMBDA_WEAK),
        bures_from_bloch, cfg.n_val_pairs,
        _derive_seed(b, cfg.seed_offset_pairs + 1),
    )
    q_pairs_test_B1 = build_pairs(
        out["q_test"], lambda r: depolarize(r, LAMBDA_WEAK),
        bures_from_bloch, cfg.n_test_pairs,
        _derive_seed(b, cfg.seed_offset_pairs + 2),
    )
    q_pairs_test_B2 = build_pairs(
        out["q_test"], lambda r: depolarize(r, LAMBDA_STRONG),
        bures_from_bloch, cfg.n_test_pairs,
        _derive_seed(b, cfg.seed_offset_pairs + 3),
    )
    q_pairs_id = build_pairs(
        out["q_id"], lambda r: r,  # identity channel (no change)
        bures_from_bloch, cfg.n_id_pairs,
        _derive_seed(b, cfg.seed_offset_pairs + 4),
    )

    # --- classical pairs ---
    c_pairs_train = build_pairs(
        out["c_train"], lambda u: bitflip_arc(u, Q_WEAK),
        hellinger_from_arc, cfg.n_train_pairs,
        _derive_seed_c(b, cfg.seed_offset_pairs + 0),
    )
    c_pairs_val = build_pairs(
        out["c_val"], lambda u: bitflip_arc(u, Q_WEAK),
        hellinger_from_arc, cfg.n_val_pairs,
        _derive_seed_c(b, cfg.seed_offset_pairs + 1),
    )
    c_pairs_test_B1 = build_pairs(
        out["c_test"], lambda u: bitflip_arc(u, Q_WEAK),
        hellinger_from_arc, cfg.n_test_pairs,
        _derive_seed_c(b, cfg.seed_offset_pairs + 2),
    )
    c_pairs_test_B2 = build_pairs(
        out["c_test"], lambda u: bitflip_arc(u, Q_STRONG),
        hellinger_from_arc, cfg.n_test_pairs,
        _derive_seed_c(b, cfg.seed_offset_pairs + 3),
    )
    c_pairs_id = build_pairs(
        out["c_id"], lambda u: u,  # identity
        hellinger_from_arc, cfg.n_id_pairs,
        _derive_seed_c(b, cfg.seed_offset_pairs + 4),
    )

    # --- flatten into single dict ---
    def _pack(prefix: str, d: Dict[str, np.ndarray]):
        for k, v in d.items():
            out[f"{prefix}__{k}"] = v

    _pack("q_train_pairs", q_pairs_train)
    _pack("q_val_pairs", q_pairs_val)
    _pack("q_test_B1_pairs", q_pairs_test_B1)
    _pack("q_test_B2_pairs", q_pairs_test_B2)
    _pack("q_id_pairs", q_pairs_id)

    _pack("c_train_pairs", c_pairs_train)
    _pack("c_val_pairs", c_pairs_val)
    _pack("c_test_B1_pairs", c_pairs_test_B1)
    _pack("c_test_B2_pairs", c_pairs_test_B2)
    _pack("c_id_pairs", c_pairs_id)

    # --- metadata ---
    out["meta_version"] = np.array(cfg.version)
    out["meta_base_seed"] = np.array(cfg.base_seed, dtype=np.int64)
    out["meta_q_data_seed"] = np.array(b.q_data_seed, dtype=np.int64)
    out["meta_c_data_seed"] = np.array(b.c_data_seed, dtype=np.int64)

    return out


def save_datasets(data: Dict[str, np.ndarray], out_dir: str) -> str:
    """Save datasets to data.npz under out_dir; return path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "data.npz")
    np.savez_compressed(path, **data)
    return path


def write_seed_log(cfg: DatasetConfig, out_dir: str) -> str:
    """Write the seed log (CSV) for reproducibility."""
    os.makedirs(out_dir, exist_ok=True)
    b = make_seed_bundle(cfg.base_seed)
    path = os.path.join(out_dir, "seed_log.csv")
    rows = [
        {"key": "base_seed", "value": cfg.base_seed},
        {"key": "q_data_seed", "value": b.q_data_seed},
        {"key": "c_data_seed", "value": b.c_data_seed},
        {"key": "q_model_seed", "value": b.q_model_seed},
        {"key": "c_model_seed", "value": b.c_model_seed},
        {"key": "version", "value": cfg.version},
        {"key": "pre_radius_min", "value": PRE_MIN},
        {"key": "pre_radius_max", "value": PRE_MAX},
        {"key": "lambda_weak", "value": LAMBDA_WEAK},
        {"key": "lambda_strong", "value": LAMBDA_STRONG},
        {"key": "q_weak", "value": Q_WEAK},
        {"key": "q_strong", "value": Q_STRONG},
        {"key": "tau_m", "value": TAU_M},
        {"key": "epsilon", "value": EPSILON},
    ]
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["key", "value"])
        w.writeheader()
        w.writerows(rows)
    return path


__all__ = [
    "EPS_TOL", "PRE_MIN", "PRE_MAX",
    "LAMBDA_WEAK", "LAMBDA_STRONG", "Q_WEAK", "Q_STRONG",
    "TAU_M", "EPSILON",
    "sample_quantum", "sample_classical",
    "depolarize", "bitflip_arc",
    "bures_from_bloch", "hellinger_from_arc",
    "make_pair_indices", "build_pairs",
    "SeedBundle", "make_seed_bundle",
    "DatasetConfig", "build_datasets", "save_datasets", "write_seed_log",
]
