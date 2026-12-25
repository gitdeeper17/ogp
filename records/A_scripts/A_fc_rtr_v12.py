#!/usr/bin/env python3
"""
A_fc_rtr_v12.py — r_tr* at K=4, eta in {0.4, 0.5, 0.9}.

Same protocol as v11 (50 starts, tol=1e-3, K=4).
Metric: r_tr* = max_Pi Tr[F_C] / Tr[F_Q].
"""

import numpy as np
from numpy.linalg import norm, eigh, svd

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

def r_tr_val(E, rho, dphi, deta, FQ_mat):
    FC = FC_matrix(E, rho, dphi, deta)
    return np.trace(FC) / np.trace(FQ_mat)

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

def optimize(K, eta, phi, n_starts, seed):
    rho = rho_matrix(phi, eta)
    dphi = drho_dphi(phi, eta)
    deta = drho_deta(phi, eta)
    FQ_mat = FQ(eta)
    rng = np.random.default_rng(seed)
    obj = lambda E: r_tr_val(E, rho, dphi, deta, FQ_mat)
    best_val = -1.0
    best_E = None
    vals = []
    for s in range(n_starts):
        E0 = random_stiefel_3xK(K, rng)
        E_opt, val = local_ascent(E0, obj, K, rng)
        vals.append(val)
        if val > best_val:
            best_val = val
            best_E = E_opt
    return best_val, np.array(vals)

def main():
    print("A_fc_rtr_v12.py — r_tr* at K=4, eta in {0.4, 0.5, 0.9}")
    print()
    K = 4
    phi = np.pi / 4
    n_starts = 50
    etas = [0.4, 0.5, 0.9]

    print(f"{'eta':>6} {'r_tr*':>12} {'std':>10} {'top-10 range':>20}")
    for eta in etas:
        rtr, vals = optimize(K, eta, phi, n_starts, seed=int(eta * 1000) + 100)
        print(f"{eta:6.2f} {rtr:12.8f} {vals.std():10.2e} "
              f"[{vals.min():.4f}, {vals.max():.4f}]")

if __name__ == "__main__":
    main()
