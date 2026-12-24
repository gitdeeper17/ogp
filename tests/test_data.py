import sys, pathlib, tempfile, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pytest

from ogp_pilot.data import (
    EPS_TOL, PRE_MIN, PRE_MAX,
    LAMBDA_WEAK, LAMBDA_STRONG, Q_WEAK, Q_STRONG, TAU_M,
    sample_quantum, sample_classical,
    depolarize, bitflip_arc,
    bures_from_bloch, hellinger_from_arc,
    make_pair_indices, build_pairs,
    make_seed_bundle, DatasetConfig, build_datasets,
    save_datasets, write_seed_log,
)


# ---------- sampling ----------

def test_quantum_radius_range():
    r = sample_quantum(1000, seed=0)
    norms = np.linalg.norm(r, axis=1)
    assert norms.min() >= PRE_MIN - 1e-12
    assert norms.max() <= PRE_MAX + 1e-12
    assert 0.5 * (PRE_MIN + PRE_MAX) - 0.05 < norms.mean() < 0.5 * (PRE_MIN + PRE_MAX) + 0.05


def test_classical_arc_and_range():
    u = sample_classical(1000, seed=0)
    norms = np.linalg.norm(u, axis=1)
    assert np.allclose(norms, 1.0, atol=1e-9)
    p = u[:, 0] ** 2
    s = 2.0 * p - 1.0
    abs_s = np.abs(s)
    assert np.all(abs_s >= PRE_MIN - 1e-12)
    assert np.all(abs_s <= PRE_MAX + 1e-12)


# ---------- channels ----------

def test_depolarize_convention():
    r = np.array([[0.0, 0.0, 1.0], [0.6, 0.0, 0.0]])
    rw = depolarize(r, LAMBDA_WEAK)
    rs = depolarize(r, LAMBDA_STRONG)
    assert np.allclose(np.linalg.norm(rw, axis=1), [0.95, 0.95 * 0.6])
    assert np.allclose(np.linalg.norm(rs, axis=1), [0.60, 0.60 * 0.6])


def test_post_channel_radius_ranges():
    r = sample_quantum(5000, seed=1)
    rw = depolarize(r, LAMBDA_WEAK)
    rs = depolarize(r, LAMBDA_STRONG)
    nw = np.linalg.norm(rw, axis=1)
    ns = np.linalg.norm(rs, axis=1)
    assert nw.min() >= 0.855 - 1e-9 and nw.max() <= 0.95 + 1e-9
    assert ns.min() >= 0.54 - 1e-9 and ns.max() <= 0.60 + 1e-9


def test_bitflip_matches_depolarize_on_diagonal():
    u = sample_classical(2000, seed=2)
    p = u[:, 0] ** 2
    s = 2.0 * p - 1.0
    r_equiv = np.stack([np.zeros_like(s), np.zeros_like(s), s], axis=1)

    def s_from_arc(arc):
        p_post = arc[:, 0] ** 2
        return 2.0 * p_post - 1.0

    uw = bitflip_arc(u, Q_WEAK)
    us = bitflip_arc(u, Q_STRONG)
    rw = depolarize(r_equiv, LAMBDA_WEAK)
    rs = depolarize(r_equiv, LAMBDA_STRONG)

    assert np.allclose(s_from_arc(uw), rw[:, 2], atol=1e-12)
    assert np.allclose(s_from_arc(us), rs[:, 2], atol=1e-12)


# ---------- distances ----------

def test_bures_known_pairs():
    r0 = np.array([[0.0, 0.0, 1.0]])
    r1 = np.array([[0.0, 0.0, -1.0]])
    d = bures_from_bloch(r0, r1)[0]
    assert abs(d - np.sqrt(2.0)) < 1e-12

    rp = np.array([[1.0, 0.0, 0.0]])
    d2 = bures_from_bloch(r0, rp)[0]
    assert abs(d2 - np.sqrt(2.0 - np.sqrt(2.0))) < 1e-12

    assert bures_from_bloch(r0, r0)[0] < 1e-15


def test_bures_equals_hellinger_on_diagonal():
    rng = np.random.default_rng(0)
    for _ in range(50):
        p1 = rng.uniform(0, 1)
        p2 = rng.uniform(0, 1)
        s1, s2 = 2 * p1 - 1, 2 * p2 - 1
        r1 = np.array([[0.0, 0.0, s1]])
        r2 = np.array([[0.0, 0.0, s2]])
        u1 = np.array([[np.sqrt(p1), np.sqrt(1 - p1)]])
        u2 = np.array([[np.sqrt(p2), np.sqrt(1 - p2)]])
        db = bures_from_bloch(r1, r2)[0]
        dh = hellinger_from_arc(u1, u2)[0]
        assert abs(db - dh) < 1e-12


def test_bures_symmetry():
    r = sample_quantum(200, seed=3)
    a = r[0:1]; b = r[1:2]
    assert abs(bures_from_bloch(a, b)[0] - bures_from_bloch(b, a)[0]) < 1e-12


# ---------- pair construction ----------

def test_make_pair_indices_valid():
    i, j = make_pair_indices(100, 1000, seed=4)
    assert (i != j).all()
    assert i.min() >= 0 and i.max() < 100
    assert j.min() >= 0 and j.max() < 100


def test_contraction_nonnegative():
    r = sample_quantum(500, seed=5)
    i, j = make_pair_indices(500, 5000, seed=6)
    for lam in (LAMBDA_WEAK, LAMBDA_STRONG):
        rr = depolarize(r, lam)
        D_pre = bures_from_bloch(r[i], r[j])
        D_post = bures_from_bloch(rr[i], rr[j])
        m = D_pre - D_post
        assert (m >= -EPS_TOL).all(), f"m has negative values: min={m.min()}"


def test_build_pairs_keys():
    r = sample_quantum(500, seed=7)
    d = build_pairs(r, lambda x: depolarize(x, LAMBDA_WEAK),
                    bures_from_bloch, 1000, pair_seed=8)
    for k in ("i", "j", "D_pre", "D_post", "m", "pass_tau_m"):
        assert k in d
    assert d["D_pre"].shape == (1000,)
    assert d["m"].shape == (1000,)
    assert d["pass_tau_m"].dtype == bool


# ---------- seeds ----------

def test_seed_bundle_matches_model_derivation():
    b = make_seed_bundle(123)
    b2 = make_seed_bundle(123)
    assert b == b2
    assert len({b.q_data_seed, b.c_data_seed, b.q_model_seed, b.c_model_seed}) == 4


# ---------- dataset assembly ----------

def test_dataset_shapes_and_ranges_smoke():
    cfg = DatasetConfig(
        n_train_states=200, n_val_states=50, n_test_states=100, n_id_states=100,
        n_train_pairs=500, n_val_pairs=100, n_test_pairs=200, n_id_pairs=100,
        base_seed=42,
    )
    d = build_datasets(cfg)

    assert d["q_train"].shape == (200, 3)
    assert d["c_train"].shape == (200, 2)
    assert d["q_train_pairs__D_pre"].shape == (500,)
    assert d["c_test_B2_pairs__D_post"].shape == (200,)

    for prefix in ("q_test_B1_pairs", "q_test_B2_pairs",
                   "c_test_B1_pairs", "c_test_B2_pairs",
                   "q_train_pairs", "c_train_pairs"):
        m = d[f"{prefix}__m"]
        assert (m >= -EPS_TOL).all(), f"{prefix} has m<0: min={m.min()}"


def test_dataset_id_channel_m_is_zero():
    cfg = DatasetConfig(
        n_train_states=100, n_val_states=50, n_test_states=100, n_id_states=100,
        n_train_pairs=100, n_val_pairs=100, n_test_pairs=100, n_id_pairs=300,
        base_seed=7,
    )
    d = build_datasets(cfg)
    assert np.allclose(d["q_id_pairs__m"], 0.0, atol=1e-9)
    assert np.allclose(d["c_id_pairs__m"], 0.0, atol=1e-9)


def test_dataset_save_and_load(tmp_path):
    cfg = DatasetConfig(
        n_train_states=50, n_val_states=20, n_test_states=50, n_id_states=50,
        n_train_pairs=50, n_val_pairs=20, n_test_pairs=50, n_id_pairs=50,
        base_seed=99,
    )
    d = build_datasets(cfg)
    p = save_datasets(d, str(tmp_path))
    assert os.path.exists(p)
    z = np.load(p, allow_pickle=True)
    for k in ("q_train", "c_train", "q_train_pairs__D_pre", "meta_version"):
        assert k in z.files


def test_seed_log_written(tmp_path):
    cfg = DatasetConfig(base_seed=123)
    p = write_seed_log(cfg, str(tmp_path))
    assert os.path.exists(p)
    with open(p) as f:
        text = f.read()
    for k in ("base_seed", "q_data_seed", "c_data_seed",
              "lambda_weak", "lambda_strong", "tau_m", "epsilon"):
        assert k in text
