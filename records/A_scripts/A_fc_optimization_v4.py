#!/usr/bin/env python3
"""
A_fc_optimization_v4.py — Extended eta scan at K=4 (fixed).

Grid: eta in {0.05, 0.1, 0.2, ..., 0.95}, K=4, phi=pi/4.
Targets: r_min*, r_tr* (separate optimizations, warm-start not needed
         because K is fixed).
"""

import numpy as np
from numpy.linalg import norm, eigvalsh, svd

# ----------------------------------------------------------------------
# Model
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
# Optimize at fixed K
# ----------------------------------------------------------------------

def optimize_at_K(K, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
                  target, n_starts=12, seed=0):
    rng = np.random.default_rng(seed)

    def objective(E):
        if target == "r_min":
            return r_min_val(E, rho, dphi, deta, FQ_ih)
        else:
            return r_tr_val(E, rho, dphi, deta, FQ_mat)

    best_val = -1.0
    best_E = None
    vals = []
    # Track how many starts reach the best within tolerance
    all_vals = []

    for s in range(n_starts):
        E0 = random_stiefel_3xK(K, rng)
        E_opt, val_opt = local_ascent(E0, objective, K, rng)
        vals.append(val_opt)
        all_vals.append(val_opt)
        if val_opt > best_val:
            best_val = val_opt
            best_E = E_opt

    vals = np.array(vals)
    # How many starts reached best - tol
    tol = 1e-4
    n_reached_best = int(np.sum(vals >= best_val - tol))

    err = stiefel_error(best_E)
    FC_best = FC_matrix(best_E, rho, dphi, deta)
    min_eig_diff = eigvalsh(FQ_mat - FC_best).min()

    return {
        "eta": eta, "K": K, "target": target,
        "best": best_val,
        "mean": vals.mean(),
        "std": vals.std(),
        "min": vals.min(),
        "max": vals.max(),
        "n_starts": n_starts,
        "n_reached_best": n_reached_best,
        "stiefel_err": err,
        "min_eig_FQ_FC": min_eig_diff,
    }

# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_optimization_v4.py — extended eta scan at K=4")
    print()
    etas = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]
    K = 4
    phi = np.pi / 4
    n_starts = 12

    results_min = []
    results_tr = []

    for eta in etas:
        print(f"\n=== eta = {eta}, K = {K}, phi = {phi} ===")
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        FQ_mat = FQ(eta)
        FQ_ih = FQ_inv_half(eta)

        res_min = optimize_at_K(K, eta, phi, rho, dphi, deta,
                                FQ_mat, FQ_ih, target="r_min",
                                n_starts=n_starts,
                                seed=int(eta * 1000))
        res_tr = optimize_at_K(K, eta, phi, rho, dphi, deta,
                               FQ_mat, FQ_ih, target="r_tr",
                               n_starts=n_starts,
                               seed=int(eta * 1000) + 1)

        results_min.append(res_min)
        results_tr.append(res_tr)

        print(f"  r_min*: best={res_min['best']:.6f}, std={res_min['std']:.2e}, "
              f"n_best={res_min['n_reached_best']}/{n_starts}, "
              f"min_eig={res_min['min_eig_FQ_FC']:.2e}, "
              f"stiefel={res_min['stiefel_err']:.2e}")
        print(f"  r_tr*:  best={res_tr['best']:.6f}, std={res_tr['std']:.2e}, "
              f"n_best={res_tr['n_reached_best']}/{n_starts}, "
              f"min_eig={res_tr['min_eig_FQ_FC']:.2e}, "
              f"stiefel={res_tr['stiefel_err']:.2e}")

    # Summary
    print("\n=== SUMMARY (r_min*, K=4) ===")
    print(f"{'eta':>6} {'best':>10} {'std':>10} {'n_best':>8} {'min_eig':>10} {'stiefel':>10}")
    for r in results_min:
        print(f"{r['eta']:6.2f} {r['best']:10.6f} {r['std']:10.2e} "
              f"{r['n_reached_best']:>4}/{r['n_starts']} "
              f"{r['min_eig_FQ_FC']:10.2e} {r['stiefel_err']:10.2e}")

    print("\n=== SUMMARY (r_tr*, K=4) ===")
    print(f"{'eta':>6} {'best':>10} {'std':>10} {'n_best':>8} {'min_eig':>10} {'stiefel':>10}")
    for r in results_tr:
        print(f"{r['eta']:6.2f} {r['best']:10.6f} {r['std']:10.2e} "
              f"{r['n_reached_best']:>4}/{r['n_starts']} "
              f"{r['min_eig_FQ_FC']:10.2e} {r['stiefel_err']:10.2e}")

    # Compare r_min* to closed-form candidates
    print("\n=== r_min* vs candidates ===")
    print(f"{'eta':>6} {'r_min*':>10} {'F_Q,phi_phi':>12} {'2eta/(1+eta)':>12} {'ratio':>8}")
    for r in results_min:
        eta = r['eta']
        FQ_pp = 2 * eta / (1 + eta)
        print(f"{eta:6.2f} {r['best']:10.6f} {FQ_pp:12.6f} {FQ_pp:12.6f} "
              f"{r['best'] / FQ_pp:8.4f}")

    print()
    print("NOTE: r_min* at K=4 — not proven optimal. No closed form claimed.")
    print("      The (eta, best) curve may suggest a pattern; needs separate proof.")


if __name__ == "__main__":
    main()
