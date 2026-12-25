#!/usr/bin/env python3
"""
A_fc_structure_v10.py — Detailed structural decomposition of E_best.

For each eta:
  - q_k^(0) = |<00|e_k>|^2  (vacuum component)
  - w_k = <e_k|e_k>  (weights)
  - Check whether the vacuum component concentrates in one column.
  - Project remaining columns onto span{|10>, |01>} (H_signal).
  - Compare full projectors P_k = |e_k><e_k| across eta (with weights).

Question: does E(eta) decompose as e_vac(eta) ≈ |00> + e_{1,2,3}(eta) in H_signal?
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
# Decomposition
# ----------------------------------------------------------------------

def analyze(E, eta, phi):
    """Decompose E into vacuum + signal components."""
    K = E.shape[1]
    # q_k = |<00|e_k>|^2
    q0 = np.array([abs(E[2, k])**2 for k in range(K)])
    w = np.array([norm(E[:, k])**2 for k in range(K)])

    # Sort by vacuum weight
    idx_vac = int(np.argmax(q0))
    delta_vac = 1.0 - q0[idx_vac]

    # Project remaining columns onto H_signal = span{|10>, |01>}
    # (just zero out the |00> component and renormalize)
    E_signal = E.copy()
    for k in range(K):
        if k != idx_vac:
            E_signal[2, k] = 0.0
            # renormalize (roughly) — but check E E^dagger still holds
    # Renormalize signal columns
    for k in range(K):
        if k != idx_vac:
            nrm = norm(E_signal[:, k])
            if nrm > 1e-12:
                E_signal[:, k] /= nrm

    # Check whether E_signal is close to E (for signal columns)
    signal_diff = norm(E[:, [k for k in range(K) if k != idx_vac]]
                       - E_signal[:, [k for k in range(K) if k != idx_vac]])

    return {
        "eta": eta, "phi": phi, "K": K,
        "q0": q0, "w": w,
        "idx_vac": idx_vac, "delta_vac": delta_vac,
        "signal_diff": signal_diff,
        "E_signal": E_signal,
    }

# ----------------------------------------------------------------------
# Compare full projectors P_k = |e_k><e_k| (with weights)
# ----------------------------------------------------------------------

def projectors_weighted(E):
    """Return P_k = |e_k><e_k| (each has trace = w_k)."""
    K = E.shape[1]
    return np.array([np.outer(E[:, k], E[:, k].conj()) for k in range(K)])

def compare_P(E1, E2, fixed_vac_indices=None):
    """
    Match P_k across two POVMs by maximizing sum_k |Tr(P1_k P2_perm(k))|.
    If fixed_vac_indices given, match those first.
    """
    P1 = projectors_weighted(E1)
    P2 = projectors_weighted(E2)
    K = len(P1)
    best_perm = None
    best_score = -1.0
    for perm in permutations(range(K)):
        # score: sum |Tr(P1_k P2_perm(k))| / sum(w1_k * w2_perm(k))?
        # Use Frobenius inner product of projectors:
        score = sum(abs(np.trace(P1[i] @ P2[perm[i]]).real) for i in range(K))
        if score > best_score:
            best_score = score
            best_perm = perm
    # Also: sum of weights match
    w1 = np.array([norm(E1[:, k])**2 for k in range(K)])
    w2 = np.array([norm(E2[:, k])**2 for k in range(K)])
    w_match = np.sum(np.abs(w1 - w2[list(best_perm)]))
    return best_perm, best_score, w_match

# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_structure_v10.py — detailed decomposition of E_best")
    print()
    etas = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]
    K = 4
    phi = np.pi / 4
    n_starts = 5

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
        Es[eta] = E_best

    # Per-eta decomposition
    print("=== Per-eta decomposition ===")
    all_an = {}
    for eta in etas:
        E = Es[eta]
        an = analyze(E, eta, phi)
        all_an[eta] = an
        print(f"\neta = {eta}:")
        print(f"  q0 (vacuum weights)  = {np.round(an['q0'], 4)}")
        print(f"  w_k (column norms²)  = {np.round(an['w'], 4)}")
        print(f"  idx_vac              = {an['idx_vac']}")
        print(f"  delta_vac            = {an['delta_vac']:.6f}")
        print(f"  signal_diff          = {an['signal_diff']:.6f}")

    # Compare to eta = 0.5 (full weighted projectors)
    print("\n=== Compare full projectors to eta = 0.5 ===")
    E_ref = Es[0.5]
    for eta in etas:
        perm, score, w_match = compare_P(E_ref, Es[eta])
        print(f"  eta={eta:.2f}: score={score:.4f}, "
              f"w_match={w_match:.4f}, perm={perm}")

    # Vacuum component table
    print("\n=== Vacuum component across eta ===")
    print(f"{'eta':>6} {'idx_vac':>8} {'delta_vac':>10} {'w_vac':>8} {'q_vac':>8}")
    for eta in etas:
        an = all_an[eta]
        idx = an['idx_vac']
        print(f"{eta:6.2f} {idx:>8d} {an['delta_vac']:10.6f} "
              f"{an['w'][idx]:8.4f} {an['q0'][idx]:8.4f}")

    # Check: is idx_vac consistent?
    vcs = [all_an[eta]['idx_vac'] for eta in etas]
    print(f"\nidx_vac sequence: {vcs}")
    print(f"consistent? {all(v == vcs[0] for v in vcs)}")

    # Signal columns structure
    print("\n=== Signal columns (after removing vacuum component) ===")
    for eta in [0.05, 0.5, 0.95]:
        E = Es[eta]
        an = all_an[eta]
        print(f"\n  eta = {eta}:")
        print(f"    signal column norms = {[round(norm(an['E_signal'][:, k]), 4) for k in range(4)]}")
        print(f"    E_signal columns (non-vac):")
        for k in range(4):
            if k != an['idx_vac']:
                col = an['E_signal'][:, k]
                print(f"      k={k}: {np.round(col, 4)}")

    # Decision
    print("\n=== DECISION ===")
    avg_delta_vac = np.mean([all_an[eta]['delta_vac'] for eta in etas])
    print(f"  avg delta_vac = {avg_delta_vac:.4f}")
    print(f"  If delta_vac ~ 0 -> strong vacuum component exists.")
    print(f"  If delta_vac ~ 1 -> no dedicated vacuum element.")
    print()
    print("  Decomposition hypothesis: E = [e_vac | e_1, e_2, e_3]")
    print("  - If e_vac ~ |00> -> vacuum measurement separate.")
    print("  - If e_vac mixed -> no clean decomposition.")


if __name__ == "__main__":
    main()
