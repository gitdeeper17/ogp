\newpage

# Appendix A: Notation {-}

**Table S1.** Symbols used in the paper.

| Symbol | Meaning |
|---|---|
| $\vec r,\ r$ | Bloch vector and its norm |
| $D_B,\ D_H$ | Bures distance; Hellinger distance (classical control) |
| $F_{\mathrm{sq}}$ | Squared Uhlmann fidelity |
| $\Phi_\lambda$ | Depolarizing channel with parameter $\lambda$ |
| $q_{\mathrm{flip}}$ | Bit-flip probability, $\lambda/2$ |
| $f_\theta,\ D_f$ | Encoder and learned distance |
| $m$ | True contraction margin $D_B^{\mathrm{pre}}-D_B^{\mathrm{post}}$ |
| $e_{\mathrm{pre}},\ e_{\mathrm{post}}$ | Representation errors before and after the channel |
| $s_f$ | Learned shift $D_f^{\mathrm{post}}-D_f^{\mathrm{pre}}$ |
| $\tau_m,\ \varepsilon,\ \delta$ | Margin threshold, error threshold, TOST margin (all 0.02) |
| $\mathcal E$ | Conditioning envelope |
| $P^{\mathrm{env}}_{\mathrm{viol}}$ | Primary metric $\Pr(s_f>0\mid\mathcal E)$ |
| $\Delta_Q,\ \Delta_C,\ \Theta$ | Paired B2 minus B1 differences (quantum, classical) and their difference |
| B1, B2 | Weak and strong channel strengths |
```{=latex}
\addtocounter{table}{-1}
```

# Appendix B: Register of Derived Quantities {-}

Every quantity below is computed from numbers stated in the paper or in the archive. None is an additional measurement, except the Monte Carlo fractions in the last rows, which use no trained model.

**Table S2.** Derived quantities and their derivations.

| Quantity | Value | Derivation |
|---|---|---|
| B1 post-channel radius | 0.855 to 0.95 | $0.95\times(0.90,\,1.00)$ |
| B2 post-channel radius | 0.54 to 0.60 | $0.60\times(0.90,\,1.00)$ |
| Classical flip probabilities | 0.025, 0.20 | $\lambda/2$ for $\lambda=0.05,\,0.40$ |
| Occupancy fractions | 34.9% to 38.6%; 26.1% to 47.3%; 0.1% to 0.4%; 13.7% to 14.4% | $n_{\mathrm{env}}/50{,}000$ |
| Training time check | 54.7 s | $76\times0.72$ |
| Scale ratio | 13.5 | $0.02/1.48\times10^{-3}$ |
| Worst-case in-envelope $s_f$ | $+0.02$ | $-0.02+0.04$ at $m=0.02$ |
| Margin level that guarantees $s_f\le0$ | 0.04 | $2\varepsilon$ |
| Cells in the design | 60 | $15\times2\times2$ |
| Fraction $m\ge0.02$ (Monte Carlo) | 0.90; 0.999; 0.72; 0.86 | quantum B1, quantum B2, classical B1, classical B2; $2\times10^6$ pairs |
```{=latex}
\addtocounter{table}{-1}
```

# Appendix C: Seeds and Configuration {-}

For each $b\in\{0,\dots,14\}$ the seed log records the base seed $1{,}300{,}000+b$ and four child seeds derived by `numpy.random.SeedSequence.spawn(4)`: `q_data_seed` (data generation, quantum branch), `c_data_seed` (data generation, classical branch), `q_model_seed` (initialization, quantum branch) and `c_model_seed` (initialization, classical branch). The four child seeds are distinct, and the base seed is shared by the two branches of the same $b$. The derivation is deterministic.

The configuration file `configs/v1.3-minimal.yaml` holds the channel parameters ($\lambda$ and $q$), the data parameters (pair counts and pre-channel radius), the model parameters (hidden width, latent dimension, activation and LayerNorm), the training parameters (optimizer, learning rate, batch size, maximum epochs and patience), the thresholds ($\tau_m$, $\varepsilon$, $\delta$) and the statistics settings (one-sided Wilcoxon with $\alpha=0.05$; TOST bootstrap 10,000 with a 90% interval). The configuration is frozen and no change is allowed after execution.

# Appendix D: Commands and Repository Tags {-}

```bash
# local data tests (expected: 16 passed)
pip install "numpy>=1.26" "pyyaml>=6.0.1" "pytest>=8.2.2"
pytest -v tests/test_data.py

# analysis without API keys
cd src
python analysis.py --latent-dim 8
```

Tags at closure (16 in total), together with earlier tags listed in the archive inventory:

```text
v1.3-minimal-data-frozen
v1.3-minimal-preregistered
v1.3-minimal-seedlog-frozen
v1.3-minimal-seedlog-frozen-2
v1.3-minimal-train-written
v1.3-minimal-train-v2
v1.3-minimal-analysis-written
v1.3-minimal-closed
v1.3-minimal-docs
v1.3-minimal-citation
v1.3-minimal-root-docs
v1.3-minimal-figures
v1.3-minimal-readme-figures
```

# Appendix E: Glossary {-}

**Conditioning envelope.** The set of triples with true margin at least $\tau_m$ and both representation errors at most $\varepsilon$ in magnitude.

**Contraction.** The property that a distance does not increase under a channel.

**Degenerate test.** A test whose input is constant so that its statistic is undefined or trivial. Here all paired differences are zero.

**Level 1.** An exploratory test in the preregistration's scheme, as opposed to an independent study (Level 2) or a research programme (Level 3).

**Out-of-envelope violation.** A pair with $s_f>0$ that is outside the envelope. It is diagnostic only.

**Paired seeds.** Seeds shared between the quantum and classical branches through a common base seed.

**TOST.** Two one-sided tests, used to declare equivalence when a confidence interval lies inside a pre-specified margin.

# Appendix F: Figure Index {-}

**Table S3.** Figures and their sources.

| Figure | Content | Source |
|---|---|---|
| 1 | Radial geometry of shell and channel images | stated radii |
| 2 | Radial map under B1 and B2 | Equation (9) |
| 3 | Frozen pipeline | protocol |
| 4 | Paired seed structure | protocol |
| 5 | Envelope geometry in $(m,s_f)$ | derived from thresholds |
| 6 | Frozen decision table | protocol |
| 7 | Envelope occupancy | Table 4 |
| 8 | Primary metric per cell | Equation (29) |
| 9 | Out-of-envelope counts and largest shifts | Table 5 |
| 10 | Degenerate paired differences | Section 6.4 |
| 11 | Noise scale against threshold | Table 5 and $\tau_m$ |
| 12 | Three readings | Section 8.1 |
```{=latex}
\addtocounter{table}{-1}
```

All figures of this paper were redrawn from the reported numbers. No figure contains per-pair data, because the archive's per-pair arrays are not part of this report.

# Appendix G: Reporting Checklist {-}

**Table S4.** What the paper reports and what it does not.

| Item | Status |
|---|---|
| Protocol frozen before execution | reported, with tag ordering |
| All seeds executed once, no retry | reported |
| Primary metric for every cell | reported (zero) |
| Per-cell envelope occupancy | reported (ranges over seeds) |
| Out-of-envelope counts and extremes | reported |
| Per-condition breakdown of envelope failures | not reported by the archive |
| Distribution of $m$ and of $e_{\mathrm{post}}-e_{\mathrm{pre}}$ in the envelope | not reported by the archive |
| Number of pairs outside the envelope per cell | not reported by the archive |
| Training error of each model | not reported by the archive |
| Test statistics | reported (degenerate) |
```{=latex}
\addtocounter{table}{-1}
```
