#!/usr/bin/env python3
"""
A_fc_optimization_v5.py — Convergence test for r_min*.

Focused scan: eta in {0.05, 0.1, 0.2, 0.3, 0.7}, K=4, phi=pi/4.
n_starts = 50 per point, warm-start from previous eta (sorted ascending).

Test: does Delta(eta) = (1+eta)/2 - r_min* shrink with n_starts=50
and warm-start, or stabilize at a positive value?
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
# Optimize at fixed K, with warm-start from previous eta
# ----------------------------------------------------------------------

def optimize_at_K(K, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
                  n_starts=50, seed=0, warm_E=None):
    rng = np.random.default_rng(seed)

    def objective(E):
        return r_min_val(E, rho, dphi, deta, FQ_ih)

    best_val = -1.0
    best_E = None
    vals = []

    seeds = []
    if warm_E is not None:
        seeds.append(("warm", warm_E))
    for _ in range(n_starts):
        seeds.append(("random", random_stiefel_3xK(K, rng)))

    for tag, E0 in seeds:
        E_opt, val_opt = local_ascent(E0, objective, K, rng)
        vals.append(val_opt)
        if val_opt > best_val:
            best_val = val_opt
            best_E = E_opt

    vals = np.array(vals)
    tol = 1e-4
    n_reached = int(np.sum(vals >= best_val - tol))
    # Also: how many reached within tol of the proposed bound (1+eta)/2
    proposed = (1.0 + eta) / 2.0
    n_near_proposed = int(np.sum(vals >= proposed - tol))

    err = stiefel_error(best_E)
    FC_best = FC_matrix(best_E, rho, dphi, deta)
    min_eig_diff = eigvalsh(FQ_mat - FC_best).min()

    return {
        "eta": eta, "K": K,
        "best": best_val,
        "proposed": proposed,
        "delta": proposed - best_val,
        "mean": vals.mean(),
        "std": vals.std(),
        "n_starts": n_starts,
        "n_reached_best": n_reached,
        "n_near_proposed": n_near_proposed,
        "stiefel_err": err,
        "min_eig_FQ_FC": min_eig_diff,
        "E_best": best_E,
    }

# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_optimization_v5.py — convergence test for r_min*")
    print()
    etas = [0.05, 0.1, 0.2, 0.3, 0.7]
    K = 4
    phi = np.pi / 4
    n_starts = 50

    results = []
    warm_E = None

    for eta in etas:
        print(f"\n=== eta = {eta}, K = {K}, n_starts = {n_starts} ===")
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        FQ_mat = FQ(eta)
        FQ_ih = FQ_inv_half(eta)

        res = optimize_at_K(K, eta, phi, rho, dphi, deta,
                            FQ_mat, FQ_ih, n_starts=n_starts,
                            seed=int(eta * 1000), warm_E=warm_E)
        results.append(res)
        warm_E = res["E_best"]

        print(f"  best         = {res['best']:.6f}")
        print(f"  proposed     = {res['proposed']:.6f}  (= (1+eta)/2)")
        print(f"  Delta        = {res['delta']:.6f}")
        print(f"  mean         = {res['mean']:.6f}")
        print(f"  std          = {res['std']:.2e}")
        print(f"  n_best       = {res['n_reached_best']}/{n_starts}")
        print(f"  n_near_prop  = {res['n_near_proposed']}/{n_starts}")
        print(f"  stiefel_err  = {res['stiefel_err']:.2e}")
        print(f"  min_eig      = {res['min_eig_FQ_FC']:.2e}")

    # Summary
    print("\n=== SUMMARY ===")
    print(f"{'eta':>6} {'best':>10} {'proposed':>10} {'Delta':>10} {'std':>10} "
          f"{'n_best':>7} {'n_near':>7}")
    for r in results:
        print(f"{r['eta']:6.2f} {r['best']:10.6f} {r['proposed']:10.6f} "
              f"{r['delta']:10.6f} {r['std']:10.2e} "
              f"{r['n_reached_best']:3d}/{r['n_starts']:2d} "
              f"{r['n_near_proposed']:3d}/{r['n_starts']:2d}")

    # Delta trend
    print("\n=== Delta trend ===")
    for r in results:
        print(f"  eta = {r['eta']:4.2f}: Delta = {r['delta']:+.6f} "
              f"({'shrinking' if r['delta'] > 1e-3 else 'near zero'})")

    print()
    print("NOTE: Delta = (1+eta)/2 - r_min*(K=4, n_starts=50, warm-start).")
    print("      If Delta shrinks toward 0 with more starts -> optimizer-limited.")
    print("      If Delta stabilizes at a positive value -> structural gap.")


if __name__ == "__main__":
    main()
