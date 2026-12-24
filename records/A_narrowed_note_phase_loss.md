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
