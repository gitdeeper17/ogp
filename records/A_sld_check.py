#!/usr/bin/env python3
"""
A_sld_check.py — Independent numerical verification of SLD and QFI
for the Phase + Loss model (A — QFI vs CFI, narrowed candidate).

Key point: L_eta is NOT unique on the kernel of rho (rho has rank 2 in C^3).
We therefore verify:
  - residual of the numerical L_eta,
  - residual of the closed-form L_eta,
and do NOT require L_eta_num == L_eta_closed.
"""
import numpy as np
from numpy.linalg import norm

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

def solve_sld(rho, drho, rcond=1e-12):
    n = rho.shape[0]
    I = np.eye(n, dtype=complex)
    A = 0.5 * (np.kron(rho.T, I) + np.kron(I, rho))
    b = drho.flatten(order='F')
    L_vec, _, _, _ = np.linalg.lstsq(A, b, rcond=rcond)
    L = L_vec.reshape((n, n), order='F')
    L = 0.5 * (L + L.conj().T)
    res = drho - 0.5 * (L @ rho + rho @ L)
    return L, np.linalg.norm(res)

def residual_of(rho, drho, L):
    return norm(drho - 0.5 * (L @ rho + rho @ L))

def qfi_numeric(rho, L_i, L_j):
    return 0.5 * np.trace(rho @ (L_i @ L_j + L_j @ L_i)).real

def qfi_matrix_numeric(rho, Ls):
    F = np.zeros((len(Ls), len(Ls)), dtype=float)
    for i in range(len(Ls)):
        for j in range(len(Ls)):
            F[i, j] = qfi_numeric(rho, Ls[i], Ls[j])
    return F

def L_phi_closed(phi, eta):
    L = np.zeros((3, 3), dtype=complex)
    L[0, 1] = -2j * np.sqrt(eta) * np.exp(-1j * phi) / (1.0 + eta)
    L[1, 0] = 2j * np.sqrt(eta) * np.exp(1j * phi) / (1.0 + eta)
    return L

def L_eta_closed(phi, eta):
    L = np.zeros((3, 3), dtype=complex)
    L[0, 0] = 1.0 / eta
    L[2, 2] = -1.0 / (1.0 - eta)
    return L

def FQ_closed(eta):
    return np.diag([2.0 * eta / (1.0 + eta), 1.0 / (2.0 * eta * (1.0 - eta))])

def check_hermitian(M, tol=1e-10):
    return norm(M - M.conj().T) < tol

def check_psd(M, tol=1e-10):
    evals = np.linalg.eigvalsh(M)
    return evals.min() > -tol, evals.min()

def run_point(eta, phi):
    print(f"\n=== eta = {eta}, phi = {phi} ===")
    rho = rho_matrix(phi, eta)
    dphi = drho_dphi(phi, eta)
    deta = drho_deta(phi, eta)

    L_phi_num, res_phi_num = solve_sld(rho, dphi)
    L_eta_num, res_eta_num = solve_sld(rho, deta)
    L_phi_cl = L_phi_closed(phi, eta)
    L_eta_cl = L_eta_closed(phi, eta)

    # Closed-form residuals (independent)
    res_phi_cl = residual_of(rho, dphi, L_phi_cl)
    res_eta_cl = residual_of(rho, deta, L_eta_cl)

    # SLD difference — informative only, NOT a pass/fail criterion for L_eta
    diff_phi = norm(L_phi_num - L_phi_cl)
    diff_eta = norm(L_eta_num - L_eta_cl)

    print(f"  trace(rho) = {np.trace(rho).real:.10f}")
    print(f"  rho PSD? {check_psd(rho)}")
    print(f"  residual SLD(phi) num = {res_phi_num:.3e}")
    print(f"  residual SLD(phi) cl  = {res_phi_cl:.3e}")
    print(f"  residual SLD(eta) num = {res_eta_num:.3e}")
    print(f"  residual SLD(eta) cl  = {res_eta_cl:.3e}")
    print(f"  ||L_phi_num - L_phi_closed||_F = {diff_phi:.3e}  (informative only)")
    print(f"  ||L_eta_num - L_eta_closed||_F = {diff_eta:.3e}  (NOT a criterion — kernel non-uniqueness)")
    print(f"  Hermitian L_phi? {check_hermitian(L_phi_num)}")
    print(f"  Hermitian L_eta? {check_hermitian(L_eta_num)}")

    # QFI: use the closed-form SLD (a valid representative)
    FQ_from_cl = qfi_matrix_numeric(rho, [L_phi_cl, L_eta_cl])
    FQ_cl = FQ_closed(eta)

    print(f"  F_Q (from closed-form SLD) =\n{FQ_from_cl}")
    print(f"  F_Q closed                 =\n{FQ_cl}")
    print(f"  ||F_Q - F_Q_closed||_F = {norm(FQ_from_cl - FQ_cl):.3e}")
    print(f"  F_Q,phi_eta = {FQ_from_cl[0, 1]:.3e}")
    print(f"  F_Q symmetric? {norm(FQ_from_cl - FQ_from_cl.T) < 1e-10}")
    print(f"  F_Q PSD? {check_psd(FQ_from_cl)}")

    return {
        "eta": eta, "phi": phi,
        "res_phi_num": res_phi_num, "res_phi_cl": res_phi_cl,
        "res_eta_num": res_eta_num, "res_eta_cl": res_eta_cl,
        "diff_phi": diff_phi, "diff_eta": diff_eta,
        "FQ_diff": norm(FQ_from_cl - FQ_cl),
        "off_diag": FQ_from_cl[0, 1],
    }

def run_limits():
    print("\n=== LIMITS: eta -> 0, eta -> 1 ===")
    for eta in [0.01, 0.99]:
        phi = 0.3
        rho = rho_matrix(phi, eta)
        dphi = drho_dphi(phi, eta)
        deta = drho_deta(phi, eta)
        L_phi_cl = L_phi_closed(phi, eta)
        L_eta_cl = L_eta_closed(phi, eta)
        res_phi_cl = residual_of(rho, dphi, L_phi_cl)
        res_eta_cl = residual_of(rho, deta, L_eta_cl)
        FQ_from_cl = qfi_matrix_numeric(rho, [L_phi_cl, L_eta_cl])
        FQ_cl = FQ_closed(eta)
        print(f"  eta = {eta}")
        print(f"    residual SLD(phi) cl = {res_phi_cl:.3e}")
        print(f"    residual SLD(eta) cl = {res_eta_cl:.3e}")
        print(f"    F_Q (from closed-form) diag = {np.diag(FQ_from_cl)}")
        print(f"    F_Q closed            diag = {np.diag(FQ_cl)}")
        print(f"    ||F_Q - F_Q_closed||_F = {norm(FQ_from_cl - FQ_cl):.3e}")

def main():
    print("A_sld_check.py — SLD / QFI numerical verification")
    print("Phase + Loss model. L_eta non-uniqueness on kernel is expected.")
    results = []
    for eta in [0.2, 0.5, 0.8]:
        for phi in [0.0, np.pi/4, np.pi/2]:
            results.append(run_point(eta, phi))
    run_limits()

    print("\n=== SUMMARY ===")
    hdr = f"{'eta':>5} {'phi':>7} {'res_phi_n':>11} {'res_phi_c':>11} {'res_eta_n':>11} {'res_eta_c':>11} {'FQ_diff':>10} {'off':>10}"
    print(hdr)
    for r in results:
        print(f"{r['eta']:5.2f} {r['phi']:7.3f} "
              f"{r['res_phi_num']:11.2e} {r['res_phi_cl']:11.2e} "
              f"{r['res_eta_num']:11.2e} {r['res_eta_cl']:11.2e} "
              f"{r['FQ_diff']:10.2e} {r['off_diag']:10.2e}")

    all_ok = all(
        r['res_phi_num'] < 1e-8 and r['res_phi_cl'] < 1e-8 and
        r['res_eta_num'] < 1e-8 and r['res_eta_cl'] < 1e-8 and
        r['FQ_diff'] < 1e-6 and abs(r['off_diag']) < 1e-8
        for r in results
    )
    print()
    print("PASS: all residuals and QFI within tolerance." if all_ok
          else "FAIL: some checks exceed tolerance — investigate.")

if __name__ == "__main__":
    main()
