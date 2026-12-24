# A — SLD / QFI Verification (Phase + Loss)

Status: VERIFIED — numerical and analytic agreement.
Date: 2026-12-24
Script: `records/A_sld_check.py`

## Model

```

rho(phi, eta) = |v><v| + ((1-eta)/2) |00><00|
v = (sqrt(eta) e^{-i phi} |10> + |01>) / sqrt(2)

```

Basis: {|10>, |01>, |00>}.

## Verified formulas

```

L_phi = [ 0                      -2i sqrt(eta) e^{-i phi}/(1+eta)  0 ]
[ +2i sqrt(eta) e^{+i phi}/(1+eta)  0                     0 ]
[ 0                        0                              0 ]

L_eta = diag(1/eta, 0, -1/(1-eta))

F_Q = diag( 2 eta/(1+eta),  1/(2 eta (1-eta)) ),   F_Q,phi_eta = 0

```

Domain: 0 < eta < 1.

## Numerical verification (independent of closed forms)

Method:
- rho and derivatives built directly.
- SLD solved linearly via `lstsq` (not from closed forms).
- QFI computed from the numeric SLD.
- Residuals checked independently for numeric and closed-form SLDs.

Test grid: eta in {0.2, 0.5, 0.8}, phi in {0, pi/4, pi/2}.
Limits: eta = 0.01, 0.99.

## Results (PASS)

| Quantity | Range (all points) |
|---|---|
| trace(rho) | 1.0000000000 |
| rho min eigenvalue | > -1e-17 |
| residual SLD(phi), numeric | < 1e-16 |
| residual SLD(phi), closed | < 1e-16 |
| residual SLD(eta), numeric | < 4e-16 |
| residual SLD(eta), closed | < 2e-16 |
| ||L_phi_num - L_phi_closed||_F | < 2e-15 |
| ||F_Q_num - F_Q_closed||_F | < 2e-16 |
| F_Q,phi_eta (off-diagonal) | < 2e-18 |
| F_Q symmetric | True |
| F_Q PSD | min eig > 0.33 |

## Note on L_eta non-uniqueness

rho has rank 2 in C^3 (kernel dim 1). The SLD equation does not fix
L_eta on the kernel. The numerical `lstsq` solution and the closed form
differ by a kernel-supported term; ||L_eta_num - L_eta_closed||_F is
therefore nonzero and eta-dependent (4.17 at eta=0.2, 1.33 at eta=0.5,
0.69 at eta=0.8). This is expected and is NOT a failure.

Residuals of BOTH representatives are < 2e-16.

## Consequence

F_Q is independent of the choice of SLD representative. Verified:
numerical and closed-form F_Q agree to < 2e-16 at all tested points.

## Status

A_sld_check: PASS.

Next: F_C(Pi) for rank-1 POVMs, then optimization of r_min* and
r_tr*.
