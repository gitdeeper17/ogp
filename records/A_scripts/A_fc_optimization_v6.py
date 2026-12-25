#!/usr/bin/env python3
"""
A_fc_optimization_v6.py — K-scan for r_min* with warm-start via splitting.

Grid: eta in {0.05, 0.2, 0.5, 0.7}, K in {4, 6, 9}, n_starts=50,
phi=pi/4.

Warm-start: best E at K -> split columns -> seed for K' (K' - K splits).
Split test: verify r_min*(split(E)) == r_min*(E) within tol.

Decision:
  - Monotonic growth with K -> K=4 not sufficient.
  - Stabilization -> K=4 sufficient (or K is not the limiting factor).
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

def split_columns(E, n_splits):
    """Split n_splits columns into two equal halves (preserves E E^dagger)."""
    if n_splits <= 0:
        return E.copy()
    cols = E.shape[1]
    n_splits = min(n_splits, cols)
    new_cols = []
    done = 0
    for k in range(cols):
        if done < n_splits:
            ek = E[:, k:k+1]
            new_cols.append(ek / np.sqrt(2))
            new_cols.append(ek / np.sqrt(2))
            done += 1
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
    err = stiefel_error(best_E)
    FC_best = FC_matrix(best_E, rho, dphi, deta)
    min_eig_diff = eigvalsh(FQ_mat - FC_best).min()

    return {
        "eta": eta, "K": K,
        "best": best_val,
        "mean": vals.mean(),
        "std": vals.std(),
        "n_starts": n_starts,
        "n_reached_best": n_reached,
        "stiefel_err": err,
        "min_eig_FQ_FC": min_eig_diff,
        "E_best": best_E,
    }

# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("A_fc_optimization_v6.py — K-scan for r_min* with warm-start")
    print()
    etas = [0.05, 0.2, 0.5, 0.7]
    Ks = [4, 6, 9]
    phi = np.pi / 4
    n_starts = 50

    all_results = []

    for eta in etas:
        print(f"\n=== eta = {eta} ===")
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        FQ_mat = FQ(eta)
        FQ_ih = FQ_inv_half(eta)

        prev_K = None
        prev_E = None
        prev_val = None

        for K in Ks:
            # Warm-start via splitting
            if prev_E is not None and K > prev_K:
                n_splits = K - prev_K
                E_ws = split_columns(prev_E, n_splits)
                assert E_ws.shape[1] == K, f"split produced {E_ws.shape[1]} columns, expected {K}"
                # Split test
                v_ws = r_min_val(E_ws, rho, dphi, deta, FQ_ih)
                split_ok = abs(v_ws - prev_val) < 1e-9
                print(f"  [K={K}] warm-start: split from K={prev_K} "
                      f"(n_splits={n_splits}); split_test OK? {split_ok} "
                      f"(v_before={prev_val:.6f}, v_after={v_ws:.6f})")
            else:
                E_ws = None

            res = optimize_at_K(K, eta, phi, rho, dphi, deta,
                                FQ_mat, FQ_ih, n_starts=n_starts,
                                seed=int(eta * 1000) + K,
                                warm_E=E_ws)
            all_results.append(res)

            print(f"  [K={K}] best={res['best']:.6f}, std={res['std']:.2e}, "
                  f"n_best={res['n_reached_best']}/{n_starts}, "
                  f"stiefel={res['stiefel_err']:.2e}, "
                  f"min_eig={res['min_eig_FQ_FC']:.2e}")

            if prev_val is not None:
                diff = res['best'] - prev_val
                print(f"  [K={K}] improvement vs K={prev_K}: "
                      f"{diff:+.6f}  ({'IMPROVED' if diff > 1e-6 else 'NO CHANGE'})")

            prev_K = K
            prev_E = res["E_best"]
            prev_val = res["best"]

    # Summary
    print("\n=== SUMMARY (r_min*, K-scan) ===")
    print(f"{'eta':>6} {'K':>4} {'best':>10} {'std':>10} {'n_best':>8} {'min_eig':>10}")
    for r in all_results:
        print(f"{r['eta']:6.2f} {r['K']:4d} {r['best']:10.6f} "
              f"{r['std']:10.2e} {r['n_reached_best']:3d}/{r['n_starts']:2d} "
              f"{r['min_eig_FQ_FC']:10.2e}")

    # Per-eta summary
    print("\n=== Per-eta K-scan ===")
    print(f"{'eta':>6} {'K=4':>10} {'K=6':>10} {'K=9':>10} {'K=6 vs K=4':>12} {'K=9 vs K=4':>12}")
    for eta in etas:
        rs = [r for r in all_results if r['eta'] == eta]
        vals = {r['K']: r['best'] for r in rs}
        print(f"{eta:6.2f} {vals[4]:10.6f} {vals[6]:10.6f} {vals[9]:10.6f} "
              f"{vals[6] - vals[4]:+12.6f} {vals[9] - vals[4]:+12.6f}")

    print()
    print("DECISION:")
    print("  - Monotonic growth K=4 -> 6 -> 9 -> K=4 NOT sufficient.")
    print("  - Stabilization -> K=4 sufficient (or K is not the limiting factor).")


if __name__ == "__main__":
    main()
