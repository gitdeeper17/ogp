#!/usr/bin/env python3
"""
A_fc_optimization_v2.py — Improved rank-1 POVM optimization with
warm-start via POVM splitting and monotonicity checks.

Key changes vs v1:
  1. Warm-start: best K solution -> split one element -> seed for K+1.
  2. Monotonicity check: r*(K+1) >= r*(K) must hold mathematically.
  3. Log: best-before-warm-start, best-after-optimization, mean, std.
  4. Cross-check: F_Q - F_C >= 0 (Loewner) for BOTH targets.
  5. Also check monotonicity for r_tr*.

POVM representation:
    E = [e_1 | ... | e_K] in C^{3 x K},   E E^dagger = I_3.
    Pi_k = |e_k><e_k|.
"""

import numpy as np
from numpy.linalg import norm, eigvalsh, svd

# ----------------------------------------------------------------------
# Model (unchanged from v1)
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

def split_column(E, k, factor=0.5):
    """
    Split column k of E into two columns:
        e_k -> sqrt(factor) * e_k,  sqrt(1-factor) * e_k.
    This preserves E E^dagger (since factor*Pi_k + (1-factor)*Pi_k = Pi_k).
    """
    ek = E[:, k:k+1]
    e1 = np.sqrt(factor) * ek
    e2 = np.sqrt(1.0 - factor) * ek
    E_new = np.concatenate([E[:, :k], e1, e2, E[:, k+1:]], axis=1)
    return E_new

def warm_start_from_prev(E_prev):
    """Given best solution at K, produce initial guess at K+1 by splitting col 0."""
    return split_column(E_prev, k=0, factor=0.5)

# ----------------------------------------------------------------------
# F_C and objective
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

def FQ_inv_half(eta):
    F = FQ(eta)
    evals, evecs = np.linalg.eigh(F)
    return evecs @ np.diag(1.0 / np.sqrt(evals)) @ evecs.conj().T

def r_min_val(E, rho, dphi, deta, FQ_ih):
    FC = FC_matrix(E, rho, dphi, deta)
    M = FQ_ih @ FC @ FQ_ih
    return eigvalsh(M).min()

def r_tr_val(E, rho, dphi, deta, FQ_mat):
    FC = FC_matrix(E, rho, dphi, deta)
    return np.trace(FC) / np.trace(FQ_mat)

# ----------------------------------------------------------------------
# Optimization with warm-start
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

def optimize_with_warm_start(Ks, eta, phi, rho, dphi, deta,
                              FQ_mat, FQ_ih, target,
                              n_random_starts=8, seed=0):
    """
    Sequential optimization over K in Ks:
      - Start from warm-start (split best previous K) + n_random_starts.
      - Log monotonicity: check r*(K+1) >= r*(K).
    """
    rng = np.random.default_rng(seed)
    prev_E = None
    prev_val = None
    log = []

    def objective(E):
        if target == "r_min":
            return r_min_val(E, rho, dphi, deta, FQ_ih)
        else:
            return r_tr_val(E, rho, dphi, deta, FQ_mat)

    for K in Ks:
        # Candidate seeds: warm-start + random
        seeds = []
        if prev_E is not None:
            E_ws = warm_start_from_prev(prev_E)
            # Note: K must match E_ws.shape[1] = prev_K + 1 = K
            if E_ws.shape[1] == K:
                seeds.append(("warm", E_ws))
        for _ in range(n_random_starts):
            seeds.append(("random", random_stiefel_3xK(K, rng)))

        # Local ascent from each seed
        best_val = -1.0
        best_E = None
        vals = []
        warm_val_before = None
        for tag, E0 in seeds:
            v0 = objective(E0)
            if tag == "warm":
                warm_val_before = v0
            E_opt, val_opt = local_ascent(E0, objective, K, rng)
            vals.append(val_opt)
            if val_opt > best_val:
                best_val = val_opt
                best_E = E_opt

        vals = np.array(vals)
        err = stiefel_error(best_E)
        FC_best = FC_matrix(best_E, rho, dphi, deta)
        min_eig_diff = eigvalsh(FQ_mat - FC_best).min()

        entry = {
            "K": K, "target": target,
            "warm_before": warm_val_before,
            "best": best_val,
            "mean": vals.mean(),
            "std": vals.std(),
            "stiefel_err": err,
            "min_eig_FQ_FC": min_eig_diff,
        }
        log.append(entry)
        print(f"  [{target}] K={K}: warm_before={warm_val_before}, "
              f"best={best_val:.6f}, std={vals.std():.2e}, "
              f"min_eig(F_Q-F_C)={min_eig_diff:.2e}, stiefel={err:.2e}")

        # Monotonicity check
        if prev_val is not None:
            mono_ok = best_val >= prev_val - 1e-9
            print(f"     monotonicity: {prev_val:.6f} -> {best_val:.6f}  "
                  f"(OK? {mono_ok})")

        prev_E = best_E
        prev_val = best_val

    return log

# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_optimization_v2.py — warm-start + monotonicity")
    print()
    etas = [0.2, 0.5, 0.8]
    Ks = [3, 4, 6, 9]
    phi = np.pi / 4

    all_logs = []
    for eta in etas:
        print(f"\n=== eta = {eta}, phi = {phi} ===")
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        FQ_mat = FQ(eta)
        FQ_ih = FQ_inv_half(eta)

        log_min = optimize_with_warm_start(
            Ks, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
            target="r_min", n_random_starts=8, seed=int(eta * 100))
        log_tr = optimize_with_warm_start(
            Ks, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
            target="r_tr", n_random_starts=8, seed=int(eta * 100) + 1)

        all_logs.append((eta, log_min, log_tr))

    # Summary
    print("\n=== SUMMARY (r_min*) ===")
    print(f"{'eta':>5} {'K':>4} {'warm_before':>12} {'best':>10} {'std':>10} {'min_eig':>10}")
    for eta, log_min, _ in all_logs:
        for e in log_min:
            wb = e['warm_before'] if e['warm_before'] is not None else float('nan')
            print(f"{eta:5.2f} {e['K']:4d} {wb:12.6f} {e['best']:10.6f} "
                  f"{e['std']:10.2e} {e['min_eig_FQ_FC']:10.2e}")

    print("\n=== SUMMARY (r_tr*) ===")
    print(f"{'eta':>5} {'K':>4} {'warm_before':>12} {'best':>10} {'std':>10} {'min_eig':>10}")
    for eta, _, log_tr in all_logs:
        for e in log_tr:
            wb = e['warm_before'] if e['warm_before'] is not None else float('nan')
            print(f"{eta:5.2f} {e['K']:4d} {wb:12.6f} {e['best']:10.6f} "
                  f"{e['std']:10.2e} {e['min_eig_FQ_FC']:10.2e}")

    # Note
    print()
    print("NOTE: Monotonicity r*(K+1) >= r*(K) must hold mathematically.")
    print("      Any violation indicates local optimization failure.")

if __name__ == "__main__":
    main()
