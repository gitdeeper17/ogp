# Decision — Operational Geometry Preservation (v1.3-minimal)

Status: CLOSED — negative result
Date: 2026-12-23
Version: v1.3-minimal (frozen protocol)
Protocol: records/preregistration.md
Config: configs/v1.3-minimal.yaml
Seeds: 15 (paired quantum/classical, base_seed 1,300,000 + b, b=0..14)
Latent dim (primary): 8

## Decision

Per preregistration §8, H1 is not supported:
- Delta_Q^(P) = 0 for all 15 seeds (Wilcoxon statistic=0.0, p=NaN due to
  degenerate zero-difference input; H0 not rejected; repetition criterion
  11/15 not met).
- No violations of learned contraction (s_f > 0) inside the conditioning
  envelope (tau_m = 0.02, |e_pre| <= 0.02, |e_post| <= 0.02) in any seed,
  system, or channel strength.

Pilot Research Project — Operational Geometry Preservation:
CLOSED at Level 1 (pilot). Does NOT advance to Level 2 or Level 3 in this form.

## Summary of results (primary metric P_viol_env)

| group  | n_env range      | viol in env | viol out env | max s_f     |
|--------|------------------|-------------|--------------|-------------|
| (q,B1) | 17,457 – 19,298  | 0           | 30           | 1.48e-3     |
| (q,B2) | 13,074 – 23,666  | 0           | 0            | -6.66e-4    |
| (c,B1) | 64 – 205         | 0           | 2,452        | 7.14e-4     |
| (c,B2) | 6,874 – 7,196    | 0           | 0            | -5.30e-8    |

- p99(s_f) < 0 in nearly all groups.
- (c,B1) out-of-envelope violations (2,452) have max s_f = 7.14e-4
  (noise scale); n_env in (c,B1) is small (64–205) because the weak
  channel produces small m in most pairs. Recorded as a design
  observation, not a result.

## TOST note

TOST on Theta^(P) returns CI90 = [0, 0], passes = true. This is NOT
interpretable as equivalence: Delta_Q = Delta_C = 0 identically in every
seed. The TOST result is degenerate and is not reported as a finding.

## What this result does NOT claim

- Universal preservation of CPTP contraction by learned representations.
- Absence of any failure outside the conditioning envelope.
- Quantum-specific mechanism. Classical control behaves the same way.
- A new quantum principle.

## What this result DOES claim (bounded)

An MLP (128–128, ReLU + LayerNorm, d=8) trained to match Bures distances
on single-qubit states with r in [0.90, 1.00] preserves the CPTP
contraction under depolarizing channels at lambda = 0.05 and lambda = 0.40
on post-channel states, within the tested conditioning envelope and seed
budget, for both quantum and classical branches.

## Prohibited after this result

- Do NOT change tau_m or epsilon post hoc.
- Do NOT use out-of-envelope (c,B1) violations as evidence.
- Do NOT generalize to a "quantum principle" or "general phenomenon".
- Do NOT expand to dephasing / amplitude damping without a fresh
  preregistration.

## Follow-up (optional, separate programme)

A separate, freshly preregistered question: does the MLP preserve
contraction because contraction is inherited from the shrinkage of input
Bloch vectors, rather than from learning the metric geometry? Requires
new design; not a continuation of H1.

## Artifacts archived

- results/analysis.json
- results/summary.csv
- src/data.py, src/model.py, src/train.py (v2), src/analysis.py
- records/seed_log.csv
- Drive: MyDrive/ogp-v1.3-minimal-results/
