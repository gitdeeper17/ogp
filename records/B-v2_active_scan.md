# B-v2 — Active Research Scan

Status: ACTIVE RESEARCH SCAN — not an approved research programme
Date: 2026-12-23

## Prior state

- B-v1: closed reference archive (Israeli centres map, initial literature
  review, candidate filtering). Not a programme.
- B-v2: active critical scan.

## Central temporary question

Is there a measurable gap between the quantum information theoretically
available in an open biological system, and the information the system
can actually convert into a functional output?

## Three levels (must not be conflated)

1. Existence of a quantum resource in the system.
2. Effect of that resource on a physical or chemical output.
3. Contribution of that resource to a biological function that can be
   demonstrated.

Transition between levels requires independent evidence.

## Working order

C -> A -> B

- (C) Classical Benchmark: define the fair classical reference model
  before interpreting any information gap.
- (A) QFI vs CFI: check whether the gap between available quantum
  information and extractable information is measurable and falsifiable.
- (B) Spin dynamics + CISS: test for empirical link between spin
  dynamics and biological outputs, using the previous information
  framework.

## Fair comparison constraint

Do not search for a single classical model for all biological systems.
For each context, fix:
- physical resources available,
- empirical information the model may use,
- degrees of freedom and allowed parameters,
- comparison criterion and performance measure,
- rejection conditions, fixed before seeing results.

Failure of a limited classical model is not evidence for a general
quantum advantage.

## Acceptance criteria (unchanged)

- Central question survives borrowing tools from A/C/D.
- Chain of 5-10 studies (description -> explanation -> limits -> application).
- Empirical or computational falsifiability.
- Independence from Q-CAUSE, StructOPE, Q-EPISTEMIC, closed Pilot.

## Rejection criteria (unchanged)

- Close B as a programme if: the gap is already exhausted in the
  literature; the gap is not measurable or falsifiable; the information
  advantage disappears under a fair classical model.

## Decision

Adoption of B as a research programme: deferred until acceptance criteria
are met.
Rejection: close B as a programme if rejection criteria are triggered.

## Phase 1 (current): Classical Benchmark

Question for this phase:

What are the mathematical classes of classical models that can explain
the outputs of the biological systems of interest, and what constraints
make the comparison with quantum models fair and falsifiable?

Do not move to QFI/CFI merely because the terms look promising. Move only
if a specific comparison can yield a meaningful information result.

## Round 1 status (2026-12-24) — C -> A -> B complete (all narrowed)

All three paths in the working order C -> A -> B have completed round 1:

| Path | Status | Note |
|------|--------|------|
| C (Q thermo + info) | NARROWED NOTE | `records/C_narrowed_note_CMI_ergotropy.md` |
| A (QFI vs CFI) | NARROWED NOTE, open | `records/A_narrowed_note_phase_loss.md` |
| B (CISS, Level 2) | NARROWED NOTE, comparison blocked | `records/B_narrowed_note_ciss_spinterface.md` |

No research programme approved. Acceptance criteria (chain of 5-10 studies
with description -> explanation -> limits -> application) not met —
round 1 covers description and limits only.

## What is consumed / narrowed / blocked

- C: general question consumed; narrow opening = CMI + Ergotropy,
  non-reducibility to QFI/tau, open.
- A: general question consumed; narrow opening = r* in fixed-probe MZI,
  open (numerical refutation withdrawn).
- B: general question consumed; Level 2 narrow = B1 vs Spinterface/B2,
  blocked by observable mismatch and Decision gate not passed.
  Separate-platforms comparison chosen: B1 vs Spinterface (photoinduced
  platform), B2 vs Spinterface (DC platform). No cross-platform
  comparison.

## What is needed to continue

External source material:
- C: two candidate models (same QFI, same tau, different M_proc).
- A: recomputation of r* (contradictions withdrawn) + reconciliation
  with 2026 1/2.
- B: Chiesa SI (B1), Baranov primary text (B2), Dubi 2022 ESI
  (Spinterface), Monti-Dubi 2024 PDF (photoemission).

## Next step

Stop until source material is available. Round 2 (if any) reopens
specific paths only with the corresponding external inputs.

## A — QFI vs CFI: Numerical file closed (2026-12-25)

Branch A (QFI vs CFI) is numerically closed.

### Results

- r* := r_min* (operational definition).
- r_min*(eta): 0.547 (0.1) -> 0.950 (0.9) — numerical curve.
- r_tr*(eta): diagnostic only (hides weak direction at eta=0.4).
- K=4 sufficient (K=5 no improvement); K=3 = 2/3 (constrained optimum).
- phi-independent (verified numerically).
- Optimizer uncertainty: ~1e-3.

### Rejected hypotheses

- (K-1)/K law: rejected.
- r_min* = p = (1+eta)/2 exactly: rejected (structural gap).
- Unique optimal POVM: rejected (multiplicity within 1e-3).
- Universal vacuum structure: rejected.

### Open (not programme)

- Analytic proof of r_min* <= p.
- Closed form for r_min*(eta).
- Reconciliation with 2026 literature 1/2.

### H_A status

Numerically rejected at low/medium eta; no analytic proof.

### Files

- records/A_narrowed_note_phase_loss.md (main record)
- records/A_tests_documentation.md (all 18 numerical tests)
- records/A_scripts/ (scripts)

### Not claimed

- No programme.
- No H1 proved.
- No originality claim.
- No benchmark.
