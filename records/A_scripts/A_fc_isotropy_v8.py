#!/usr/bin/env python3
"""
A_fc_isotropy_v8.py — Test whether the best POVM achieves M = c(eta) I_2.

For each eta:
  - Re-run optimization (K=4, n_starts=50).
  - Compute M = F_Q^{-1/2} F_C F_Q^{-1/2}.
  - Check: M ≈ c(eta) I_2, where c = Tr(M)/2.
  - Report isotropy residual, off-diagonal, c(eta) vs r_min*.
  - Analyze E_best structure (weights, correlations with L_phi/L_eta/rho).

Hypothesis: there exists a rank-1 POVM with F_C = c(eta) F_Q exactly.
"""

import numpy as np
from numpy.linalg import norm, eigh, svd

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
    evals, evecs = eigh(F)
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
# F_C, objectives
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
    return eigh(M)[0][0]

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

def optimize_K(K, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
               n_starts=50, seed=0):
    rng = np.random.default_rng(seed)
    def objective(E):
        return r_min_val(E, rho, dphi, deta, FQ_ih)
    best_val = -1.0
    best_E = None
    for s in range(n_starts):
        E0 = random_stiefel_3xK(K, rng)
        E_opt, val_opt = local_ascent(E0, objective, K, rng)
        if val_opt > best_val:
            best_val = val_opt
            best_E = E_opt
    return best_E, best_val

# ----------------------------------------------------------------------
# Isotropy test
# ----------------------------------------------------------------------

def isotropy_test(E, rho, dphi, deta, FQ_mat, FQ_ih, eta):
    FC = FC_matrix(E, rho, dphi, deta)
    M = FQ_ih @ FC @ FQ_ih
    c = np.trace(M) / 2.0
    eps_iso = norm(M - c * np.eye(2)) / norm(M)
    off = abs(M[0, 1])
    evals = eigh(M)[0]
    r_min = evals[0]
    r_max = evals[1]

    # Outcome decomposition: p_k, direction, contribution magnitude
    K = E.shape[1]
    p = np.array([(E[:, k].conj() @ rho @ E[:, k]).real for k in range(K)])
    dphi_k = np.array([(E[:, k].conj() @ dphi @ E[:, k]).real for k in range(K)])
    deta_k = np.array([(E[:, k].conj() @ deta @ E[:, k]).real for k in range(K)])

    # Correlation with L_phi, L_eta eigenvectors?
    # (Not yet computed; just report E structure.)
    return {
        "eta": eta, "K": K,
        "c": c,
        "eps_iso": eps_iso,
        "off_diag": off,
        "evals": evals,
        "r_min": r_min, "r_max": r_max,
        "p": p, "dphi_k": dphi_k, "deta_k": deta_k,
        "FC": FC, "M": M,
        "stiefel_err": stiefel_error(E),
    }

# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_isotropy_v8.py — test M = c I_2 hypothesis")
    print()
    etas = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]
    K = 4
    phi = np.pi / 4
    n_starts = 50

    results = []
    for eta in etas:
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        FQ_mat = FQ(eta)
        FQ_ih = FQ_inv_half(eta)
        E_best, val = optimize_K(K, eta, phi, rho, dphi, deta,
                                 FQ_mat, FQ_ih, n_starts=n_starts,
                                 seed=int(eta * 1000))
        res = isotropy_test(E_best, rho, dphi, deta, FQ_mat, FQ_ih, eta)
        results.append(res)
        print(f"\n=== eta = {eta} ===")
        print(f"  c = Tr(M)/2 = {res['c']:.10f}")
        print(f"  r_min = {res['r_min']:.10f}  (c - r_min = {res['c']-res['r_min']:.3e})")
        print(f"  evals(M) = {np.round(res['evals'], 8)}")
        print(f"  eps_iso = {res['eps_iso']:.3e}")
        print(f"  off_diag = {res['off_diag']:.3e}")
        print(f"  stiefel_err = {res['stiefel_err']:.3e}")
        print(f"  p_k = {np.round(res['p'], 4)}")

    # Summary
    print("\n=== SUMMARY ===")
    print(f"{'eta':>6} {'c(eta)':>12} {'r_min':>12} {'c-r_min':>10} "
          f"{'eps_iso':>10} {'off_diag':>10}")
    for r in results:
        print(f"{r['eta']:6.2f} {r['c']:12.8f} {r['r_min']:12.8f} "
              f"{r['c']-r['r_min']:10.2e} {r['eps_iso']:10.2e} "
              f"{r['off_diag']:10.2e}")

    # c(eta) vs candidates
    print("\n=== c(eta) vs candidates ===")
    print(f"{'eta':>6} {'c(eta)':>12} {'(1+eta)/2':>12} {'c - (1+eta)/2':>14}")
    for r in results:
        eta = r['eta']
        cand = (1 + eta) / 2
        print(f"{eta:6.2f} {r['c']:12.8f} {cand:12.8f} {r['c']-cand:14.8f}")

    # Best fit for c(eta)
    print("\n=== Fit c(eta) ~ a + b*eta ===")
    x = np.array([r['eta'] for r in results])
    y = np.array([r['c'] for r in results])
    A = np.vstack([np.ones_like(x), x]).T
    coeff, *_ = np.linalg.lstsq(A, y, rcond=None)
    print(f"  c(eta) ≈ {coeff[0]:.6f} + {coeff[1]:.6f} * eta")
    print(f"  (candidate: 0.5 + 0.5*eta)")
    residual = y - (coeff[0] + coeff[1] * x)
    print(f"  max |residual| = {np.max(np.abs(residual)):.3e}")


if __name__ == "__main__":
    main()
