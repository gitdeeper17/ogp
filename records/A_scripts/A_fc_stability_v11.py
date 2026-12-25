#!/usr/bin/env python3
"""
A_fc_stability_v11.py — Test stability of POVM structure at eta in {0.4, 0.5, 0.9}.

For each eta:
  - 50 random starts.
  - Keep top-10 solutions near best (within 1e-3).
  - For each top solution: delta_vac, idx_vac, q0, w_k.
  - Compare P_k across top-10 (projector overlap, after permutation).

Question: do top solutions have DIFFERENT structures (multiplicity) or SAME?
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

# ----------------------------------------------------------------------
# Collect top solutions
# ----------------------------------------------------------------------

def collect_top(K, eta, phi, rho, dphi, deta, FQ_mat, FQ_ih,
                n_starts=50, n_top=10, tol=1e-3, seed=0):
    rng = np.random.default_rng(seed)
    def objective(E):
        return r_min_val(E, rho, dphi, deta, FQ_ih)
    sols = []
    for s in range(n_starts):
        E0 = random_stiefel_3xK(K, rng)
        E_opt, val_opt = local_ascent(E0, objective, K, rng)
        sols.append((val_opt, E_opt))
    sols.sort(key=lambda x: -x[0])
    best_val = sols[0][0]
    # Keep top n_top within tol of best
    top = [(v, E) for (v, E) in sols if v >= best_val - tol][:n_top]
    return best_val, top

# ----------------------------------------------------------------------
# Structure analysis
# ----------------------------------------------------------------------

def structure(E, eta):
    K = E.shape[1]
    q0 = np.array([abs(E[2, k])**2 for k in range(K)])
    w = np.array([norm(E[:, k])**2 for k in range(K)])
    idx_vac = int(np.argmax(q0))
    delta_vac = 1.0 - q0[idx_vac]
    return {
        "q0": q0, "w": w,
        "idx_vac": idx_vac,
        "delta_vac": delta_vac,
    }

def projectors(E):
    K = E.shape[1]
    return np.array([np.outer(E[:, k], E[:, k].conj()) for k in range(K)])

def compare_two_solutions(E1, E2):
    """Compare projectors with permutation; return score and perm."""
    P1 = projectors(E1)
    P2 = projectors(E2)
    K = len(P1)
    best_perm = None
    best_score = -1.0
    for perm in permutations(range(K)):
        score = sum(abs(np.trace(P1[i] @ P2[perm[i]]).real) for i in range(K))
        if score > best_score:
            best_score = score
            best_perm = perm
    return best_perm, best_score

# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_stability_v11.py — stability of POVM structure")
    print()
    etas = [0.4, 0.5, 0.9]
    K = 4
    phi = np.pi / 4
    n_starts = 50
    n_top = 10
    tol = 1e-3

    for eta in etas:
        print(f"\n{'='*60}")
        print(f"=== eta = {eta} ===")
        print(f"{'='*60}")
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        FQ_mat = FQ(eta)
        FQ_ih = FQ_inv_half(eta)

        best_val, top = collect_top(K, eta, phi, rho, dphi, deta,
                                    FQ_mat, FQ_ih,
                                    n_starts=n_starts, n_top=n_top,
                                    tol=tol, seed=int(eta * 1000))
        print(f"\nBest r_min* = {best_val:.8f}")
        print(f"Top solutions kept (within {tol} of best): {len(top)}")

        # Structure of each top solution
        print(f"\n--- Structure of each top solution ---")
        print(f"{'idx':>4} {'r_min':>12} {'delta_vac':>10} {'idx_vac':>8} {'q0_vac':>8} {'w_vac':>8}")
        structures = []
        for i, (val, E) in enumerate(top):
            st = structure(E, eta)
            structures.append(st)
            idx = st['idx_vac']
            print(f"{i:>4d} {val:12.8f} {st['delta_vac']:10.6f} "
                  f"{idx:>8d} {st['q0'][idx]:8.4f} {st['w'][idx]:8.4f}")

        # Distribution of delta_vac
        delta_vacs = np.array([st['delta_vac'] for st in structures])
        print(f"\ndelta_vac across top solutions:")
        print(f"  min    = {delta_vacs.min():.6f}")
        print(f"  max    = {delta_vacs.max():.6f}")
        print(f"  mean   = {delta_vacs.mean():.6f}")
        print(f"  std    = {delta_vacs.std():.6f}")

        # idx_vac distribution
        idxs = [st['idx_vac'] for st in structures]
        print(f"\nidx_vac across top solutions: {idxs}")
        from collections import Counter
        print(f"  counts: {dict(Counter(idxs))}")

        # Pairwise comparison of top solutions
        print(f"\n--- Pairwise projector comparison (top 5) ---")
        n_cmp = min(5, len(top))
        for i in range(n_cmp):
            for j in range(i+1, n_cmp):
                perm, score = compare_two_solutions(top[i][1], top[j][1])
                print(f"  ({i},{j}): score={score:.4f}/4, perm={perm}")

        # Conclusion for this eta
        print(f"\n--- Conclusion for eta = {eta} ---")
        if delta_vacs.std() > 0.05:
            print(f"  MULTIPLICITY: delta_vac varies widely (std={delta_vacs.std():.4f})")
            print(f"  -> Different top solutions have DIFFERENT vacuum structures.")
            print(f"  -> Vacuum element is NOT a necessary property.")
        elif delta_vacs.max() < 0.05:
            print(f"  STABILITY: delta_vac is small for all top solutions.")
            print(f"  -> Top solutions share vacuum-separated structure.")
        else:
            print(f"  MIXED: some top solutions vacuum-separated, some not.")
            print(f"  -> Need more investigation.")

    print(f"\n{'='*60}")
    print("=== OVERALL CONCLUSION ===")
    print(f"{'='*60}")
    print("If multiplicity across eta -> no universal structure.")
    print("If stability across eta -> candidate for analytic derivation.")
    print("If inconsistent -> numerical only; no claim.")


if __name__ == "__main__":
    main()
