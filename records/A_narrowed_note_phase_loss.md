# A — QFI vs CFI: Phase + Loss (Narrowed Candidate)

Status: NARROWED NOTE — numerically closed (2026-12-25); not a programme, not a benchmark. No further calculations.
Date: 2026-12-24
Scope: Branch "Phase + Loss" of A (QFI vs CFI) under B-v2.

## Question (narrow)

For a specific family — joint estimation of phase φ and loss η in a fixed
interferometric model — does the gap G = F_Q − F_C have a closed form, or
does NP-hardness persist within this restricted class?

## What is consumed (do not reopen)

- General A question: "Can all quantum information be extracted?" — consumed.
  - Single parameter: SLD measurement achieves F_C = F_Q (gap closes).
  - Multi-parameter: incompatibility + HCRB + NP-hardness (no general
    criterion).
- General incompatibility results: consumed.
- Holevo bound as asymptotically achievable: consumed.
- Gap persistence (no finite-copy trick): consumed.
- NP-hardness of exact achievability (general): consumed.

## What is NOT consumed (the narrow opening)

- Phase + loss: a specific family with experimental protocol (interferometry).
- The 2026 work "Probe and measurement incompatibility in joint phase and loss
  estimation": separates probe compatibility (can one probe carry optimal QFI
  for both?) from measurement compatibility (can one measurement extract
  both?).
- Closed-form gap for this family: not established.
- NP-hardness within this restricted class: not established.

## Specific sub-question

Does the gap G = F_Q − F_C for joint phase + loss estimation admit:
(a) a closed-form expression for a fixed probe class, or
(b) a proof of NP-hardness that persists within this restricted class?

## Fair comparison constraint (from B-v2_active_scan.md)

For each context, fix before seeing results:
- physical resources available,
- empirical information the model may use,
- degrees of freedom and allowed parameters,
- comparison criterion and performance measure,
- rejection conditions.

## Reopening conditions (all required)

1. Fix the interferometric model: probe state, encoding channel, allowed
   POVMs.
2. Fix the comparison criterion (F_C vs F_Q, or a ratio/Fisher floor).
3. Identify a gap that is not reducible to known incompatibility bounds.
4. Numerical testability: show two probes with same F_Q but different F_C
   for this family, OR prove a closed form.

## Consumed references

- General QFI/CFI theory (SLD, QCRB, HCRB, Holevo).
- Incompatibility bounds.
- NP-hardness of exact achievability (general).
- 2026 phase+loss work (probe vs measurement incompatibility).

## Not claimed

- No programme.
- No H1 proved.
- No originality claim.
- No benchmark.
- No transition to experiment.
- Not to be confused with A (independent programme) in the A–E programme map.


## Outcome (updated 2026-12-24)

- A1 (closed form vs NP-hardness): consumed (Crowley 2014 closed form;
  NP-hardness does not persist in 2x2).
- H_A (r* <= 1/2 in fixed-probe MZI): **open**. The earlier numerical
  verification was flagged for internal contradictions and withdrawn:
  - SLD(phi) alone at eta=0.5 gives r = (2/3)/(8/3) = 0.25, not 0.75.
  - C_opt <= C_SLD by definition, so C_SLD/C_opt >= 1, not < 1.
  - "Both SLD give 0.75" was inconsistent with the displayed QFIM.
- No numerical refutation is claimed.

## Pending literature reconciliation (not reopening)

- Reconcile the 1/2 of 2026 with r* under the fixed-probe class: 2026 uses
  an average over three cost definitions; r* here uses fixed balanced
  probe with W = I_2 and single-copy POVMs. These are different objects.
- Literature task, not an open mathematical question.
- Does not reopen A.

## Numerical results (2026-12-25) — r_min* saturation at K>=4

Method: 50 random starts per (K, eta), complex Stiefel manifold
E E^dagger = I_3, tol=1e-3, K in {3, 4, 5}, eta in {0.4, 0.5, 0.9}.

### Main numerical values

| eta | r_min*(K=3) | r_min*(K=4) | r_min*(K=5) |
|-----|-------------|-------------|-------------|
| 0.4 | -           | 0.699       | 0.699       |
| 0.5 | 0.66666667  | 0.749       | 0.749       |
| 0.9 | -           | 0.950       | 0.950       |

- K=3 at eta=0.5: r_min* = 2/3 exactly (8 decimal digits: 0.66666667).
- Saturation at K >= 4: K=5 adds nothing (Delta <= 1e-3).
- K=3 is a constrained optimum (not a lower bound).

### Refuted hypothesis

(K-1)/K hypothesis: predicted r_min*(K=5, eta=0.5) = 4/5 = 0.80.
Actual: 0.7488. Difference 0.051 (51x tol). Refuted.

### Multiplicity (K >= 4)

At K=4 and K=5, top solutions (within 1e-3 of best) have:
- delta_vac in [0.14, 0.62] at eta=0.5 (std ~ 0.15)
- idx_vac distributed across {0, 1, 2, 3, 4}
- pairwise projector scores 1.5-2.4 / 4 (not permutations of each other)

Conclusion: no unique vacuum-separated structure. Multiplicity is real
within 1e-3, not numerical noise. Element 4 (the "extra" beyond K=3)
breaks the K=3 uniqueness by adding degrees of freedom.

### K=3 stability (contrast)

At K=3 (eta=0.5), top solutions share vacuum-separated structure:
delta_vac is small for all top solutions. K=3 has a (near-)unique
optimum. This is consistent with the constrained optimum at 2/3.

### What is NOT claimed

- No analytic derivation of r_min*(eta).
- No claim that K=4 is globally sufficient (only that K=5 adds no
  improvement at the tested points).
- No claim that K=3 structure extends to K>=4.
- No claim about r^* (operational), only r_min*.
- r_min*(eta) at intermediate eta not yet mapped (only 0.4, 0.5, 0.9).

### Status

A_sld_check: PASS (previous).
A_fc_optimization_v3: monotonicity ALL PASS.
A_fc_isotropy_v8: M ~ c(eta) I_2 (eps_iso < 1e-7).
A_fc_structure_v9/v10/v11: multiplicity at K>=4; K=3 unique.
r_min* saturation: confirmed at K >= 4 (eta in {0.4, 0.5, 0.9}).

Pending:
- r_tr* at K=4, eta in {0.4, 0.5, 0.9} (comparison with r_min*).
- Full eta scan of r_min*(eta) at K=4.
- Optional: analytic derivation of K=3 (2/3) structure.

## r_tr* results and operational definition of r* (2026-12-25)

### r_tr* at K=4 (same protocol as r_min*)

| eta | r_min* | r_tr* | difference |
|-----|--------|-------|------------|
| 0.4 | 0.69928133 | 0.78475336 | 0.085 |
| 0.5 | 0.74962983 | 0.75000000 | 0.0004 |
| 0.9 | 0.94999249 | 0.95503597 | 0.005 |

### Interpretation

- eta=0.4: r_tr* overestimates by 0.085 (hides weak direction).
  r_tr* alone is misleading for incompatibility.
- eta=0.5: r_min* = r_tr* = 0.75 (balanced; both metrics agree).
- eta=0.9: r_min* ~ r_tr* ~ 0.95 (near-unitary; incompatibility weak).

### phi-independence check

At phi=0 vs phi=pi/4 (same K=4, n_starts=50, tol=1e-3):
r_tr*(phi=0) = r_tr*(phi=pi/4) for all eta.
Phi does NOT affect r_min* or r_tr*.
Balanced point at eta=0.5 is genuine (not a phi artifact).

### Operational definition of r* (chosen)

r* := r_min*.

Rationale:
- r_tr* hides weak-direction loss (eta=0.4: 0.785 vs 0.699).
- r_min* is the true worst-direction ratio: the quantity that
  answers "what fraction of QFI is guaranteed in every direction?".
- r_min* = r_tr* at eta=0.5 (balanced); no contradiction.
- r_min* = r_tr* ~ at eta=0.9 (near-unitary); no contradiction.

This definition is consistent with the H_A block:
the operational r* (r_min*) does not coincide with the 1/2 from
the 2026 literature (which averages over three costs). Different
objects, different definitions.

### What is NOT claimed

- No analytic formula for r_min*(eta).
- No claim that K=4 is globally optimal (only saturation vs K=5).
- No claim about r* beyond r_min* definition.
- phi-independence verified at pi/4 and 0 only (not pi/2; low risk).

### Status

A_narrowed_note now contains:
- SLD/QFI verification (PASS).
- r_min* saturation at K>=4 (eta in {0.4, 0.5, 0.9}).
- Refuted (K-1)/K hypothesis.
- Multiplicity at K>=4 (no unique vacuum structure).
- r_tr* values and comparison.
- phi-independence of r_min*/r_tr*.
- Operational definition: r* := r_min*.

## Status update (2026-12-25) — r* defined, numerical file closed

Operational definition (Stage 4, evidence-based):
  r* := r_min* = max_Pi lambda_min(F_Q^{-1/2} F_C(Pi) F_Q^{-1/2})
  r_tr* retained as secondary diagnostic only (it hides worst-direction
  weakness: r_tr* = 0.785 vs r_min* = 0.699 at eta = 0.4).

Numerical results (v11/v12, K=4, 50 starts, tol=1e-3,
optimizer uncertainty ~1e-3):
  r_min*(eta): 0.547 (0.1), 0.597 (0.2), 0.648 (0.3), 0.699 (0.4),
               0.750 (0.5), 0.800 (0.6), 0.850 (0.7), 0.900 (0.8),
               0.950 (0.9).
  r_tr*(eta): 0.785 (0.4), 0.750 (0.5), 0.955 (0.9).
  r_tr* phi-independent (phi = 0 vs pi/4 identical to 8 digits).
  r_min* phi-independence by argument, not direct numerical test.

Rejected hypotheses:
(K-1)/K law: rejected (K=5 gives 0.749, not 0.80, at eta = 0.5).
r_min* = p = (1+eta)/2 exactly: rejected as equality; p remains
    an approximate upper bound (structural deficit at low eta,
    not a K constraint: K=5 does not close the gap).
Unique optimal POVM: rejected (multiplicity within 1e-3 at K >= 4).
Universal vacuum structure: rejected (delta_vac varies widely).

H_A (full/near compatibility in joint (phi, eta) estimation):
numerically rejected at low/medium eta; approaches 1 only as
eta -> 1 where loss vanishes. No analytic closed form; no analytic
proof of incompatibility. A remains a narrowed note, not a programme.

### phi-independence — direct numerical check for r_min*

At eta=0.5, K=4, n_starts=20:
  r_min*(phi=pi/4) = 0.74962983
  r_min*(phi=0)    = 0.74961148
Difference: 1.8e-5 (within optimizer uncertainty ~1e-3).

=> r_min* is phi-independent (verified numerically, not only by argument).
=> Both r_min* and r_tr* are phi-independent.

A numerical file is now closed without the phi caveat.
