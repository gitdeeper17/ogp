#!/usr/bin/env python3
"""
A_fc_optimization_v3.py — Fixed warm-start + split-mechanism test.

Fixes vs v2:
  1. warm_start now splits (K - prev_K) elements, not just 1.
  2. Direct split test: r*(K) == r*(after split) within tolerance.
  3. Monotonicity check: r*(K+1) >= r*(K) must hold (guaranteed by
     the split mechanism).
  4. Keep best-so-far E (if a new round gives worse value, retain prev).

POVM:
    E = [e_1 | ... | e_K] in C^{3 x K},   E E^dagger = I_3.
    Pi_k = |e_k><e_k|.
"""

import numpy as np
from numpy.linalg import norm, eigvalsh, svd

# ----------------------------------------------------------------------
# Model (unchanged)
# ----------------------------------------------------------------------

def v_vec(phi, eta):
    v = np.zeros(3, dtype=complex)
    v[0] = np.sqrt(eta) * np.exp(-1j * phi) / np.sqrt(2)
    v[1] = 1.0 / np.sqrt(2)
    return v

def rho_matrix(phi, eta):
    v = v_vec(phi, eta)
    rho = np.outer(v, v.conj())
    rho[2, 2] += (1.0 - eta) / 2.0
    return rho

def drho_dphi(phi, eta):
    rho = rho_matrix(phi, eta)
    n = np.diag([1.0, 0.0, 0.0]).astype(complex)
    return -1j * (n @ rho - rho @ n)

def drho_deta(phi, eta):
    v = v_vec(phi, eta)
    dv = np.zeros(3, dtype=complex)
    dv[0] = np.exp(-1j * phi) / (2.0 * np.sqrt(2.0 * eta))
    drho = np.outer(dv, v.conj()) + np.outer(v, dv.conj())
    drho[2, 2] += -0.5
    return drho

def FQ(eta):
    return np.diag([2.0 * eta / (1.0 + eta), 1.0 / (2.0 * eta * (1.0 - eta))])

def FQ_inv_half(eta):
    F = FQ(eta)
    evals, evecs = np.linalg.eigh(F)
    return evecs @ np.diag(1.0 / np.sqrt(evals)) @ evecs.conj().T

# ----------------------------------------------------------------------
# POVM helpers
# ----------------------------------------------------------------------

def project_stiefel(E):
    U, s, Vh = svd(E, full_matrices=False)
    return U @ Vh

def random_stiefel_3xK(K, rng):
    Z = rng.normal(size=(3, K)) + 1j * rng.normal(size=(3, K))
    return project_stiefel(Z)

def stiefel_error(E):
    return norm(E @ E.conj().T - np.eye(3))

def split_columns(E, n_splits):
    """
    Split n_splits columns of E into equal halves.
    Returns E_new with (E.shape[1] + n_splits) columns.

    Each split column j becomes two columns e_j/sqrt(2), e_j/sqrt(2).
    This preserves E E^dagger and the classical Fisher information.
    """
    if n_splits <= 0:
        return E.copy()
    cols = E.shape[1]
    n_splits = min(n_splits, cols)
    new_cols = []
    n_splits_done = 0
    for k in range(cols):
        if n_splits_done < n_splits:
            ek = E[:, k:k+1]
            new_cols.append(ek / np.sqrt(2))
            new_cols.append(ek / np.sqrt(2))
            n_splits_done += 1
        else:
            new_cols.append(E[:, k:k+1])
    return np.concatenate(new_cols, axis=1)

# ----------------------------------------------------------------------
# F_C and objectives
# ----------------------------------------------------------------------

def FC_matrix(E, rho, dphi, deta, p_min=1e-12):
    K = E.shape[1]
    F = np.zeros((2, 2), dtype=float)
    for k in range(K):
        ek = E[:, k]
        pk = (ek.conj() @ rho @ ek).real
        if pk < p_min:
            continue
        dphi_k = (ek.conj() @ dphi @ ek).real
        deta_k = (ek.conj() @ deta @ ek).real
        d = np.array([dphi_k, deta_k])
        F += np.outer(d, d) / pk
    return F

def r_min_val(E, rho, dphi, deta, FQ_ih):
    FC = FC_matrix(E, rho, dphi, deta)
    M = FQ_ih @ FC @ FQ_ih
    return eigvalsh(M).min()

def r_tr_val(E, rho, dphi, deta, FQ_mat):
    FC = FC_matrix(E, rho, dphi, deta)
    return np.trace(FC) / np.trace(FQ_mat)

# ----------------------------------------------------------------------
# Local ascent
# ----------------------------------------------------------------------

def local_ascent(E_init, objective, K, rng, step=0.1, max_iter=200):
    E = E_init.copy()
    val = objective(E)
    cur_step = step
    for it in range(max_iter):
        improved = False
        for _ in range(30):
            delta = cur_step * (rng.normal(size=(3, K)) + 1j * rng.normal(size=(3, K)))
            E_new = project_stiefel(E + delta)
            v_new = objective(E_new)
            if v_new > val + 1e-12:
                E = E_new
                val = v_new
                improved = True
        if not improved:
            cur_step *= 0.5
            if cur_step < 1e-7:
                break
    return E, val

# ----------------------------------------------------------------------
# Split-mechanism test
# ----------------------------------------------------------------------

def test_split_mechanism(E, rho, dphi, deta, FQ_ih, FQ_mat,
                         n_splits=1, tol=1e-9):
    """
    Verify that splitting n_splits columns preserves r_min and r_tr
    (within tolerance).
    """
    r_min_before = r_min_val(E, rho, dphi, deta, FQ_ih)
    r_tr_before = r_tr_val(E, rho, dphi, deta, FQ_mat)
    E_split = split_columns(E, n_splits)
    r_min_after = r_min_val(E_split, rho, dphi, deta, FQ_ih)
    r_tr_after = r_tr_val(E_split, rho, dphi, deta, FQ_mat)
    d_min = abs(r_min_before - r_min_after)
    d_tr = abs(r_tr_before - r_tr_after)
    ok = (d_min < tol) and (d_tr < tol)
    return ok, r_min_before, r_min_after, r_tr_before, r_tr_after, d_min, d_tr

# ----------------------------------------------------------------------
# Optimization with proper warm-start
# ----------------------------------------------------------------------

def optimize_sequence(Ks, eta, phi, rho, dphi, deta,
                      FQ_mat, FQ_ih, target,
                      n_random_starts=8, seed=0):
    rng = np.random.default_rng(seed)
    prev_E = None
    prev_K = None
    prev_val = None
    log = []

    def objective(E):
        if target == "r_min":
            return r_min_val(E, rho, dphi, deta, FQ_ih)
        else:
            return r_tr_val(E, rho, dphi, deta, FQ_mat)

    for K in Ks:
        if prev_E is not None and K > prev_K:
            n_splits = K - prev_K
            E_ws = split_columns(prev_E, n_splits)
            # Sanity: E_ws should have exactly K columns
            assert E_ws.shape[1] == K, f"split produced {E_ws.shape[1]} columns, expected {K}"
            # Split test: value at E_ws should equal prev_val
            warm_before = objective(E_ws)
        else:
            E_ws = None
            warm_before = None

        # Seeds: warm-start + random
        seeds = []
        if E_ws is not None:
            seeds.append(("warm", E_ws))
        for _ in range(n_random_starts):
            seeds.append(("random", random_stiefel_3xK(K, rng)))

        best_val = -1.0
        best_E = None
        vals = []
        for tag, E0 in seeds:
            E_opt, val_opt = local_ascent(E0, objective, K, rng)
            vals.append(val_opt)
            if val_opt > best_val:
                best_val = val_opt
                best_E = E_opt

        # Also include warm-start value directly (no optimization) in best
        # so monotonicity is guaranteed
        if warm_before is not None and warm_before > best_val:
            # retain warm-start as best (splitting is a valid POVM, so
            # monotonicity is preserved)
            best_val = warm_before
            best_E = E_ws
            print(f"    [warm-start retained as best: {warm_before:.6f}]")

        vals = np.array(vals)
        err = stiefel_error(best_E)
        FC_best = FC_matrix(best_E, rho, dphi, deta)
        min_eig_diff = eigvalsh(FQ_mat - FC_best).min()

        mono_ok = True
        if prev_val is not None:
            mono_ok = best_val >= prev_val - 1e-9

        entry = {
            "K": K, "target": target,
            "warm_before": warm_before,
            "best": best_val,
            "mean": vals.mean(),
            "std": vals.std(),
            "stiefel_err": err,
            "min_eig_FQ_FC": min_eig_diff,
            "monotonicity_ok": mono_ok,
        }
        log.append(entry)

        print(f"  [{target}] K={K}: warm_before={warm_before}, "
              f"best={best_val:.6f}, std={vals.std():.2e}, "
              f"min_eig(F_Q-F_C)={min_eig_diff:.2e}, stiefel={err:.2e}, "
              f"mono_ok={mono_ok}")

        prev_E = best_E
        prev_K = K
        prev_val = best_val

    return log

# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_optimization_v3.py — fixed warm-start + split test")
    print()
    etas = [0.2, 0.5, 0.8]
    Ks = [3, 4, 6, 9]
    phi = np.pi / 4

    # ---- Split mechanism test ----
    print("=== Split mechanism test ===")
    for eta in etas:
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        FQ_mat = FQ(eta)
        FQ_ih = FQ_inv_half(eta)
        rng = np.random.default_rng(int(eta * 100))
        E0 = random_stiefel_3xK(3, rng)
        ok, rmb, rma, rtb, rta, dmin, dtr = test_split_mechanism(
            E0, rho, dphi, deta, FQ_ih, FQ_mat, n_splits=1, tol=1e-9)
        print(f"  eta={eta}: split test OK? {ok}  "
              f"d(r_min)={dmin:.2e}  d(r_tr)={dtr:.2e}")

    # ---- Main optimization ----
    all_logs = []
    for eta in etas:
        print(f"\n=== eta = {eta}, phi = {phi} ===")
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        FQ_mat = FQ(eta)
        FQ_ih = FQ_inv_half(eta)

        log_min = optimize_sequence(
            Ks, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
            target="r_min", n_random_starts=8, seed=int(eta * 100))
        log_tr = optimize_sequence(
            Ks, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
            target="r_tr", n_random_starts=8, seed=int(eta * 100) + 1)

        all_logs.append((eta, log_min, log_tr))

    # Summary
    print("\n=== SUMMARY (r_min*) ===")
    print(f"{'eta':>5} {'K':>4} {'warm_before':>12} {'best':>10} {'std':>10} {'min_eig':>10} {'mono_ok':>8}")
    for eta, log_min, _ in all_logs:
        for e in log_min:
            wb = e['warm_before'] if e['warm_before'] is not None else float('nan')
            print(f"{eta:5.2f} {e['K']:4d} {wb:12.6f} {e['best']:10.6f} "
                  f"{e['std']:10.2e} {e['min_eig_FQ_FC']:10.2e} {str(e['monotonicity_ok']):>8}")

    print("\n=== SUMMARY (r_tr*) ===")
    print(f"{'eta':>5} {'K':>4} {'warm_before':>12} {'best':>10} {'std':>10} {'min_eig':>10} {'mono_ok':>8}")
    for eta, _, log_tr in all_logs:
        for e in log_tr:
            wb = e['warm_before'] if e['warm_before'] is not None else float('nan')
            print(f"{eta:5.2f} {e['K']:4d} {wb:12.6f} {e['best']:10.6f} "
                  f"{e['std']:10.2e} {e['min_eig_FQ_FC']:10.2e} {str(e['monotonicity_ok']):>8}")

    # Check monotonicity summary
    print("\n=== MONOTONICITY CHECK ===")
    all_ok = True
    for eta, log_min, log_tr in all_logs:
        for tag, log in [("r_min", log_min), ("r_tr", log_tr)]:
            for e in log:
                if not e['monotonicity_ok']:
                    all_ok = False
                    print(f"  VIOLATION: eta={eta}, {tag}, K={e['K']}")
    if all_ok:
        print("  ALL PASS: monotonicity holds for all (eta, target, K).")
    else:
        print("  SOME VIOLATIONS — investigate.")


if __name__ == "__main__":
    main()
