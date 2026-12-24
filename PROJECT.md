# Operational Geometry Preservation — Project Charter (Pilot)

**Project:** Operational Geometry Preservation — Pilot
**Version:** v1.3-minimal
**Status:** CLOSED — negative result (2026-12-23)
**Date started:** 2026-12-23
**Protocol:** records/preregistration.md (frozen)
**Decision:** records/decision_v1.3-minimal-closed.md

---

## 1. Purpose

Evaluate whether a learned representation of the Bures metric on
single-qubit states preserves the CPTP contraction property when applied
to post-channel states outside the training distribution.

This is a Level-1 Pilot (exploratory). It is NOT a research programme
by itself.

---

## 2. Central question

> Does a learned representation of the Bures metric on single-qubit states
> preserve the CPTP contraction property when applied to states whose
> posterior purity lies outside the training distribution?

---

## 3. Scope

### 3.1 Systems

- Quantum: single-qubit Bloch vector r in R^3.
- Classical control: arc embedding u(p) = (sqrt(p), sqrt(1-p)) in R^2.
- Channels: depolarizing (quantum); bit-flip q = lambda/2 (classical).

### 3.2 Frozen ranges

- Pre-channel: r, |s| in [0.90, 1.00].
- B1 (weak, lambda=0.05 / q=0.025): post in [0.855, 0.95].
- B2 (strong, lambda=0.40 / q=0.20): post in [0.54, 0.60].

### 3.3 Metrics

- Primary: P_viol_env = Pr(s_f > 0 | m >= tau_m, |e_pre| <= eps, |e_post| <= eps).
- Secondary (descriptive): V_mean = E[max(0, s_f)].
- Thresholds: tau_m=0.02, eps=0.02, delta=0.02.

### 3.4 Statistical plan

- Primary: Wilcoxon signed-rank, one-sided, on Delta_Q^(P) across 15 seeds.
  alpha=0.05.
- Classical control: TOST on Theta^(P) = Delta_Q^(P) - Delta_C^(P),
  delta=0.02, bootstrap 10,000, CI 90%.
- No R_excess. No factor on D_H.

---

## 4. Non-goals

The Pilot does NOT:
- Claim universal preservation of CPTP contraction.
- Claim absence of any failure outside the conditioning envelope.
- Claim a quantum-specific mechanism.
- Claim a new quantum principle.
- Extend to dephasing/amplitude-damping channels under the same H1.
- Use out-of-envelope violations as evidence.

---

## 5. Phase structure

| Phase | Scope | Status |
|---|---|---|
| Protocol | Preregistration frozen | ✅ Complete |
| Implementation | data/model/train/analysis | ✅ Complete |
| Execution | 15 seeds × 2 systems × 2 channels | ✅ Complete (Colab GPU) |
| Analysis | Wilcoxon + TOST | ✅ Complete |
| Decision | Closure record | ✅ Complete (closed, negative) |
| Archival | Git tags + Drive | ✅ Complete |

---

## 6. Outcome

Per preregistration §8:
- H1 not supported.
- Delta_Q^(P) = 0 for all 15 seeds.
- No violations inside the conditioning envelope in any cell.
- Candidate closed at Level 1; does NOT advance to Level 2 or 3.

Formal record: `records/decision_v1.3-minimal-closed.md`.

---

## 7. Governance

- No post-hoc change of tau_m or epsilon.
- No use of out-of-envelope violations as evidence.
- No generalization to a "quantum principle".
- No expansion to dephasing/AD without a fresh preregistration.
- Full reporting: null result documented with all numbers.

---

## 8. Future question (not opened)

`records/future_question_inherited_contraction.md`
Does the MLP preserve contraction because contraction is inherited
from input shrinkage, or because it learned the metric geometry?
Not a continuation of H1. Requires new preregistration if ever pursued.

---

## 9. Relationship to Q-EPISTEMIC and Q-CAUSE

Operational Geometry Preservation is scientifically independent from
Q-EPISTEMIC and Q-CAUSE. Projects share organizational structure only.

---

## 10. Key documents

| Document | Phase |
|---|---|
| `configs/v1.3-minimal.yaml` | Protocol |
| `records/preregistration.md` | Protocol |
| `records/decision_v1.3-minimal-closed.md` | Decision |
| `records/future_question_inherited_contraction.md` | Note |
| `src/data.py` | Implementation |
| `src/model.py` | Implementation |
| `src/train.py` | Implementation |
| `src/analysis.py` | Implementation |
| `tests/test_data.py` | Implementation |

---

## 11. Author

**Samir Baladi** — Ronin Institute / Rite of Renaissance
- Email: gitdeeper@gmail.com
- ORCID: 0009-0003-8903-0029
- GitHub: gitdeeper17
