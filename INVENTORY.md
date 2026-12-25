# Operational Geometry Preservation — Pilot Repository Inventory

**Project:** Operational Geometry Preservation — Pilot
**Version:** v1.3-minimal
**Status:** CLOSED — negative result (2026-12-23)
**Date:** 2026-12-23
**DOI:** [10.5281/zenodo.25594479](https://doi.org/10.5281/zenodo.25594479)

---

## Version history

| Version | Date | Status | DOI |
|---|---|---|---|
| v2.0.0 (Part 2) | 2026-12-25 | Active scans / narrowed notes | [10.5281/zenodo.25605167](https://doi.org/10.5281/zenodo.25605167) |
| v1.3-minimal | 2026-12-23 | CLOSED — negative result | [10.5281/zenodo.25594479](https://doi.org/10.5281/zenodo.25594479) |
| v1.3.0-minimal (PyPI) | 2026-12-24 | Published | [10.5281/zenodo.25594479](https://doi.org/10.5281/zenodo.25594479) · [PyPI](https://pypi.org/project/ogp-pilot/) |

---

## Root documentation

| File | Purpose |
|---|---|
| `README.md` | Overview, layout, reproducibility, result summary |
| `CHANGELOG.md` | Version history (v1.3-minimal, closed) |
| `PROJECT.md` | Project charter (closed, negative result) |
| `INVENTORY.md` | This file |
| `CITATION.cff` | Citation metadata (v1.3.0-minimal, DOI 10.5281/zenodo.25594479) |
| `LICENSE` | MIT License (code) + CC BY 4.0 (documentation) |
| `requirements.txt` | Termux deps (NumPy, PyYAML, pytest); SciPy + PyTorch Colab-only |
| `pyproject.toml` | Package metadata (PEP 440, `ogp-pilot` 1.3.0) |
| `OSF_REGISTRATION.md` | OSF Pre-registration (DOI 10.17605/OSF.IO/C36PU) |
| `docs/` | Website (index, dashboard, documentation, reports), figures, metadata |
| `docs/figures/author.png` | Author image (README `## Author`) |
| `upload_ogp_pilot.py` | PyPI uploader (v1.3.0) |
| `configs/v1.3-minimal.yaml` | Frozen configuration |
| `records/` | Preregistration, seed log, decision, notes, scans |
| `src/` | data.py, model.py, train.py, analysis.py |
| `tests/` | test_data.py (16/16 local), test_model.py (Colab) |

---

## Records (frozen / notes)

| File | Status | Purpose |
|---|---|---|
| `records/preregistration.md` | FROZEN | Protocol v1.3-minimal |
| `records/seed_log.csv` | FROZEN | 15 paired seeds, base 1,300,000 |
| `records/decision_v1.3-minimal-closed.md` | FROZEN | Closure decision (negative result) |
| `records/future_question_inherited_contraction.md` | NOTE — not opened | Inherited vs learned contraction |
| `records/B-v2_active_scan.md` | ACTIVE SCAN | Q bio info — active |
| `records/B-v2_radical_pair_conditional_closure.md` | CONDITIONALLY CLOSED | Radical-pair angular branch |
| `records/D_narrowed_note_TEN_Ic.md` | NARROWED NOTE | Mixed-state TEN–I_c |
| `records/C_active_scan.md` | ACTIVE SCAN | Q thermo + info (starts next) |
| `records/PART1_vs_PART2.md` | INDEX | Part 1 vs Part 2 |
| `records/A_narrowed_note_phase_loss.md` | NARROWED, CLOSED | A (QFI vs CFI) |
| `records/A_tests_documentation.md` | DOCS | A numerical tests (18 scripts) |
| `records/A_scripts/` | SCRIPTS | 13 A numerical test scripts |
| `records/B_narrowed_note_ciss_spinterface.md` | NARROWED, BLOCKED | B (CISS) |
| `records/C_narrowed_note_CMI_ergotropy.md` | NARROWED | C (Q thermo + info) |

---

## Git tags

Pilot (frozen):
- `v1.3-minimal-data-frozen`
- `v1.3-minimal-preregistered`
- `v1.3-minimal-seedlog-frozen`
- `v1.3-minimal-seedlog-frozen-2`
- `v1.3-minimal-train-written`
- `v1.3-minimal-train-v2`
- `v1.3-minimal-analysis-written`
- `v1.3-minimal-closed`
- `v1.3-minimal-docs`
- `v1.3-minimal-citation`

Notes (research scan):
- `note-future-question-inherited-contraction`
- `note-B-v2-active-scan`
- `note-B-v2-radical-pair-conditional-closure`
- `note-D-narrowed-TEN-Ic`
- `note-C-active-scan`

---

## Result summary (frozen)

- H1 not supported: P_viol_env = 0 in all cells
  (15 seeds × 2 systems × 2 channel strengths).
- Wilcoxon p = NaN (degenerate zero-difference input);
  H0 not rejected.
- TOST CI90 = [0,0], passes = true, NOT interpretable as equivalence.
- Out-of-envelope violations (order 10^-3) are noise-scale.

---

## What this does NOT claim

- Universal preservation of CPTP contraction.
- Absence of failure outside the conditioning envelope.
- Quantum-specific mechanism.
- A new quantum principle.

---

## Archive

- Git: 14 commits, 15 tags.
- Zenodo DOI: [10.5281/zenodo.25594479](https://doi.org/10.5281/zenodo.25594479).
- Zenodo (Part 2): [10.5281/zenodo.25605167](https://doi.org/10.5281/zenodo.25605167) (v2.0.0).
- PyPI: [`ogp-pilot` 1.3.0](https://pypi.org/project/ogp-pilot/).
- Figshare: [10.6084/m9.figshare.35488978](https://doi.org/10.6084/m9.figshare.35488978).
- OSF Pre-registration: [10.17605/OSF.IO/C36PU](https://doi.org/10.17605/OSF.IO/C36PU).
- AsPredicted: [333911](https://aspredicted.org/kz2xv2.pdf).
- Website (GitHub Pages): https://gitdeeper17.github.io/ogp/
- Website (Netlify): https://ogp-pilot.netlify.app/
- GitHub: https://github.com/gitdeeper17/ogp
- Drive: `ogp-v1.3-minimal.bundle`, `ogp-v1.3-minimal-closed.bundle`,
  `ogp-v1.3-minimal-results/`.

---

## Part 1 vs Part 2

- **Part 1:** OGP v1.3-minimal — CLOSED (negative result, 2026-12-23).
  DOI: 10.5281/zenodo.25594479
- **Part 2:** OGP — v2.0.0 : Research Scans and Narrowed Notes (B-v2, C, D) — active scans / narrowed notes.
  DOI: 10.5281/zenodo.25605167 · Version: v2.0.0
  - A: CLOSED numerically · C: narrowed · B: narrowed, blocked · D: not opened
  - Round 1 of C → A → B is complete.

See `records/PART1_vs_PART2.md` for the full index.
