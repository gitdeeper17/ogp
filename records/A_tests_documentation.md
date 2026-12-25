# A — Tests Documentation (Phase + Loss, QFI vs CFI)

Status: Documentation of numerical tests. A is closed numerically.
Date: 2026-12-25
Scope: Branch "Phase + Loss" of A (QFI vs CFI) under B-v2.

---

## Model

- Single photon, dual-rail, balanced probe: |psi> = (|10> + |01>)/sqrt(2)
- Phase phi + loss eta on the same arm; vacuum |00> observed.
- State: rho = |v><v| + ((1-eta)/2)|00><00|,
  v = (sqrt(eta) e^{-i phi} |10> + |01>)/sqrt(2).
- Basis: {|10>, |01>, |00>}.

---

## Test scripts (chronological)

### 1. A_sld_check.py — SLD / QFI verification

Status: PASS.
- SLD solved numerically via lstsq; compared to closed-form.
- QFI computed from SLD; compared to analytic formula.
- L_phi unique; L_eta non-unique on kernel (rank-2 rho in C^3).
- Both L_phi and L_eta residuals < 2e-16.
- F_Q = diag(2*eta/(1+eta), 1/(2*eta*(1-eta))) confirmed to < 2e-16.
- F_Q,phi_eta = 0 confirmed (< 2e-18).
- Test grid: eta in {0.2, 0.5, 0.8}, phi in {0, pi/4, pi/2}; limits 0.01, 0.99.

### 2. A_fc_optimization.py — rank-1 POVM optimization (v1)

Status: FAIL (scipy missing; fixed).
- Optimization over complex Stiefel E E^dagger = I_3, K in {3,4,6,9}.
- r_min*: 0.333 (K=3, eta=0.2) -> 0.597 (K=4).
- r_tr*: 0.9036 (eta=0.2) -> 0.75 (eta=0.5).
- Local optimizer issue: K=4 vs K=6 non-monotonic (r_min*).

### 3. A_fc_optimization_v2.py — warm-start + monotonicity

Status: warm-start broken (warm_before=None for K=4,6,9).
- Same grid; K=3 -> 4 -> 6 -> 9.
- Monotonicity failed at K=4 -> 6 (r_min*).
- Cause: warm_start split only 1 column; for K-jumps > 1 failed.

### 4. A_fc_optimization_v3.py — fixed warm-start

Status: PASS (monotonicity ALL PASS).
- Warm-start splits (K - prev_K) columns.
- Split test: d(r_min) = d(r_tr) = 0 (within machine precision).
- r_min*: eta=0.2 -> 0.598 (K=4), 0.598 (K=6), 0.598 (K=9).
- r_tr*: eta=0.2 -> 0.9036 (all K).
- K=4 sufficient at tested points (saturation).

### 5. A_fc_optimization_v4.py — extended eta scan (K=4)

Status: PASS (n_starts=12).
- eta in {0.05, 0.1, 0.2, ..., 0.95}; K=4.
- r_min*: 0.5168 (0.05) -> 0.9750 (0.95).
- r_tr*: 0.9910 (0.05) -> 0.9765 (0.95).
- n_best=1/12 for most eta (optimizer local minima problem).

### 6. A_fc_optimization_v5.py — convergence test (n_starts=50)

Status: PASS.
- eta in {0.05, 0.1, 0.2, 0.3, 0.7}; K=4; n_starts=50; warm-start.
- r_min*: 0.5225 (0.05) -> 0.8499 (0.7) — improved vs v4.
- Delta = (1+eta)/2 - r_min*: 0.0025 (0.05) -> 0.0001 (0.7).
- Delta shrinks with eta (but still > 0).

### 7. A_fc_optimization_v6.py — K-scan with warm-start

Status: PASS (saturation confirmed).
- eta in {0.05, 0.2, 0.5, 0.7}; K in {4, 6, 9}; n_starts=50.
- r_min* (K=9 vs K=4): differences < 2e-6 (all eta).
- K=4 sufficient.
- n_best=1/50 for most points.

### 8. A_fc_structure_v7.py — structural analysis

Status: M = c(eta) I_2 discovered.
- M = F_Q^{-1/2} F_C F_Q^{-1/2}.
- M ≈ c(eta) I_2 (eigenvalues degenerate).
- v_min angle varies across eta — but eigenvectors undefined when
  eigenvalues equal (M = c I).
- Angle analysis was misleading; abandoned.

### 9. A_fc_isotropy_v8.py — isotropy test

Status: PASS (M = c I_2 confirmed).
- eps_iso = ||M - c I_2||_F / ||M||_F < 1e-7 (all eta).
- off_diag < 4e-8.
- c(eta) vs (1+eta)/2: differences up to 0.004 (eta=0.05).
- c(eta) ≈ 0.4968 + 0.5041 eta (linear fit); residual 1.6e-3.

### 10. A_fc_structure_v9.py — compare projectors across eta

Status: No universal framework.
- Best match score between consecutive eta: 1.5-2.4 / 4.
- No fixed POVM framework across eta.
- One column near |00> at eta=0.5 (vacuum component).

### 11. A_fc_structure_v10.py — vacuum decomposition

Status: Mixed.
- delta_vac (1 - max_k |<00|e_k>|^2): varies widely.
- eta=0.5: delta_vac = 0.0024 (near zero) — vacuum separated.
- eta=0.9: delta_vac = 0.0000 — vacuum separated.
- eta=0.4: delta_vac = 0.179 — vacuum mixed.
- Not a universal structure.

### 12. A_fc_stability_v11.py — stability at eta in {0.4, 0.5, 0.9}

Status: MULTIPLICITY confirmed.
- n_starts=50; top-10 within 1e-3.
- eta=0.5: delta_vac in [0.0004, 0.469] (std 0.207).
- eta=0.9: delta_vac in [0.000006, 0.347] (std 0.104).
- idx_vac distributed across {0,1,2,3}.
- Pairwise scores 1.5-2.4/4 (different structures).
- Multiplicity is real (50 independent starts).

### 13. K=3 test (eta=0.5)

Status: r_min*(K=3) = 2/3 exactly.
- K=3 gives 0.66666667 at eta=0.5.
- K=4 gives 0.749 (3/4).
- K=4 element is essential (+0.083).
- K=3 has unique vacuum-separated structure (contrast with K>=4).

### 14. K=5 test (eta in {0.4, 0.5, 0.9})

Status: SATURATION (no improvement).
- K=5 vs K=4 at eta=0.5: 0.7488 vs 0.7496 (slightly lower).
- K=5 vs K=4 at eta=0.9: 0.9500 vs 0.9500.
- Refutes (K-1)/K hypothesis (would give 4/5 = 0.80).
- K=4 is sufficient; K=3 is a constrained optimum.

### 15. A_fc_rtr_v12.py — r_tr* at K=4

Status: PASS.
- r_tr*: 0.78475336 (0.4), 0.75000000 (0.5), 0.95503597 (0.9).
- r_tr* > r_min* at eta=0.4 (0.785 vs 0.699) — hides weak direction.
- r_tr* = r_min* at eta=0.5 (balanced).
- r_tr* ≈ r_min* at eta=0.9 (near-unitary).

### 16. phi-independence (eta=0.5)

Status: PASS.
- r_tr*(phi=0) = r_tr*(phi=pi/4) to 8 digits.
- r_min*(phi=0) = 0.74961148 vs 0.74962983 (difference 1.8e-5).
- Both metrics phi-independent.

### 17. Full eta scan (K=4, 20 starts)

Status: PASS (curve).
- r_min*: 0.5468 (0.1), 0.5960 (0.2), 0.6480 (0.3), 0.6988 (0.4),
  0.7496 (0.5), 0.7996 (0.6), 0.8499 (0.7), 0.9000 (0.8), 0.9500 (0.9).
- Monotonic, smooth curve.
- Hypothesis r_min* = p = (1+eta)/2: approximate upper bound (not exact).
- Low-eta gap (50 starts): eta=0.1 -> 0.5468 (gap 0.0032);
  eta=0.2 -> 0.5973 (gap 0.0027).

### 18. K=5 at low eta ({0.1, 0.2})

Status: NO IMPROVEMENT (gap is structural).
- K=5 at eta=0.1: 0.54784 (vs K=4 0.54683; gap 0.0022 to p=0.55).
- K=5 at eta=0.2: 0.59631 (vs K=4 0.59726; lower — optimizer noise).
- K=5 < K=4 at eta=0.2 violates monotonicity — optimizer noise
  confirmed ~1e-3.
- Gap to p is not a K constraint; it is structural.

---

## Key numerical results

### r_min*(eta) at K=4 (50 starts where available)

| eta | r_min* | r_tr* | p = (1+eta)/2 |
|-----|--------|-------|---------------|
| 0.1 | 0.5468 | - | 0.550 |
| 0.2 | 0.5973 | - | 0.600 |
| 0.3 | 0.6480 | - | 0.650 |
| 0.4 | 0.6988 | 0.7848 | 0.700 |
| 0.5 | 0.7496 | 0.7500 | 0.750 |
| 0.6 | 0.7996 | - | 0.800 |
| 0.7 | 0.8499 | - | 0.850 |
| 0.8 | 0.9000 | - | 0.900 |
| 0.9 | 0.9500 | 0.9550 | 0.950 |

### K dependence

| eta | K=3 | K=4 | K=5 |
|-----|-----|-----|-----|
| 0.1 | - | 0.5468 | 0.5478 |
| 0.2 | - | 0.5973 | 0.5963 |
| 0.4 | - | 0.6988 | 0.6993 |
| 0.5 | 0.6667 | 0.7496 | 0.7488 |
| 0.9 | - | 0.9500 | 0.9500 |

### Saturation

- K=4 sufficient (K=5 no improvement at any tested eta).
- K=3 is a constrained optimum (2/3 at eta=0.5).

---

## Rejected hypotheses

1. **(K-1)/K law**: K=5 gives 0.749, not 0.80. Refuted.
2. **r_min* = (1+eta)/2 exactly**: gap of 0.003 at eta=0.1 (structural,
   not K-constraint). Rejected as equality; p remains approximate upper bound.
3. **Unique optimal POVM**: multiplicity within 1e-3 at K >= 4. Refuted.
4. **Universal vacuum structure**: delta_vac varies widely (0.0004 to 0.47).
   Refuted.
5. **M = c I_2**: confirmed (eps_iso < 1e-7). Not rejected.

---

## Operational definition

r* := r_min* = max_Pi lambda_min(F_Q^{-1/2} F_C(Pi) F_Q^{-1/2})

Rationale:
- r_tr* hides worst-direction weakness (0.785 vs 0.699 at eta=0.4).
- r_min* is the governing metric.
- r_min* = r_tr* at eta=0.5 (balanced); no contradiction.
- r_min* ≈ r_tr* at eta=0.9 (near-unitary); no contradiction.

---

## Optimizer uncertainty

- ~1e-3 (confirmed by K=5 < K=4 violation at eta=0.2).
- All r_min* values are reported with ±1e-3.
- Differences below 1e-3 are not significant.

---

## Limitations (A numerical file)

- No analytic closed form for r_min*(eta).
- No analytic proof of r_min* <= p.
- No proof of global optimality at any K.
- No comparison with the 2026 literature 1/2 (different objects:
  r* = r_min* vs 1/2 = average over three costs).
- K=4 sufficient only for tested eta (0.1-0.9); K=6 not tested at
  low eta (but K=5 no improvement).

---

## Status

A narrowed note. Numerical file closed.

- r_min*(eta) curve: numerical, monotonic, p as approximate upper bound.
- r_tr*(eta): diagnostic only.
- r* := r_min*.
- phi-independent: verified for both metrics.
- K=4 sufficient (saturation).
- Rejected hypotheses: (K-1)/K, r_min* = p, unique POVM, universal structure.
- Optimizer uncertainty: ~1e-3.

Open (not a programme):
- Analytic proof of r_min* <= p.
- Closed form for r_min*(eta).
- Reconciliation with 2026 literature (1/2).
- Analytic derivation of K=3 (2/3) structure.

Not claimed:
- No programme.
- No H1 proved.
- No originality claim.
- No benchmark.
- No claim beyond the tested K=4 POVMs (with K=5 saturation check).

H_A status: numerically rejected at low/medium eta; no analytic proof.

"""
