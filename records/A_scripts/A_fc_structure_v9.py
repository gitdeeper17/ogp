#!/usr/bin/env python3
"""
A_fc_structure_v9.py — Compare best POVM structure across eta.

For each eta:
  - Save E_best (3 x 4 complex).
  - Compare P_k = |e_k><e_k| across eta (projectors, phase-invariant).
  - Match columns across eta by maximizing overlap (Hungarian-like).
  - Check if E(eta) depends on eta structurally.

Question: is E(eta) the same framework across eta, or different?
"""

import numpy as np
from numpy.linalg import norm, eigh, svd
from itertools import permutations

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
# Compare projectors across eta
# ----------------------------------------------------------------------

def projectors(E):
    """Return list of 3x3 projectors P_k = |e_k><e_k|."""
    return [np.outer(E[:, k], E[:, k].conj()) for k in range(E.shape[1])]

def match_projectors(P1, P2):
    """
    Match 4 projectors of P1 to 4 projectors of P2 by maximizing
    sum_k Tr(P1[k] P2[perm[k]]).
    Return best matching + total overlap.
    """
    K = len(P1)
    best_perm = None
    best_score = -1.0
    for perm in permutations(range(K)):
        score = sum(np.trace(P1[i] @ P2[perm[i]]).real for i in range(K))
        if score > best_score:
            best_score = score
            best_perm = perm
    return best_perm, best_score

# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_structure_v9.py — compare POVM projectors across eta")
    print()
    etas = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]
    K = 4
    phi = np.pi / 4
    n_starts = 50

    Es = {}
    for eta in etas:
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        FQ_mat = FQ(eta)
        FQ_ih = FQ_inv_half(eta)
        E_best, val = optimize_K(K, eta, phi, rho, dphi, deta,
                                 FQ_mat, FQ_ih, n_starts=n_starts,
                                 seed=int(eta * 1000))
        Es[eta] = (E_best, val)
        print(f"eta={eta}: r_min*={val:.8f}")

    # Compare projectors between consecutive etas
    print("\n=== Compare projectors across eta ===")
    etas_sorted = sorted(etas)
    for i in range(len(etas_sorted) - 1):
        e1, e2 = etas_sorted[i], etas_sorted[i+1]
        E1 = Es[e1][0]
        E2 = Es[e2][0]
        P1 = projectors(E1)
        P2 = projectors(E2)
        perm, score = match_projectors(P1, P2)
        # Score range: 0 to 4 (4 = all projectors match exactly)
        print(f"  eta={e1:.2f} -> eta={e2:.2f}: "
              f"best match score = {score:.6f} / 4  "
              f"(exact match = 4.0), perm = {perm}")

    # Compare all pairs to first eta
    print("\n=== Compare projectors to eta=0.5 ===")
    E_ref = Es[0.5][0]
    P_ref = projectors(E_ref)
    for eta in etas_sorted:
        E = Es[eta][0]
        P = projectors(E)
        perm, score = match_projectors(P_ref, P)
        # Overlap per matched pair
        overlaps = [np.trace(P_ref[i] @ P[perm[i]]).real for i in range(K)]
        print(f"  eta={eta:.2f}: score={score:.6f}/4, perm={perm}, "
              f"overlaps={[round(o, 4) for o in overlaps]}")

    # Print one E matrix to inspect
    print("\n=== E matrices (for inspection) ===")
    for eta in [0.05, 0.5, 0.95]:
        E = Es[eta][0]
        print(f"\n  eta = {eta}:")
        print(f"    E shape = {E.shape}, stiefel_err = {norm(E @ E.conj().T - np.eye(3)):.2e}")
        print(f"    E =")
        for row in E:
            print(f"      {np.round(row, 4)}")

    # Check: are the E columns related to rho eigenvectors?
    print("\n=== E columns vs rho eigenvectors (eta=0.5) ===")
    eta = 0.5
    E = Es[eta][0]
    rho = rho_matrix(phi, eta)
    evals, evecs = eigh(rho)
    print(f"  rho eigenvalues = {np.round(evals, 4)}")
    print(f"  rho eigenvectors (columns):")
    for j in range(3):
        print(f"    |v_{j}> = {np.round(evecs[:, j], 4)}")
    print(f"  E columns:")
    for k in range(E.shape[1]):
        print(f"    |e_{k}> = {np.round(E[:, k], 4)}")
        # Overlap with rho eigenvectors
        overlaps = [abs(np.vdot(evecs[:, j], E[:, k])) for j in range(3)]
        print(f"      |<v_j|e_k>| = {[round(o, 4) for o in overlaps]}")


if __name__ == "__main__":
    main()
