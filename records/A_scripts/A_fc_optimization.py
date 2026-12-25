#!/usr/bin/env python3
"""
A_fc_optimization.py — Optimize rank-1 POVMs for r_min* and r_tr*
in the Phase + Loss model (A — QFI vs CFI, narrowed candidate).

POVM representation:
    E = [e_1 | ... | e_K] in C^{3 x K},   E E^dagger = I_3.
    Pi_k = |e_k><e_k|.

Constraint: E E^dagger = I_3 (complex Stiefel manifold).
Implementation: parameterize via SVD-based projection + gradient-free search.

Optimization targets:
    r_min* = max_Pi lambda_min( F_Q^{-1/2} F_C(Pi) F_Q^{-1/2} )
    r_tr*  = max_Pi Tr[F_C(Pi)] / Tr[F_Q]
"""

import numpy as np
from numpy.linalg import norm, eigvalsh, inv, svd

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

# ----------------------------------------------------------------------
# POVM parameterization: complex Stiefel (E E^dagger = I_3)
# ----------------------------------------------------------------------

def project_stiefel(E):
    """
    Project a 3 x K complex matrix E onto the complex Stiefel manifold
    {E : E E^dagger = I_3}, via SVD-based polar decomposition.
    """
    U, s, Vh = svd(E, full_matrices=False)
    # Polar: E_polar = U Vh  (3 x min(3,K))
    # For E E^dagger = I_3, use U Vh when K >= 3
    if E.shape[1] >= E.shape[0]:
        return U @ Vh
    return E  # K < 3: cannot satisfy completeness

def random_stiefel_3xK(K, rng):
    """Random 3 x K matrix with E E^dagger = I_3."""
    Z = rng.normal(size=(3, K)) + 1j * rng.normal(size=(3, K))
    return project_stiefel(Z)

def stiefel_error(E):
    return norm(E @ E.conj().T - np.eye(3))

# ----------------------------------------------------------------------
# F_C(Pi) for rank-1 POVM Pi_k = |e_k><e_k|
# ----------------------------------------------------------------------

def FC_matrix(E, rho, dphi, deta, p_min=1e-12):
    """
    Compute F_C (2x2) for rank-1 POVM Pi_k = |e_k><e_k|.

    p_k     = <e_k| rho |e_k>
    dp_k/dθ = <e_k| drho/dθ |e_k>

    F_C,ij = sum_k (1/p_k) (dp_k/dθ_i)(dp_k/dθ_j)
    Terms with p_k < p_min are excluded (no division by ~0).
    """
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

# ----------------------------------------------------------------------
# r_min* and r_tr*
# ----------------------------------------------------------------------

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
# Optimization
# ----------------------------------------------------------------------

def optimize_for(K, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
                 target="r_min", n_starts=20, seed=0):
    """
    Multi-start optimization on complex Stiefel (3 x K).

    Parameterization: for each start, random Stiefel. Local updates via
    BFGS-style with projection after each step (using scipy minimize on
    real/imag parts, projected after each objective evaluation).
    """
    rng = np.random.default_rng(seed)
    best_val = -1.0
    best_E = None
    best_err = 1.0
    vals = []

    def loss_from_params(x):
        Z = x.reshape(3, K) + 1j * x.reshape(3, K) * 0  # only real part? no
        return 0.0

    # Simpler: parameterize directly in complex, use random search +
    # local coordinate ascent on E entries with projection.
    def objective(E):
        if target == "r_min":
            return r_min_val(E, rho, dphi, deta, FQ_ih)
        else:
            return r_tr_val(E, rho, dphi, deta, FQ_mat)

    for start in range(n_starts):
        E = random_stiefel_3xK(K, rng)
        val = objective(E)
        # Local coordinate ascent
        step = 0.1
        for it in range(200):
            improved = False
            for _ in range(30):
                delta = step * (rng.normal(size=(3, K)) + 1j * rng.normal(size=(3, K)))
                E_new = project_stiefel(E + delta)
                v_new = objective(E_new)
                if v_new > val + 1e-12:
                    E = E_new
                    val = v_new
                    improved = True
            if not improved:
                step *= 0.5
                if step < 1e-6:
                    break
        err = stiefel_error(E)
        vals.append(val)
        if val > best_val:
            best_val = val
            best_E = E
            best_err = err

    vals = np.array(vals)
    return {
        "K": K, "eta": eta, "phi": phi, "target": target,
        "best": best_val,
        "mean": vals.mean(),
        "std": vals.std(),
        "min": vals.min(),
        "max": vals.max(),
        "n_starts": n_starts,
        "stiefel_err_best": best_err,
        "E_best": best_E,
    }

# ----------------------------------------------------------------------
# Sanity checks
# ----------------------------------------------------------------------

def check_bounds(val, label):
    ok = (0.0 - 1e-10) <= val <= (1.0 + 1e-10)
    print(f"  {label} = {val:.6f}  in [0, 1]? {ok}")
    return ok

def run_point(K, eta, phi, n_starts=20, seed=0):
    print(f"\n=== K = {K}, eta = {eta}, phi = {phi} ===")
    rho = rho_matrix(phi, eta)
    dphi = drho_dphi(phi, eta)
    deta = drho_deta(phi, eta)
    FQ_mat = FQ(eta)
    FQ_ih = FQ_inv_half(eta)

    res_min = optimize_for(K, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
                          target="r_min", n_starts=n_starts, seed=seed)
    res_tr = optimize_for(K, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
                         target="r_tr", n_starts=n_starts, seed=seed + 1000)

    print(f"  r_min*  best = {res_min['best']:.6f}  "
          f"(mean {res_min['mean']:.6f}, std {res_min['std']:.2e}, "
          f"stiefel_err {res_min['stiefel_err_best']:.2e})")
    print(f"  r_tr*   best = {res_tr['best']:.6f}  "
          f"(mean {res_tr['mean']:.6f}, std {res_tr['std']:.2e}, "
          f"stiefel_err {res_tr['stiefel_err_best']:.2e})")

    check_bounds(res_min['best'], "r_min*")
    check_bounds(res_tr['best'], "r_tr*")

    # Cross-check: F_Q - F_C >= 0 (Loewner) at best r_min
    E = res_min['E_best']
    FC = FC_matrix(E, rho, dphi, deta)
    diff = FQ_mat - FC
    evals = eigvalsh(diff)
    print(f"  F_Q - F_C at r_min best: min eig = {evals.min():.3e}  (>=0? {evals.min() > -1e-10})")

    return res_min, res_tr

# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_optimization.py — rank-1 POVM optimization for r_min* and r_tr*")
    print("Model: Phase + Loss. E E^dagger = I_3 (complex Stiefel).")
    print()

    etas = [0.2, 0.5, 0.8]
    Ks = [3, 4, 6, 9]
    n_starts = 10

    print(f"n_starts = {n_starts}, K in {Ks}, eta in {etas}")
    print()

    summary = []
    for eta in etas:
        for K in Ks:
            phi = np.pi / 4
            res_min, res_tr = run_point(K, eta, phi, n_starts=n_starts, seed=K * 100 + int(eta * 10))
            summary.append((K, eta, res_min['best'], res_tr['best'],
                            res_min['std'], res_tr['std']))

    print("\n=== SUMMARY ===")
    print(f"{'K':>4} {'eta':>5} {'r_min*':>10} {'r_tr*':>10} {'std_min':>10} {'std_tr':>10}")
    for K, eta, rmin, rtr, smin, str_ in summary:
        print(f"{K:>4} {eta:5.2f} {rmin:10.4f} {rtr:10.4f} {smin:10.2e} {str_:10.2e}")

    print()
    print("NOTE: K-max optimization does NOT prove global optimality over all K.")
    print("      Sufficiency of K (or a theoretical upper bound on K) requires")
    print("      a separate argument.")

if __name__ == "__main__":
    main()
