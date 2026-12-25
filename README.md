<div align="center">

# Operational Geometry Preservation (OGP)

### Part 1: Pilot v1.3-minimal (closed, negative result) · Part 2: v2.0.0 research scans and narrowed notes

*Does a learned representation of the Bures metric preserve the CPTP contraction property outside the training distribution? A closed Level-1 exploratory pilot with a frozen protocol and paired seeds, followed by bounded scans and narrowed notes.*

[![Version](https://img.shields.io/badge/Pilot-1.3.0--minimal-blue)](CHANGELOG.md)
[![Part 2](https://img.shields.io/badge/Part%202-v2.0.0-informational)](#part-2-research-scans-and-narrowed-notes-v200)
[![Status](https://img.shields.io/badge/Pilot%20status-Closed%3A%20negative%20result-lightgrey)](#decision-and-closure)
[![PyPI](https://img.shields.io/pypi/v/ogp-pilot?label=PyPI)](https://pypi.org/project/ogp-pilot/)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/Code-MIT-green)](LICENSE)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![Zenodo (pilot)](https://img.shields.io/badge/Zenodo%20pilot-10.5281%2Fzenodo.25594479-brightgreen)](https://doi.org/10.5281/zenodo.25594479)
[![Zenodo (Part 2)](https://img.shields.io/badge/Zenodo%20Part%202-10.5281%2Fzenodo.25605167-brightgreen)](https://doi.org/10.5281/zenodo.25605167)
[![Figshare](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35488978-blue)](https://doi.org/10.6084/m9.figshare.35488978)
[![OSF](https://img.shields.io/badge/OSF-10.17605%2FOSF.IO%2FC36PU-orange)](https://doi.org/10.17605/OSF.IO/C36PU)
[![AsPredicted](https://img.shields.io/badge/AsPredicted-333911-red)](https://aspredicted.org/kz2xv2.pdf)
[![Paper](https://img.shields.io/badge/paper-PDF-blue)](paper/v1.3-minimal/PAPER_v1.3-minimal.pdf)

</div>

---

## Part 2: Research scans and narrowed notes (v2.0.0)

**Status:** active scans and narrowed notes. **Not programmes. Not a continuation of v1.3-minimal.**
**DOI:** [10.5281/zenodo.25605167](https://doi.org/10.5281/zenodo.25605167) · **Version:** v2.0.0
**Scope:** independent research directions (branches A, B, C and D). Each branch is bounded and none reopens the closed pilot.

### Status (2026-12-25)

| Branch | Topic | Status | Record |
|---|---|---|---|
| **A** | QFI vs CFI | **CLOSED numerically** | `records/A_narrowed_note_phase_loss.md` |
| **C** | Quantum thermodynamics and information | **NARROWED NOTE** | `records/C_narrowed_note_CMI_ergotropy.md` |
| **B** | CISS (Level 2) | **NARROWED NOTE, blocked** | `records/B_narrowed_note_ciss_spinterface.md` |
| **D** | TEN–I_c | **NARROWED NOTE, not opened** | `records/D_narrowed_note_TEN_Ic.md` |

**Round 1 of C → A → B is complete.**

- **A:** numerically closed (`r* := r_min*`; φ-independent; `K = 4` sufficient; rejected hypotheses are recorded).
- **C:** narrowed (conditional mutual information and ergotropy); open.
- **B:** narrowed (B1 vs. Spinterface/B2); blocked by an observable mismatch.
- **D:** narrowed note; not opened.
- **OQ-06:** closed until a fresh protocol is written.

> **No programme. No analytic proof. No claim beyond the tested settings.**

See `records/PART1_vs_PART2.md` for the full Part 1 / Part 2 index.

---

## Part 1: Pilot v1.3-minimal (closed)

> [!IMPORTANT]
> **Latest pilot release: v1.3.0-minimal (2026-12-23)**, [DOI 10.5281/zenodo.25594479](https://doi.org/10.5281/zenodo.25594479)
>
> **PyPI:** [`ogp-pilot`](https://pypi.org/project/ogp-pilot/) (v1.3.0): `pip install ogp-pilot`
>
> **Paper:** *Operational Geometry Preservation: Pilot (v1.3-minimal): Protocol, Execution, and Negative Result* (25 references, A4). [PDF](paper/v1.3-minimal/PAPER_v1.3-minimal.pdf)
>
> **Status (v1.3-minimal): CLOSED, negative result (2026-12-23).**
>
> - **Protocol:** frozen (`records/preregistration.md`, `configs/v1.3-minimal.yaml`).
> - **Seeds:** 15 paired seeds, `base_seed = 1,300,000 + b`, `b = 0…14`.
> - **Result:** `P_viol_env = 0` in all cells. H1 is not supported. The pilot is closed.
> - **Not authorized:** reopening Pilot v1.3-minimal, and post-hoc threshold changes.

## Contents

- [Part 2: Research scans and narrowed notes (v2.0.0)](#part-2-research-scans-and-narrowed-notes-v200)
- [Overview](#overview)
- [Central question](#central-question)
- [Version history](#version-history)
- [Frozen protocol](#frozen-protocol)
- [Execution](#execution)
- [Decision and closure](#decision-and-closure)
- [Evidentiary discipline](#evidentiary-discipline)
- [Scope](#scope)
- [What is measured vs. what is claimed](#what-is-measured-vs-what-is-claimed)
- [Key observations (frozen)](#key-observations-frozen)
- [Diagnostics (out-of-envelope)](#diagnostics-out-of-envelope)
- [Empirical gap](#empirical-gap)
- [Figures](#figures)
- [Artifacts](#artifacts)
- [Methodological choices](#methodological-choices)
- [Open questions](#open-questions)
- [Installation and reproduction](#installation-and-reproduction)
- [Repository structure](#repository-structure)
- [Repositories](#repositories)
- [What this project does not claim](#what-this-project-does-not-claim)
- [Limitations](#limitations)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

**Operational Geometry Preservation: Pilot (v1.3-minimal)** tests whether a learned representation `f: S² → R⁸`, trained to match Bures distances on single-qubit states with `r ∈ [0.90, 1.00]`, preserves the CPTP contraction property when applied to post-channel states outside the training distribution.

This is a Level-1 exploratory pilot, not a research programme by itself. The result is formally negative for the preregistered hypothesis: **H1 is not supported**. The scope is deliberately bounded to the tested setting.

> **Central distinction.** A model can approximate Bures distances within its training distribution without necessarily generalizing contraction beyond that distribution.

## Central question

> Does a learned representation of the Bures metric on single-qubit states preserve CPTP contraction when applied to states whose posterior purity lies outside the training distribution?

The Bures distance is monotone under CPTP channels:

```text
D_B(Φ(ρ), Φ(σ)) ≤ D_B(ρ, σ)
```

The pilot tested this question with paired quantum and classical seeds, two channel strengths and a fixed conditioning envelope. It does not claim to validate the protocol or a general preservation result.

## Version history

| Version | Date | Status | DOI |
|---|---|---|---|
| **v2.0.0** (Part 2) | status as of 2026-12-25 | Active scans and narrowed notes | [Zenodo 10.5281/zenodo.25605167](https://doi.org/10.5281/zenodo.25605167) |
| **v1.3-minimal** (Part 1) | 2026-12-23 | **CLOSED: negative result** | [Zenodo 10.5281/zenodo.25594479](https://doi.org/10.5281/zenodo.25594479) |

**Pilot configuration:** `configs/v1.3-minimal.yaml`

---

## Frozen protocol

**Status: FROZEN. No amendment.** The preregistration is at `records/preregistration.md`, the configuration is `configs/v1.3-minimal.yaml`, and the seed log (`records/seed_log.csv`) records 15 paired seeds.

| Parameter | Value |
|---|---|
| Pre-channel radius | `r, \|s\| ∈ [0.90, 1.00]` |
| Quantum channel | Depolarizing; λ_weak = 0.05, λ_strong = 0.40 |
| Classical control | Bit-flip; q_weak = 0.025, q_strong = 0.20 |
| Posterior radius | B1: [0.855, 0.95]; B2: [0.54, 0.60] |
| Conditioning | τ_m = 0.02, ε = 0.02, δ = 0.02 |
| Model | MLP 128–128; ReLU + LayerNorm; latent dimension 8 |
| Training | Adam, learning rate 1e−3, batch 1,024, up to 300 epochs; early stopping patience 20 |
| Pairs | Train 200,000 / validation 20,000 / test 50,000 |
| Primary test | One-sided Wilcoxon signed-rank, α = 0.05 |
| Classical control | TOST on Θ = ΔQ − ΔC; 10,000 bootstrap samples; 90% CI |
| Seeds | 15 paired; `base_seed = 1,300,000 + b`, `b = 0…14` |

**No post-hoc threshold changes.** The conditioning envelope was frozen before analysis.

---

## Execution

**Status: COMPLETE.** The execution covered 15 paired seeds × 2 systems × 2 channel strengths. Data preparation ran locally (Termux, aarch64, Python 3.13, NumPy), training ran in Google Colab (PyTorch), and analysis used NumPy and SciPy.

| Metric | Frozen value |
|---|---|
| Seeds / systems / strengths | 15 / quantum (q) + classical (c) / B1 + B2 |
| Primary metric | `P_viol_env = 0` in all cells |
| Out-of-envelope observations | q B1: 30; c B1: 2,452; q B2: 0; c B2: 0 |
| Max `s_f` outside envelope | q B1: 1.48e−3; c B1: 7.14e−4 |
| Wilcoxon | Statistic 0.0; p = NaN (degenerate zero-difference input) |
| TOST CI90 | [0, 0]: degenerate, not interpretable as equivalence |

No retry, no resume and no threshold adjustment; all 15 seeds were run once.

---

## Decision and closure

**Decision dated 2026-12-23: H1 is not supported.**

- ΔQ(P) = 0 for all 15 seeds.
- The Wilcoxon null was not rejected.
- The preregistered 11/15 repetition criterion was not met.
- No in-envelope violations were observed in any seed, system or channel strength.

> **Project status: CLOSED, negative result.** The pilot does not advance to Level 2 (independent study) or Level 3 (research programme) in this form. Reopening this pilot and post-hoc threshold changes are not authorized.

**Record:** `records/decision_v1.3-minimal-closed.md`

---

## Evidentiary discipline

| Verdict class | Meaning |
|---|---|
| `SUPPORTED` | Directly observed in the frozen data |
| `PRELIMINARY` | Single-comparison observation; needs a larger sample |
| `NOT_INFERABLE` | Insufficient data for statistical inference |
| `FUTURE_DATA_NEEDED` | Requires a new protocol or data; not authorized within this closed pilot |

- Descriptive observations are not universal-preservation claims.
- Out-of-envelope observations of order 10⁻³ are described as noise-scale diagnostics, not a failure pattern.
- The degenerate TOST output is not interpretable as equivalence.
- The protocol remained frozen; no amendment was made.

---

## Scope

**In scope**

- Single-qubit states; Bures metric on the Bloch sphere.
- Depolarizing channel: B1 weak (λ = 0.05), B2 strong (λ = 0.40).
- Classical bit-flip control (q = λ/2); Hellinger distance on the arc.
- MLP 128–128, ReLU + LayerNorm, latent dimension 8; 15 paired seeds.

**Out of scope**

- Universal preservation, multi-qubit systems, dephasing or amplitude damping under the same H1, and additional monotone metrics.
- Any quantum-specific mechanism or new quantum principle.
- Reopening v1.3-minimal, post-hoc threshold changes, or a new protocol without fresh preregistration.

## What is measured vs. what is claimed

**Measured:** `P_viol_env` inside the fixed envelope (τ_m = 0.02, ε = 0.02), descriptive `V_mean`, out-of-envelope diagnostics, and the 15 × 2 × 2 execution cells.

**Analytically computed:** ΔQ, ΔC and Θ; the one-sided Wilcoxon test; and TOST with a 10,000-sample bootstrap and 90% CI.

**Not claimed:** a statistically powered sample, universal preservation, validation of C-1/C-2 or of the protocol itself, a failure pattern outside the envelope, or equivalence from a degenerate TOST output.

## Key observations (frozen)

| ID | Observation | Evidence / context |
|---|---|---|
| O1 | `P_viol_env = 0` in all cells | 15 seeds × 2 systems × 2 strengths |
| O2 | Quantum `n_env`: 17,457–23,666 | Frozen diagnostics |
| O3 | Classical B1 `n_env`: 64–205 | Frozen diagnostics |
| O4 | Classical B2 `n_env`: 6,874–7,196 | Frozen diagnostics |
| O5 | Out-of-envelope q B1: 30; c B1: 2,452 | Diagnostic only |
| O6 | Out-of-envelope q B2: 0; c B2: 0 | Diagnostic only |
| O7 | Max `s_f` outside envelope is of order 10⁻³ | Diagnostic only |
| O8 | p99(`s_f`) < 0 in nearly all groups | Descriptive |
| O9 | Wilcoxon p = NaN; TOST CI90 = [0, 0] | Degenerate zero-difference input |

## Diagnostics (out-of-envelope)

These observations are excluded from the primary metric and do not constitute a failure pattern.

| Group | `n_env` | In-envelope violations | Out-of-envelope observations | Max `s_f` |
|---|---|---|---|---|
| (q, B1) | 17,457–19,298 | 0 | 30 | 1.48e−3 |
| (q, B2) | 13,074–23,666 | 0 | 0 | −6.66e−4 |
| (c, B1) | 64–205 | 0 | 2,452 | 7.14e−4 |
| (c, B2) | 6,874–7,196 | 0 | 0 | −5.30e−8 |

The nonzero magnitudes (order 10⁻³) are characterized as training and prediction noise scale.

## Empirical gap

1. **Envelope gap:** classical B1 retains `n_env` = 64–205, roughly 0.1%–0.4% of 50,000 pairs. τ_m = 0.02 removes almost all pairs for this weak channel.
2. **Statistical gap:** ΔQ = 0 in every seed, leaving a degenerate Wilcoxon input and a TOST CI90 of [0, 0], which is not interpretable as equivalence.
3. **Scope gap:** the result applies only to the tested radii, channel, architecture and latent dimension.

**Each gap alone is sufficient to prevent a stronger conclusion.**

---

## Figures

Eight figures from the project record (`docs/figures/`).

### Figure 01: Bloch geometry

<p align="center">
  <img src="docs/figures/Figure_01_BlochGeometry.png" alt="Figure 01: Bloch geometry" width="900">
</p>

> **Figure 01.** Bloch geometry: pre-channel shell and B1/B2 regions.

### Figure 02: Channel contraction

<p align="center">
  <img src="docs/figures/Figure_02_ChannelContraction.png" alt="Figure 02: Channel contraction" width="900">
</p>

> **Figure 02.** Channel contraction: depolarizing map r → (1 − λ)r.

### Figure 03: Seed structure

<p align="center">
  <img src="docs/figures/Figure_03_SeedStructure.png" alt="Figure 03: Seed structure" width="900">
</p>

> **Figure 03.** Seed structure: 15 paired seeds.

### Figure 04: Envelope space

<p align="center">
  <img src="docs/figures/Figure_04_EnvelopeSpace.png" alt="Figure 04: Envelope space" width="900">
</p>

> **Figure 04.** Envelope space: conditioning in (m, s_f).

### Figure 05: Primary metric

<p align="center">
  <img src="docs/figures/Figure_05_PrimaryMetric.png" alt="Figure 05: Primary metric" width="900">
</p>

> **Figure 05.** Primary metric: `P_viol_env = 0` in all cells.

### Figure 06: Out-of-envelope diagnostic

<p align="center">
  <img src="docs/figures/Figure_06_OutOfEnvelopeDiagnostic.png" alt="Figure 06: Out-of-envelope diagnostic" width="900">
</p>

> **Figure 06.** Out-of-envelope diagnostic: magnitudes of order 10⁻³.

### Figure 07: Degenerate statistics

<p align="center">
  <img src="docs/figures/Figure_07_DegenerateStats.png" alt="Figure 07: Degenerate statistics" width="900">
</p>

> **Figure 07.** Degenerate statistics: ΔQ, ΔC and Θ are all 0.

### Figure 08: Noise scale

<p align="center">
  <img src="docs/figures/Figure_08_NoiseScale.png" alt="Figure 08: Noise scale" width="900">
</p>

> **Figure 08.** Noise scale: τ_m versus the maximum out-of-envelope violation.

---

## Artifacts

- [Zenodo release and paper (pilot)](https://doi.org/10.5281/zenodo.25594479)
- [Zenodo release (Part 2, v2.0.0)](https://doi.org/10.5281/zenodo.25605167)
- [Research records](https://github.com/gitdeeper17/ogp/tree/main/records)
- [Paper source and PDF](https://github.com/gitdeeper17/ogp/tree/main/paper/v1.3-minimal)
- [Figures](https://github.com/gitdeeper17/ogp/tree/main/docs/figures)
- [Frozen configuration](https://github.com/gitdeeper17/ogp/blob/main/configs/v1.3-minimal.yaml)
- [Frozen seed log](https://github.com/gitdeeper17/ogp/blob/main/records/seed_log.csv)

The project record lists 15 commits and 20 tags at pilot closure, plus archived Drive bundles including `ogp-v1.3-minimal.bundle`.

## Methodological choices

| Parameter | Value |
|---|---|
| Unit of analysis | One pair (i, j) on test states; 50,000 active pairs per channel strength |
| Primary endpoint | `P_viol_env` (`V_mean` is descriptive only) |
| Primary test | One-sided Wilcoxon signed-rank, α = 0.05 |
| Classical control | TOST on Θ; 10,000-resample bootstrap; 90% CI |
| Retries / resumes / post-hoc threshold changes | None |

## Open questions

Recorded, not pursued in this pilot.

| ID | Question | Status |
|---|---|---|
| OQ-01 | Reopen Pilot v1.3-minimal | Not authorized |
| OQ-02 | Change τ_m or ε post hoc | Not authorized |
| OQ-03 | Dephasing / amplitude damping | Requires fresh preregistration |
| OQ-04 | Multi-qubit systems | Requires fresh preregistration |
| OQ-05 | Additional monotone metrics | Requires fresh preregistration |
| OQ-06 | Inherited vs. learned contraction | Closed until a fresh protocol (see Part 2) |

---

## Installation and reproduction

**From PyPI**

```bash
pip install ogp-pilot
```

```python
import ogp_pilot
print(ogp_pilot.__version__)  # 1.3.0
```

**From source**

```bash
git clone https://github.com/gitdeeper17/ogp.git
cd ogp
pip install -e '.[test]'
pytest -v tests/test_data.py   # expected: 16/16 pass
cd src
python -m ogp_pilot.analysis --latent-dim 8
```

The analysis uses NumPy and SciPy; training was run in Google Colab. Re-running the pilot itself is **not authorized**: the commands above refer to the released analysis artifacts and do not reopen the closed experiment.

---

## Repository structure

```text
ogp/
├── AUTHORS.md · CHANGELOG.md · CITATION.cff · CONTRIBUTING.md
├── DEPLOY.md · ENVIRONMENT.md · INSTALL.md · INVENTORY.md
├── LICENSE · OSF_REGISTRATION.md · PROJECT.md · README.md · SECURITY.md
├── pyproject.toml · requirements.txt · upload_ogp_pilot.py
├── configs/
│   └── v1.3-minimal.yaml
├── docs/
│   ├── dashboard.html · documentation.html · index.html · reports.html
│   ├── project.json · robots.txt · sitemap.xml
│   └── figures/
│       ├── Figure_01_BlochGeometry.png
│       ├── Figure_02_ChannelContraction.png
│       ├── Figure_03_SeedStructure.png
│       ├── Figure_04_EnvelopeSpace.png
│       ├── Figure_05_PrimaryMetric.png
│       ├── Figure_06_OutOfEnvelopeDiagnostic.png
│       ├── Figure_07_DegenerateStats.png
│       ├── Figure_08_NoiseScale.png
│       └── author.png
├── paper/v1.3-minimal/
│   ├── PAPER_v1.3-minimal.md · .pdf · .html
│   ├── autowidth.py · before.tex · bg.png · bg.py · build.sh
│   ├── build_pdf.py · chk.py · figs.py · header.tex · style.css
│   └── md/
├── records/
│   ├── PART1_vs_PART2.md
│   ├── preregistration.md · seed_log.csv
│   ├── decision_v1.3-minimal-closed.md
│   ├── future_question_inherited_contraction.md
│   ├── A_narrowed_note_phase_loss.md
│   ├── A_tests_documentation.md
│   ├── A_scripts/
│   │   └── A_sld_check.py · A_fc_optimization*.py · A_fc_structure*.py
│   ├── B-v2_active_scan.md · B-v2_radical_pair_conditional_closure.md
│   ├── B_narrowed_note_ciss_spinterface.md
│   ├── C_active_scan.md · C_narrowed_note_CMI_ergotropy.md
│   └── D_narrowed_note_TEN_Ic.md
├── results/ · runs/
├── src/ogp_pilot/
│   ├── __init__.py (v1.3.0)
│   └── analysis.py · data.py · model.py · train.py
└── tests/
    ├── __init__.py
    └── test_data.py · test_model.py
```

This is a compact map of the files most relevant to the project. The repository contains additional project, environment, citation and contribution records.

---

## Repositories

| Platform | URL |
|---|---|
| GitHub | <https://github.com/gitdeeper17/ogp> |
| GitLab | <https://gitlab.com/gitdeeper17/ogp> |
| Gitea | <https://gitea.com/gitdeeper17/ogp> |
| Codeberg | <https://codeberg.org/gitdeeper17/ogp> |
| Bitbucket | <https://bitbucket.org/gitdeeper-17/ogp> |
| PyPI | <https://pypi.org/project/ogp-pilot/> |
| Zenodo (pilot) | <https://doi.org/10.5281/zenodo.25594479> |
| Zenodo (Part 2) | <https://doi.org/10.5281/zenodo.25605167> |
| Figshare | <https://doi.org/10.6084/m9.figshare.35488978> |
| OSF pre-registration | <https://doi.org/10.17605/OSF.IO/C36PU> |
| AsPredicted | <https://aspredicted.org/kz2xv2.pdf> |

---

## What this project does not claim

- ✖ That the 15 seeds form a statistically powered sample.
- ✖ That the model is universally preserving.
- ✖ That the conditioning envelope, C-1/C-2 or the protocol are validated.
- ✖ That out-of-envelope observations are a failure pattern.
- ✖ That "TOST passes = true" implies equivalence.
- ✖ Any quantum-specific mechanism or new quantum principle.
- ✖ That the pilot may be reopened or that thresholds may be changed post hoc.
- ✖ That the Part 2 scans form a research programme, or that they carry any analytic proof.

## Limitations

| ID | Limitation | Description |
|---|---|---|
| L1 | Scope | Single qubit, depolarizing channel, r ∈ [0.90, 1.00], MLP 128–128, latent dimension 8. |
| L2 | Conditioning | τ_m = 0.02, ε = 0.02; frozen and not validated. |
| L3 | Classical B1 envelope | `n_env` = 64–205 (0.1%–0.4% of 50,000). |
| L4 | Degenerate statistics | ΔQ = 0 in all seeds; Wilcoxon p = NaN; TOST CI90 = [0, 0]. |
| L5 | Out-of-envelope values | Order 10⁻³; noise scale, not a failure pattern. |
| L6 | No post-hoc changes | Envelope thresholds are frozen. |
| L7–L9 | Excluded settings | No dephasing or amplitude damping, no multi-qubit systems, no additional metrics. |
| L10 | No universal claim | The result applies only to the tested setting. |

---

## Citation

If you use this project in your research, please cite the archived release that matches the part you use.

### Part 1: Pilot v1.3-minimal

**APA (Zenodo)**

> Baladi, S. (2026). *Operational Geometry Preservation: Pilot (v1.3-minimal)* (Version 1.3.0-minimal) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25594479

<details>
<summary><b>BibTeX (pilot, Zenodo)</b></summary>

```bibtex
@software{baladi2026ogp,
  author    = {Baladi, Samir},
  title     = {Operational Geometry Preservation: Pilot (v1.3-minimal)},
  year      = {2026},
  version   = {1.3.0-minimal},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25594479},
  url       = {https://doi.org/10.5281/zenodo.25594479}
}
```

</details>

### Part 2: v2.0.0 research scans and narrowed notes

**APA (Zenodo)**

> Baladi, S. (2026). *Operational Geometry Preservation: v2.0.0, research scans and narrowed notes* (Version 2.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25605167

<details>
<summary><b>BibTeX (Part 2, Zenodo)</b></summary>

```bibtex
@software{baladi2026ogp_part2,
  author    = {Baladi, Samir},
  title     = {Operational Geometry Preservation: v2.0.0, research scans and narrowed notes},
  year      = {2026},
  version   = {2.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25605167},
  url       = {https://doi.org/10.5281/zenodo.25605167}
}
```

</details>

### Citing the PyPI package

If you use the `ogp-pilot` Python package itself (for example, `ogp_pilot.analysis`), cite the package together with the archived release it corresponds to. The package version is **1.3.0** and corresponds to release **v1.3.0-minimal**.

**APA (package)**

> Baladi, S. (2026). *ogp-pilot: Operational Geometry Preservation pilot (v1.3-minimal)* (Version 1.3.0) [Python package]. PyPI. https://pypi.org/project/ogp-pilot/

<details>
<summary><b>BibTeX (package)</b></summary>

```bibtex
@software{baladi2026ogp_pilot_pypi,
  author    = {Baladi, Samir},
  title     = {ogp-pilot: Operational Geometry Preservation pilot (v1.3-minimal)},
  year      = {2026},
  version   = {1.3.0},
  publisher = {Python Package Index (PyPI)},
  url       = {https://pypi.org/project/ogp-pilot/},
  note      = {Archived release: https://doi.org/10.5281/zenodo.25594479}
}
```

</details>

PyPI does not mint DOIs, so the package entry uses its project URL. When both the method and the code matter, cite the Zenodo record as the primary reference and the PyPI entry for the installable package.

### Pre-registration and alternative archive

- AsPredicted 333911: <https://aspredicted.org/kz2xv2.pdf>
- OSF: <https://doi.org/10.17605/OSF.IO/C36PU>

> Baladi, S. (2026). *Operational Geometry Preservation: Pilot (v1.3-minimal)* (Version 1.3.0-minimal) [Computer software]. Figshare. https://doi.org/10.6084/m9.figshare.35488978

---

## Author

<img src="https://raw.githubusercontent.com/gitdeeper17/ogp/main/docs/figures/author.png" alt="Samir Baladi" width="480" />

**Samir Baladi**, author and coordinating editor

| | |
|---|---|
| Affiliation | Ronin Institute / Rite of Renaissance |
| ORCID | [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029) |
| GitHub | [gitdeeper17](https://github.com/gitdeeper17) |

## License

- **Documentation and manuscript:** CC BY 4.0.
- **Code, analysis modules and tests:** MIT.

See the repository's [LICENSE](LICENSE) file for exact terms.

---

<div align="center">

**Operational Geometry Preservation** · Part 1: pilot v1.3-minimal (closed, negative result) · Part 2: v2.0.0 scans and narrowed notes

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance

DOI (pilot): 10.5281/zenodo.25594479 · DOI (Part 2): 10.5281/zenodo.25605167 · Figshare: 10.6084/m9.figshare.35488978 · OSF: 10.17605/OSF.IO/C36PU · AsPredicted: 333911 · PyPI: ogp-pilot · ORCID: 0009-0003-8903-0029

</div>
