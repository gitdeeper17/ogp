# Changelog — Operational Geometry Preservation (Pilot)

All notable changes to the Pilot are documented in this file.
Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning: Semantic Versioning with minimal-pilot suffix.

---

## [v2.0.0] — 2026-12-25 — Part 2: Research Scans and Narrowed Notes

**Status:** Active scans / narrowed notes. Not programmes. Not closed.
**DOI:** [10.5281/zenodo.25605167](https://doi.org/10.5281/zenodo.25605167)
**Version:** v2.0.0

### Added (2026-12-25)

- `records/A_narrowed_note_phase_loss.md` — A (QFI vs CFI) narrowed note.
- `records/A_tests_documentation.md` — all numerical tests (18 scripts, results, rejected hypotheses).
- `records/A_scripts/` — 13 numerical test scripts.
- `records/B_narrowed_note_ciss_spinterface.md` — B (CISS) narrowed note.
- `records/C_narrowed_note_CMI_ergotropy.md` — C (Q thermo + info) narrowed note.
- `records/PART1_vs_PART2.md` — Part 1 / Part 2 index.

### Changed (2026-12-25)

- A: numerically closed (`r* := r_min*`; phi-independent; `K=4` sufficient; rejected hypotheses).
- C: narrowed (CMI + Ergotropy; open).
- B: narrowed (B1 vs Spinterface/B2; blocked by observable mismatch).
- D: narrowed note; not opened.
- OQ-06: closed until fresh protocol.
- Round 1 of C → A → B is complete.
- No programme approved.

### Original v2.0.0 (2026-12-24)

- `records/PART1_vs_PART2.md` — index of Part 1 (OGP v1.3-minimal) vs Part 2 (B-v2, C, D).

### Added

- `records/PART1_vs_PART2.md` — index of Part 1 (OGP v1.3-minimal) vs Part 2 (B-v2, C, D).
- `records/B-v2_active_scan.md` — active research scan (Q bio info).
- `records/B-v2_radical_pair_conditional_closure.md` — conditional closure (radical-pair branch).
- `records/C_active_scan.md` — active research scan (Q thermo + info).
- `records/D_narrowed_note_TEN_Ic.md` — narrowed note (TEN–I_c).
- README: Part 2 block at top (DOI 10.5281/zenodo.25605167, v2.0.0).
- INVENTORY: Part 1 vs Part 2 section.

### Notes

- Part 2 is independent of Part 1 (OGP v1.3-minimal). No result from Part 1 is
  used as evidence in Part 2. No result from Part 2 reopens Part 1.
- `C` in Part 2 is not the `C` (Classical Benchmark) in `B-v2_active_scan.md`.
- `A` in Part 2 is not the `A` (independent programme) in the A–E map.
- `OQ-06` (inherited vs learned contraction) remains a future question from
  Part 1, not opened in Part 2.

### Not claimed

- No programme approved.
- No H1 proved.
- No originality claim.
- No benchmark.

---

## [v1.3.0-minimal-pypi] — 2026-12-24 — PyPI release + OSF + Figshare + AsPredicted

**Status:** Published (PyPI `ogp-pilot` v1.3.0; archive mirrors)

### Added

- PyPI package `ogp-pilot` v1.3.0: https://pypi.org/project/ogp-pilot/
- OSF Pre-registration: https://doi.org/10.17605/OSF.IO/C36PU
- Figshare archive: https://doi.org/10.6084/m9.figshare.35488978
- AsPredicted #333911: https://aspredicted.org/kz2xv2.pdf
- `OSF_REGISTRATION.md` — full OSF record.
- `docs/{index,dashboard,documentation,reports}.html` — OGP website.
- `docs/{project.json,robots.txt,sitemap.xml}` — site metadata.
- `docs/figures/author.png` — author image (480px) in README `## Author`.
- `pyproject.toml` — `ogp-pilot` 1.3.0 (PEP 440), `src/ogp_pilot/` package layout.
- `upload_ogp_pilot.py` — PyPI uploader (TOKEN removed from history).
- README `## Repositories` table: added PyPI, Website (GitHub Pages), Website (Netlify).
- README `## Author` — image only (width=480), License + footer retained.

### Changed

- `src/` reorganized: `src/ogp_pilot/{__init__,analysis,data,model,train}.py`.
- `__version__ = "1.3.0"` in `src/ogp_pilot/__init__.py`.
- `tests/` imports updated to `from ogp_pilot.* import ...`.
- `docs/documentation.html` image paths relative (`figures/...`).
- `docs/reports.html` footer updated to OGP.
- `docs/project.json` rewritten for OGP (IDs, repositories, website).

### Not changed

- `records/preregistration.md` (frozen).
- `records/seed_log.csv` (frozen).
- `records/decision_v1.3-minimal-closed.md` (frozen).
- `configs/v1.3-minimal.yaml` (frozen).
- `src/ogp_pilot/data.py` (16/16 local tests passing).
- `src/ogp_pilot/model.py`.

---

## [v1.3-minimal-closed] — 2026-12-23 — Closed (negative result)

**Status:** CLOSED — negative result
**Protocol:** records/preregistration.md (frozen)
**Decision:** records/decision_v1.3-minimal-closed.md

### Outcome

- H1 not supported: Delta_Q^(P) = 0 for all 15 seeds.
- Wilcoxon statistic=0.0, p=NaN (degenerate zero-difference input);
  H0 not rejected; repetition criterion 11/15 not met.
- No violations (s_f > 0) inside the conditioning envelope
  (tau_m=0.02, |e_pre|<=0.02, |e_post|<=0.02) in any seed, system,
  or channel strength.

### Primary metric (P_viol_env)

| group  | n_env range      | viol in env | viol out env | max s_f     |
|--------|------------------|-------------|--------------|-------------|
| (q,B1) | 17,457 – 19,298  | 0           | 30           | 1.48e-3     |
| (q,B2) | 13,074 – 23,666  | 0           | 0            | -6.66e-4    |
| (c,B1) | 64 – 205         | 0           | 2,452        | 7.14e-4     |
| (c,B2) | 6,874 – 7,196    | 0           | 0            | -5.30e-8    |

### TOST note

TOST on Theta^(P): CI90=[0,0], passes=true, NOT interpretable as
equivalence (Delta_Q = Delta_C = 0 identically in every seed).

### Added

- `records/decision_v1.3-minimal-closed.md` — formal closure record.
- `records/future_question_inherited_contraction.md` — future note
  (not opened, not a programme).
- Git tag `v1.3-minimal-closed`.
- Bundle `ogp-v1.3-minimal-closed.bundle` archived to Drive.
- Results archived to Drive: `ogp-v1.3-minimal-results/`
  (analysis.json, summary.csv).

### Not claimed

- Universal preservation of CPTP contraction by learned representations.
- Absence of any failure outside the conditioning envelope.
- Quantum-specific mechanism.
- A new quantum principle.

---

## [v1.3-minimal-analysis-written] — 2026-12-23 — Analysis + train v2

**Git:** e08e181

### Added

- `src/train.py` v2: post-channel latents (Z_test_B1, Z_test_B2)
  added to `latents.npz`.
- `src/analysis.py`: reads Z_test, Z_test_B1, Z_test_B2 and computes
  P_viol_env, V_mean, Wilcoxon, TOST (bootstrap 10,000, CI 90%).

### Changed

- `src/train.py` now imports `depolarize`, `bitflip_arc`,
  `LAMBDA_WEAK`, `LAMBDA_STRONG` from `data.py`.

### Frozen values preserved

- tau_m=0.02, epsilon=0.02, delta=0.02.
- 15 seeds, base_seed=1,300,000 + b (b=0..14).
- Wilcoxon one-sided, alpha=0.05.
- No R_excess. No factor on D_H.

### Not changed

- `src/data.py` (16/16 local tests passing).
- `src/model.py`.
- `records/preregistration.md`.

---

## [v1.3-minimal-train-written] — 2026-12-23 — train.py (Colab)

**Git:** 0561a28

### Added

- `src/train.py`: PyTorch training loop for Colab.
  - MLP 128-128 (ReLU + LayerNorm), latent dim 8.
  - Adam lr=1e-3, batch 1024, max epochs 300, patience 20.
  - Target D_post(B1) on training pairs.
  - Per-seed model seed from SeedBundle.

### Not yet

- Z_test_B1/B2 output (added in v1.3-minimal-analysis-written).

---

## [v1.3-minimal-seedlog-frozen] — 2026-12-23 — Seed log

**Git:** 5bec480 (with preregistration), 569bfcc (seed log slim)
**Tags:** v1.3-minimal-seedlog-frozen (5bec480),
         v1.3-minimal-seedlog-frozen-2 (569bfcc)

### Added

- `records/seed_log.csv` — frozen seed values.
- `requirements.txt` slimmed for Termux (NumPy, PyYAML, pytest only;
  SciPy and PyTorch are Colab-only).

### Note

- Tag `v1.3-minimal-seedlog-frozen-2` added to commit 569bfcc after
  collision with existing tag on 5bec480; old tag preserved.

---

## [v1.3-minimal-preregistered] — 2026-12-23 — Preregistration

**Git:** 5bec480

### Added

- `records/preregistration.md` — frozen protocol:
  - Research question.
  - H1 (one-sided): P_viol_env(B2) > P_viol_env(B1) on quantum branch.
  - Metrics (P_viol_env primary; V_mean secondary, no test).
  - Thresholds (tau_m=0.02, eps=0.02, delta=0.02).
  - Statistical plan (Wilcoxon one-sided alpha=0.05; TOST bootstrap
    10,000 CI 90%).
  - Data generation (r in [0.90, 1.00], depolarizing lambda 0.05/0.40,
    bit-flip q=0.025/0.20).
  - Model (MLP 128-128, latent 8).
  - Decision table.
  - Scope exclusions.

---

## [v1.3-minimal-data-frozen] — 2026-12-23 — data + model skeleton

**Git:** 57baba6

### Added

- `configs/v1.3-minimal.yaml` — frozen configuration.
- `src/data.py` — NumPy; 16/16 local tests passing.
- `src/model.py` — PyTorch MLP (for Colab).
- `tests/test_data.py` — 16 tests.
- `tests/test_model.py` — 12 tests (Colab only; torch not installed on Termux).
- `requirements.txt` — initially included SciPy; later slimmed.

### Fixed (before freezing)

- `sample_classical` range check (per-branch logic, not `or`).
- `bitflip_arc` test compared arc norm instead of extracted s.
- `build_pairs` test passed wrong keyword (`seed` → `pair_seed`).
- `Hellinger` vs `Bures`: no factor; `D_B = D_H` on the diagonal.

### Not changed

- Range pre-channel: r in [0.90, 1.00] (corrected from [0.85, 1.00]).
- tau_m=0.02, epsilon=0.02, delta=0.02.
