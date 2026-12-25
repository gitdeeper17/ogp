#!/usr/bin/env python3
"""
A_fc_structure_v7.py — Structural analysis of the best r_min* POVM.

Re-runs optimization (K=4, n_starts=50) and dumps:
  - best E matrix (columns = e_k)
  - weights p_k = <e_k| rho |e_k>
  - contribution of each outcome to F_C
  - eigenvalues and eigenvectors of M = F_Q^{-1/2} F_C F_Q^{-1/2}
  - comparison of the min-eigenvector v_min to L_phi, L_eta directions

Goal: find whether v_min has a fixed structure (suggesting a closed form)
or varies with eta (suggesting no simple structure).
"""

import numpy as np
from numpy.linalg import norm, eigvalsh, eigh, svd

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
# Structural analysis
# ----------------------------------------------------------------------

def analyze(E, rho, dphi, deta, FQ_mat, FQ_ih, eta):
    print(f"\n  --- Structure at eta = {eta} ---")
    K = E.shape[1]

    # Weights and contributions
    p = np.array([(E[:, k].conj() @ rho @ E[:, k]).real for k in range(K)])
    dphi_vec = np.array([(E[:, k].conj() @ dphi @ E[:, k]).real for k in range(K)])
    deta_vec = np.array([(E[:, k].conj() @ deta @ E[:, k]).real for k in range(K)])
    contrib = np.array([(1.0 / p[k]) * np.outer([dphi_vec[k], deta_vec[k]],
                                                 [dphi_vec[k], deta_vec[k]])
                        if p[k] > 1e-12 else np.zeros((2, 2))
                        for k in range(K)])
    total_FC = contrib.sum(axis=0)

    print(f"  p_k          = {np.round(p, 4)}")
    print(f"  dphi_k       = {np.round(dphi_vec, 4)}")
    print(f"  deta_k       = {np.round(deta_vec, 4)}")
    print(f"  contrib_F_C  = sum =")
    print(f"    {total_FC}")
    print(f"    trace(F_C) = {np.trace(total_FC):.6f}")

    # M = F_Q^{-1/2} F_C F_Q^{-1/2}
    M = FQ_ih @ total_FC @ FQ_ih
    evals, evecs = eigh(M)
    print(f"  M = F_Q^(-1/2) F_C F_Q^(-1/2):")
    print(f"    {M}")
    print(f"  eigenvalues of M = {np.round(evals, 6)}")
    v_min = evecs[:, 0]
    v_max = evecs[:, 1]
    print(f"  v_min (eigvec of min eig) = {np.round(v_min, 4)}")
    print(f"  v_max (eigvec of max eig) = {np.round(v_max, 4)}")

    # Compare v_min to (1, 0), (0, 1), (1, -1)/sqrt(2), (1, 1)/sqrt(2)
    candidates = {
        "phi_axis":  np.array([1.0, 0.0]),
        "eta_axis":  np.array([0.0, 1.0]),
        "diag_+":    np.array([1.0, 1.0]) / np.sqrt(2),
        "diag_-":    np.array([1.0, -1.0]) / np.sqrt(2),
    }
    print(f"  |<v_min, candidate>|:")
    for name, cand in candidates.items():
        overlap = abs(np.dot(v_min, cand))
        print(f"    {name:12s} = {overlap:.6f}")

    # Effective direction v_min in original parameter space:
    # v_min corresponds to direction v_min in normalized coordinates,
    # so in original param space: F_Q^{-1/2} v_min / ||...||
    v_orig = FQ_ih @ v_min
    v_orig = v_orig / norm(v_orig)
    print(f"  v_min in original (phi, eta) space = {np.round(v_orig, 4)}")
    # angles
    angle = np.degrees(np.arctan2(v_orig[1], v_orig[0]))
    print(f"  angle in (phi, eta) plane = {angle:.2f} deg")

    # Also: effective direction of each outcome
    print(f"  per-outcome direction (dphi_k, deta_k) / ||...||:")
    for k in range(K):
        d = np.array([dphi_vec[k], deta_vec[k]])
        nd = norm(d)
        if nd > 1e-12:
            print(f"    k={k}: d={np.round(d, 4)}, dir={np.round(d/nd, 4)}")

    return {
        "eta": eta, "K": K, "r_min": evals[0],
        "v_min": v_min, "v_orig": v_orig, "angle_deg": angle,
        "eigs": evals, "M": M, "FC": total_FC,
        "p": p, "dphi_k": dphi_vec, "deta_k": deta_vec,
        "stiefel_err": stiefel_error(E),
    }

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
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_structure_v7.py — structural analysis of best r_min* POVM")
    print()
    etas = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]
    K = 4
    phi = np.pi / 4
    n_starts = 50

    all_res = []
    for eta in etas:
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        FQ_mat = FQ(eta)
        FQ_ih = FQ_inv_half(eta)
        E_best, val = optimize_K(K, eta, phi, rho, dphi, deta,
                                 FQ_mat, FQ_ih, n_starts=n_starts,
                                 seed=int(eta * 1000))
        res = analyze(E_best, rho, dphi, deta, FQ_mat, FQ_ih, eta)
        res["r_min"] = val
        all_res.append(res)

    # Summary of angles
    print("\n=== SUMMARY: v_min angle in (phi, eta) plane ===")
    print(f"{'eta':>6} {'r_min':>10} {'angle_deg':>10} {'v_min_phi':>10} {'v_min_eta':>10}")
    for r in all_res:
        print(f"{r['eta']:6.2f} {r['r_min']:10.6f} {r['angle_deg']:10.2f} "
              f"{r['v_min'][0]:10.4f} {r['v_min'][1]:10.4f}")

    # Check if angle is constant or varies
    angles = np.array([r['angle_deg'] for r in all_res])
    print(f"\nAngle stats: mean={angles.mean():.2f}, std={angles.std():.2f}, "
          f"min={angles.min():.2f}, max={angles.max():.2f}")

    print()
    print("INTERPRETATION:")
    print("  - If angle is ~constant across eta -> fixed structure -> closed form likely.")
    print("  - If angle varies with eta -> no simple structure -> numerical only.")
    print("  - If angle ~ 0 deg (phi axis) -> v_min is along phi.")
    print("  - If angle ~ 90 deg (eta axis) -> v_min is along eta.")
    print("  - If angle ~ 45 deg or -45 deg -> diagonal.")


if __name__ == "__main__":
    main()
