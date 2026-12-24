# A — QFI vs CFI: Phase + Loss (Narrowed Candidate)

Status: NARROWED NOTE — not a programme, not closed, not a benchmark.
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

## Numerical verification (2026-12-24)

Model: single photon, dual-rail, fixed balanced probe
|psi> = (|10> + |01>)/sqrt(2), phase phi + loss eta on the same arm,
vacuum |00> included in the output.

State after the channel (trace over environment):
  rho = |psi'><psi'| + ((1-eta)/2) |00><00|,
  |psi'> = (sqrt(eta) e^{-i phi} |10> + |01>)/sqrt(2).

QFIM (diagonal, no off-diagonal terms):
  F_Q = diag( 2*eta/(1+eta),  1/(2*eta*(1-eta)) )

Numerical scan over single-copy projective POVMs (500 random unitaries +
hill-climbing 1500-2000 steps) for each eta, with SLD measurements for
phase and loss as references.

### Result: r* > 1/2 in this fixed-probe class

Metric 1: r = Tr[F_C] / Tr[F_Q], W = I_2

| eta  | r* (search) | SLD(phi) | SLD(eta) |
|------|-------------|----------|----------|
| 0.10 | 0.968       | 0.000    | 5.556    |
| 0.30 | 0.838       | 0.000    | 2.381    |
| 0.50 | 0.750       | 0.000    | 2.000    |
| 0.70 | 0.869       | 0.824    | 1.961    |
| 0.90 | 0.955       | 0.947    | 5.263    |
| 0.99 | 0.995       | 0.994    | 50.25    |

At eta = 0.5: SLD(phi) and SLD(eta) both give r = 0.75.

r* > 1/2 at all points; r* -> 1 as eta -> 1.

H_A (r* <= 1/2 in the MZI single-photon class) is refuted numerically
under this metric.

### Methodological correction

Tr[F] is dominated by the largest eigenvalue. At eta = 0.10,
F_{eta,eta} = 5.556 vs F_{phi,phi} = 0.182: any POVM optimized for loss
alone gives r ~ 0.97 with zero phase information. This is not
"measurement compatibility", it is one-parameter prioritization.

Correct metric for incompatibility is in the inverse space — cost
C = Tr[W F^{-1}], as in the 2026 work:

| eta  | C_SLD | C_opt | ratio C_SLD/C_opt |
|------|-------|-------|-------------------|
| 0.10 | 5.680 | 6.490 | 0.875             |
| 0.30 | 2.587 | 3.077 | 0.841             |
| 0.50 | 2.000 | 2.250 | 0.889             |
| 0.70 | 1.634 | 1.724 | 0.948             |
| 0.90 | 1.236 | 1.246 | 0.992             |
| 0.99 | 1.025 | 1.025 | 0.9999            |

Even under the cost metric, the ratio is > 1/2 in this class and
approaches 1 at low loss.

## Interpretation

- The 1/2 in the 2026 literature is for a different object (average over
  three costs: separate / joint / probe-optimized), not for r* in the
  fixed balanced-probe class with W = I_2.
- At eta -> 1, the channel approaches unitarity; phase and loss become
  nearly compatible in this class. This is a definition-sensitivity
  result, not new physics.
- No contradiction with 2026 (different objects, different definitions).

## Pending literature reconciliation (not reopening)

- Reconcile the 1/2 of 2026 with r* under the fixed-probe class — a
  literature task, not an open mathematical question.
- Does not reopen A; recorded for documentation only.

## Outcome

- A1 (closed form vs NP-hardness): consumed (Crowley 2014 closed form;
  NP-hardness does not persist in 2x2).
- H_A (r* <= 1/2 in fixed-probe MZI): refuted numerically (r* > 1/2,
  r* -> 1 as eta -> 1).
- Next: B (Spin dynamics + CISS).
