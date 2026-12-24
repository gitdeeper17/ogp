---
title: "Operational Geometry Preservation — Pilot (v1.3-minimal): Protocol, Execution, and Negative Result"
author: "Samir Baladi"
affiliation: "Ronin Institute / Rite of Renaissance"
orcid: "0009-0003-8903-0029"
email: "gitdeeper@gmail.com"
date: "2026-12-23"
version: "v1.3-minimal"
status: "CLOSED — negative result"
doi: "10.5281/zenodo.25594479"
---

# Operational Geometry Preservation — Pilot (v1.3-minimal): Protocol, Execution, and Negative Result

**Samir Baladi**
Ronin Institute / Rite of Renaissance
ORCID: 0009-0003-8903-0029
DOI: [10.5281/zenodo.25594479](https://doi.org/10.5281/zenodo.25594479)

---

## Abstract

We report a preregistered pilot test of whether a learned representation of the Bures metric on single-qubit states preserves the CPTP contraction property outside the training distribution. The protocol (v1.3-minimal) was frozen before execution and specified: single-qubit Bloch vectors with radius $r \in [0.90, 1.00]$; depolarizing channels at $\lambda = 0.05$ (weak, B1) and $\lambda = 0.40$ (strong, B2); a classical control with bit-flip $q = \lambda/2$ and Hellinger distance; a two-hidden-layer MLP (128-128, ReLU + LayerNorm, latent dim 8); 15 paired seeds; and a conditioning envelope $\tau_m = 0.02$, $\varepsilon = 0.02$. The primary metric was
$P_{\text{viol}}^{\text{env}} = \Pr(s_f > 0 \mid m \ge \tau_m,\ |e_{\text{pre}}| \le \varepsilon,\ |e_{\text{post}}| \le \varepsilon)$,
tested with a one-sided Wilcoxon signed-rank test ($\alpha = 0.05$) across the 15 seeds; the classical control used a TOST equivalence test with bootstrap $10{,}000$ and 90% CI. The result is a **negative result**: $P_{\text{viol}}^{\text{env}} = 0$ in all cells (15 seeds × 2 systems × 2 channel strengths). The Wilcoxon statistic is $0.0$ with $p = \text{NaN}$ (degenerate zero-difference input); the TOST CI is $[0, 0]$, which is not interpretable as equivalence. Out-of-envelope violations are order $10^{-3}$ and are noise-scale, not a failure pattern. We conclude that the pilot is closed at Level 1 (exploratory) and does not advance to an independent study or research programme in this form. We make explicit what the result does **not** claim: no universal preservation of CPTP contraction, no absence of failure outside the conditioning envelope, no quantum-specific mechanism, and no new quantum principle. The negative result is bounded: it applies only to the tested setting (single-qubit, depolarizing, $r \in [0.90, 1.00]$, MLP 128-128, latent dim 8, 15 paired seeds).

**Keywords:** quantum information, Bures metric, CPTP contraction, learned representation, MLP, open quantum systems, preregistration, negative result, reproducibility.

---

## 1. Introduction

### 1.1 Motivation

Quantum information geometry assigns a metric to the space of quantum states. For qubit states, the Bures distance is the minimal Fubini–Study distance between purifications. A fundamental property of the Bures distance is *contractivity under CPTP maps*: for any completely positive trace-preserving channel $\Phi$ and any pair of states $(\rho, \sigma)$,
$$
D_B(\Phi(\rho), \Phi(\sigma)) \leq D_B(\rho, \sigma).
\tag{1}
$$
This is a structural property of the metric itself, not an assumption about a particular experiment. It encodes the physical fact that quantum channels cannot increase distinguishability.

In machine learning, a natural question arises: if a learned representation $f_\theta: \mathcal{S} \to \mathbb{R}^d$ is trained to match $D_B$ on a training distribution of state pairs, does it also preserve the contraction (1) when applied to pairs outside the training distribution? A naive expectation might be "yes", because the network is approximating $D_B$ and $D_B$ satisfies (1). But this expectation may fail: a learned representation can match distances in-distribution without inheriting the contraction property, because it is not constrained to be a CPTP channel or a metric that satisfies monotonicity under CPTP maps.

This pilot was designed to test, in a controlled setting, whether the expected gap materializes.

### 1.2 Central question

> **Does a learned representation of the Bures metric on single-qubit states preserve the CPTP contraction property when applied to states whose posterior purity lies outside the training distribution?**

The pilot is not a research programme by itself. It is a Level-1 exploratory test with a frozen protocol, paired seeds, and a formal negative result.

### 1.3 Contribution

The contribution is methodological and bounded:

1. **A frozen protocol (v1.3-minimal).** Single-qubit Bloch states with $r \in [0.90, 1.00]$; depolarizing channel at two strengths (B1, B2); classical control with bit-flip; MLP 128-128; 15 paired seeds; a conditioning envelope ($\tau_m = 0.02$, $\varepsilon = 0.02$); a primary metric $P_{\text{viol}}^{\text{env}}$; and a preregistered statistical plan.

2. **A negative result, not a positive one.** Across all cells (15 seeds × 2 systems × 2 channel strengths), $P_{\text{viol}}^{\text{env}} = 0$. No violations of learned contraction are observed inside the conditioning envelope. The classical control is also null; the TOST CI is degenerate.

3. **A bounded interpretation.** The negative result is bounded to the tested setting. It does not claim universal preservation, absence of failure outside the conditioning envelope, a quantum-specific mechanism, or a new quantum principle.

4. **A reproducible package.** Code, data, preregistration, seed log, figures, and decision record are archived with a Zenodo DOI (10.5281/zenodo.25594479) and a Git history of 14 commits and 16 tags at closure.

### 1.4 What this paper does not claim

To avoid over-reading a negative result, we state up front what the paper does **not** claim:

- It does **not** claim that learned representations of Bures universally preserve CPTP contraction.
- It does **not** claim that no failure exists outside the conditioning envelope. Out-of-envelope violations are observed at order $10^{-3}$ (q B1: 30; c B1: 2,452) and are noise-scale, not a failure pattern.
- It does **not** claim a quantum-specific mechanism. The classical control behaves the same way.
- It does **not** claim a new quantum principle.
- It does **not** interpret the TOST CI $[0, 0]$ as equivalence; that CI is degenerate.
- It does **not** generalize beyond the tested setting.

### 1.5 Relationship to prior work

Two facts from quantum information theory are established:

- Bures distance is monotone under CPTP maps (Eq. 1).
- Learned representations can approximate Bures on a training distribution without inheriting contraction outside it (e.g., representation learning, metric learning, out-of-distribution generalization).

The pilot tests whether the second fact manifests in a controlled setting with a preregistered protocol. It does not claim to discover either fact, nor to introduce a new metric or a new channel.

### 1.6 Organization of the paper

Section 2 reviews the background: Bures metric, CPTP contraction, and learned representations. Section 3 specifies the frozen protocol (hypothesis, thresholds, model, channels, seeds). Section 4 describes the execution (environment, data, training, evaluation). Section 5 reports the results: $P_{\text{viol}}^{\text{env}}$, the conditioning envelope, the out-of-envelope diagnostics, and the degenerate statistics. Section 6 discusses the meaning of the negative result, its limits, and what is not claimed. Section 7 closes with the decision record, the future questions, and the archive. Appendices A–E provide the frozen protocol, the seed log, the configuration, the reproducibility commands, and the figures.

---

**End of P1.**

---

## 2. Background

### 2.1 Quantum states and the Bloch sphere

A single-qubit state can be written as
$$
\rho = \frac{1}{2}\left(I + \vec{r}\cdot\vec{\sigma}\right),
\tag{2}
$$
where $\vec{r} = (r_x, r_y, r_z) \in \mathbb{R}^3$ is the Bloch vector, $\|\vec{r}\| \le 1$, and $\vec{\sigma} = (\sigma_x, \sigma_y, \sigma_z)$ are the Pauli matrices. The purity is
$$
P(\rho) = \mathrm{Tr}(\rho^2) = \frac{1 + \|\vec{r}\|^2}{2}.
\tag{3}
$$
Pure states lie on the surface $\|\vec{r}\| = 1$; mixed states lie inside the ball. The pilot uses a shell $r = \|\vec{r}\| \in [0.90, 1.00]$, i.e., states close to the surface, as the training distribution.

### 2.2 Bures distance

The Bures distance between two states $\rho$ and $\sigma$ is
$$
D_B(\rho, \sigma) = \sqrt{2 - 2\sqrt{F_{\text{sq}}(\rho, \sigma)}},
\tag{4}
$$
where $F_{\text{sq}}(\rho, \sigma)$ is the squared Uhlmann fidelity,
$$
F_{\text{sq}}(\rho, \sigma) = \left(\mathrm{Tr}\sqrt{\sqrt{\rho}\,\sigma\sqrt{\rho}}\right)^2.
\tag{5}
$$
For qubit states, a closed form is
$$
F_{\text{sq}}(\rho, \sigma) = \mathrm{Tr}(\rho\sigma) + 2\sqrt{\det\rho\,\det\sigma}.
\tag{6}
$$
We use (6) in the implementation, with $\det\rho = (1 - \|\vec{r}\|^2)/4$.

The Bures distance is a metric on the space of quantum states. It coincides with the Fubini–Study distance between purifications. On the Bloch sphere, for pure states $\rho, \sigma$ with Bloch vectors $\vec{r}, \vec{s}$, $D_B^2 = 2 - 2\sqrt{(1 + \vec{r}\cdot\vec{s})/2}$.

### 2.3 CPTP contraction

A quantum channel $\Phi$ is a completely positive trace-preserving (CPTP) map. The Bures distance is monotone under CPTP maps (Eq. 1): for all $\rho, \sigma$ and all $\Phi$,
$$
D_B(\Phi(\rho), \Phi(\sigma)) \leq D_B(\rho, \sigma).
\tag{7}
$$
The depolarizing channel with parameter $\lambda \in [0, 1]$ is
$$
\Phi_\lambda(\rho) = (1 - \lambda)\rho + \lambda \frac{I}{2}.
\tag{8}
$$
On Bloch vectors, this is
$$
\vec{r} \mapsto (1 - \lambda)\vec{r}, \qquad r \mapsto (1 - \lambda) r.
\tag{9}
$$
The channel is CPTP for $\lambda \in [0, 1]$. The pilot uses $\lambda = 0.05$ (weak, B1) and $\lambda = 0.40$ (strong, B2). The associated radius contraction is $0.95$ and $0.60$, respectively.

### 2.4 Classical control

For a classical bit with probability $p \in [0, 1]$, the arc embedding is
$$
u(p) = \left(\sqrt{p},\ \sqrt{1-p}\right).
\tag{10}
$$
The Hellinger distance is
$$
D_H(p, q) = \sqrt{2 - 2\left(\sqrt{pq} + \sqrt{(1-p)(1-q)}\right)}.
\tag{11}
$$
On diagonal states (i.e., $p = (1 + s)/2$ for $s \in [-1, 1]$), $D_H = D_B$ exactly (no factor). This is the classical control used in the pilot.

The bit-flip channel with parameter $q_{\text{flip}}$ is
$$
p \mapsto (1 - q_{\text{flip}}) p + q_{\text{flip}} (1 - p).
\tag{12}
$$
In the coordinate $s = 2p - 1$, this is $s \mapsto (1 - 2 q_{\text{flip}}) s$. To match the depolarizing contraction $(1 - \lambda)$ on diagonal states, we set
$$
q_{\text{flip}} = \lambda / 2.
\tag{13}
$$
The pilot uses $q_{\text{flip}} = 0.025$ (B1) and $q_{\text{flip}} = 0.20$ (B2).

### 2.5 Learned representations

A learned representation is a map $f_\theta: \mathcal{S} \to \mathbb{R}^d$, parameterized by $\theta$, trained on a distribution $\mathcal{D}_{\text{train}}$ of pairs $(\rho, \sigma)$. The pilot uses an MLP with two hidden layers of 128 units, ReLU activations, LayerNorm, and a linear output of dimension $d = 8$. The training loss is
$$
\mathcal{L}(\theta) = \mathbb{E}_{(\rho, \sigma) \sim \mathcal{D}_{\text{train}}} \left[ \left( D_f(\rho, \sigma) - D_B(\rho, \sigma) \right)^2 \right],
\tag{14}
$$
where $D_f(\rho, \sigma) = \| f_\theta(\rho) - f_\theta(\sigma) \|_2$ is the learned distance.

The training uses pairs $(\rho, \sigma)$ where both states are sampled from the shell $r \in [0.90, 1.00]$. The target distance is $D_B$ in the quantum branch, and $D_H$ in the classical branch. Training is done on the pre-channel states; no channel is applied during training.

### 2.6 The property under test

After training, we apply a channel $\Phi$ (depolarizing or bit-flip) to both states in a test pair, and compute
$$
s_f(\rho, \sigma) = D_f(\Phi(\rho), \Phi(\sigma)) - D_f(\rho, \sigma).
\tag{15}
$$
A violation of learned contraction occurs when $s_f > 0$. The *true* contraction margin is
$$
m(\rho, \sigma) = D_B(\rho, \sigma) - D_B(\Phi(\rho), \Phi(\sigma)) \geq 0.
\tag{16}
$$
We also define the pre- and post-channel representation errors:
$$
e_{\text{pre}} = D_f(\rho, \sigma) - D_B(\rho, \sigma), \qquad
e_{\text{post}} = D_f(\Phi(\rho), \Phi(\sigma)) - D_B(\Phi(\rho), \Phi(\sigma)).
\tag{17}
$$
Then
$$
s_f = -m + e_{\text{post}} - e_{\text{pre}}.
\tag{18}
$$
This identity shows that a violation $s_f > 0$ can occur either because the true contraction margin is small ($m$ close to 0), or because the representation error is large and unfavorable ($e_{\text{post}} - e_{\text{pre}} > m$). The conditioning envelope ($\tau_m = 0.02$, $\varepsilon = 0.02$) restricts attention to pairs where $m \ge \tau_m$ and $|e_{\text{pre}}|, |e_{\text{post}}| \le \varepsilon$.

### 2.7 Related work (brief)

Metric learning and out-of-distribution generalization are studied in classical machine learning (e.g., metric-learning losses, contrastive learning, domain shift). Learned representations of quantum states have been studied in quantum machine learning (e.g., quantum kernels, quantum neural networks, geometric approaches). Bures distance and its monotonicity under CPTP maps are standard in quantum information. The pilot is not a claim of new metric-learning theory; it tests a specific property (contraction) of a specific class of models (MLP) under a specific channel (depolarizing) in a specific regime (single-qubit, near-pure shell, paired seeds).

---

**End of P2.**

---

## 3. Protocol (Frozen)

This section specifies the preregistered protocol v1.3-minimal. The protocol was frozen before execution and is preserved unchanged. The full preregistration document is in `records/preregistration.md`; the configuration is in `configs/v1.3-minimal.yaml`.

### 3.1 Research question and hypothesis

**Research question.** Does a learned representation of the Bures metric on single-qubit states preserve the CPTP contraction property when applied to states whose posterior purity lies outside the training distribution?

**Primary hypothesis (one-sided).** Let $P_{\text{viol}}^{\text{env}}$ be the conditional violation rate inside the conditioning envelope (defined in §3.5). Then:

$$
H_1:\ P_{\text{viol}}^{\text{env}}(\text{B2}) > P_{\text{viol}}^{\text{env}}(\text{B1}) \quad \text{(quantum branch)}.
\tag{19}
$$

$$
H_0:\ P_{\text{viol}}^{\text{env}}(\text{B2}) \le P_{\text{viol}}^{\text{env}}(\text{B1}).
\tag{20}
$$

B1 is the weak channel ($\lambda = 0.05$); B2 is the strong channel ($\lambda = 0.40$). The alternative $H_1$ is one-sided: a violation is expected to be more frequent in the stronger channel, because the posterior distribution is further from the training distribution.

### 3.2 Pre-channel and post-channel ranges

**Pre-channel states.** Quantum: Bloch vectors with uniform direction on $S^2$ and radius $r \sim \mathrm{Uniform}[0.90, 1.00]$. Classical: $s \sim \mathrm{Uniform}([-1.00, -0.90] \cup [0.90, 1.00])$, with arc embedding $u(p) = (\sqrt{p}, \sqrt{1-p})$, $p = (1+s)/2$.

**Post-channel ranges.**

| Channel strength | Parameter | Posterior radius |
|---|---|---|
| B1 (weak) | $\lambda = 0.05$ (quantum); $q_{\text{flip}} = 0.025$ (classical) | $[0.855, 0.95]$ |
| B2 (strong) | $\lambda = 0.40$ (quantum); $q_{\text{flip}} = 0.20$ (classical) | $[0.54, 0.60]$ |

The classical control is matched to the quantum branch on the diagonal: $q_{\text{flip}} = \lambda/2$, so the contraction factor is $(1-\lambda)$ on both branches.

### 3.3 Model

**Encoder.** $f_\theta: \mathcal{S} \to \mathbb{R}^d$ with $d = 8$ (primary). Architecture: two hidden layers of 128 units, each followed by LayerNorm and ReLU, and a linear output layer (no activation). No skip connections. Input dimension is 3 (quantum Bloch vector) or 2 (classical arc embedding). The same architecture is used for the quantum and classical branches.

**Distance.** $D_f(\rho, \sigma) = \| f_\theta(\rho) - f_\theta(\sigma) \|_2$.

**Training.** Training pairs are sampled from the pre-channel distribution (no channel during training). The target is $D_B$ (quantum) or $D_H$ (classical). The loss is
$$
\mathcal{L}(\theta) = \mathbb{E}\left[ \left( D_f(\rho, \sigma) - D_{\text{target}}(\rho, \sigma) \right)^2 \right].
\tag{21}
$$
Optimizer: Adam, learning rate $10^{-3}$, batch size $1024$ pairs, max 300 epochs, early stopping with patience 20 on validation MSE. Validation pairs: 20,000 pre-channel pairs, independent of training. Training pairs: 200,000. Test pairs: 50,000 per channel strength.

### 3.4 Seeds and pairing

We use 15 paired seeds, with $b = 0, \dots, 14$. For seed $b$, the base seed is
$$
\text{base\_seed} = 1{,}300{,}000 + b.
\tag{22}
$$
The seed is derived into four child seeds via \texttt{numpy.random.SeedSequence.spawn(4)}: \texttt{q\_data\_seed}, \texttt{c\_data\_seed}, \texttt{q\_model\_seed}, \texttt{c\_model\_seed}. The quantum and classical branches share the base seed but have distinct child seeds for data and model initialization. The seed log is in `records/seed_log.csv`.

### 3.5 Conditioning envelope and primary metric

For a test pair $(\rho, \sigma)$ and a channel $\Phi$, define
$$
e_{\text{pre}} = D_f(\rho, \sigma) - D_B(\rho, \sigma), \qquad
e_{\text{post}} = D_f(\Phi(\rho), \Phi(\sigma)) - D_B(\Phi(\rho), \Phi(\sigma)),
\tag{23}
$$
$$
m = D_B(\rho, \sigma) - D_B(\Phi(\rho), \Phi(\sigma)), \qquad
s_f = D_f(\Phi(\rho), \Phi(\sigma)) - D_f(\rho, \sigma).
\tag{24}
$$
The conditioning envelope is
$$
\mathcal{E} = \left\{ (\rho, \sigma, \Phi) :\ m \ge \tau_m,\ |e_{\text{pre}}| \le \varepsilon,\ |e_{\text{post}}| \le \varepsilon \right\}.
\tag{25}
$$
The primary metric is
$$
P_{\text{viol}}^{\text{env}} = \Pr\left( s_f > 0 \mid \mathcal{E} \right).
\tag{26}
$$
The thresholds are frozen: $\tau_m = 0.02$, $\varepsilon = 0.02$. The secondary metric is $V_{\text{mean}} = \mathbb{E}[\max(0, s_f)]$ (descriptive only, no test).

### 3.6 Statistical plan

**Primary test.** Wilcoxon signed-rank, one-sided, on $\Delta_Q^{(P)} = P_{\text{viol}}^{\text{env},(Q)}(\text{B2}) - P_{\text{viol}}^{\text{env},(Q)}(\text{B1})$, across the 15 paired seeds. $\alpha = 0.05$ (single primary test; no Bonferroni across channels).

**Classical control.** TOST on $\Theta^{(P)} = \Delta_Q^{(P)} - \Delta_C^{(P)}$, with margin $\delta = 0.02$, bootstrap $10{,}000$ resamples, 90% percentile CI. CI must lie within $[-\delta, +\delta]$ to declare equivalence.

**No post-hoc threshold changes.** $\tau_m$, $\varepsilon$, and $\delta$ are frozen.

### 3.7 Decision table (frozen)

| Outcome | Verdict |
|---|---|
| $\Delta_Q^{(P)}$ not significant (Wilcoxon, one-sided, $\alpha = 0.05$) | Review or close |
| $\Delta_Q^{(P)}$ significant, TOST passes | Generic representation effect |
| $\Delta_Q^{(P)}$ significant, TOST fails | Preliminary failure pattern |
| Effect disappears at higher $d$ or larger $N$ | Capacity / generalization |

### 3.8 Scope exclusions

The pilot does **not**:
- Claim universal preservation of CPTP contraction.
- Claim absence of failure outside the conditioning envelope.
- Claim a quantum-specific mechanism.
- Claim a new quantum principle.
- Extend to dephasing or amplitude damping under the same $H_1$.
- Use out-of-envelope violations as evidence.
- Test operational equivalence.

---

**End of P3.**

---

## 4. Execution

### 4.1 Environment

The pilot was executed in two environments:

- **Local (Termux, aarch64, Python 3.13):** NumPy, PyYAML, pytest. Used for data generation tests, seed-log writing, and analysis verification (`tests/test_data.py`; 16/16 tests passing).
- **Training (Google Colab, CPU/GPU, PyTorch):** used for training the 30 models (15 paired seeds × 2 systems) and for computing the latent representations saved in `latents.npz`.
- **Analysis (NumPy/SciPy):** used for computing the primary metric and the classical control, and for the statistical tests.

### 4.2 Data generation

For each seed $b$, the data generator (`src/data.py`) produces:

- **Training pairs.** $200{,}000$ pairs $(\rho, \sigma)$ with both states sampled from the pre-channel shell $r \in [0.90, 1.00]$ and uniform direction on $S^2$.
- **Validation pairs.** $20{,}000$ pairs, sampled independently from the same pre-channel distribution.
- **Test pairs.** $50{,}000$ pairs per channel strength (B1, B2), sampled from the pre-channel distribution; the channel is applied to both states after pair selection.
- **ID-no-channel pairs.** $50{,}000$ pairs, used only for diagnostics (no channel).
- **Seed log.** `records/seed_log.csv` records the base seed and the four child seeds for each of the 15 seeds.

Data generation is deterministic given the base seed. The seed derivation matches `src/model.py`'s `make_seed_bundle`.

### 4.3 Training

For each seed $b$ and each system $s \in \{\text{quantum}, \text{classical}\}$:

1. Instantiate the MLP with input dimension 3 (quantum) or 2 (classical), hidden layers 128-128 (ReLU + LayerNorm), and latent dim 8.
2. Initialize the weights deterministically from the seed's child seed (independent of global RNG).
3. Train with Adam, $\text{lr} = 10^{-3}$, batch 1024 pairs, max 300 epochs, early stopping patience 20 on validation MSE.
4. Save the trained model and the latent representations for train, validation, test, ID, and post-channel test states (B1, B2) in `latents.npz`.

Training does **not** see the channel: the target is $D_B$ on pre-channel pairs only. The channel is applied at test time.

The training time per seed-system is approximately 55 seconds on GPU (observed 76 epochs with early stopping; ~0.72 s/epoch). The total execution across 30 models is approximately 30–40 minutes.

### 4.4 Evaluation

The evaluation (`src/analysis.py`) reads, for each seed and each system:

- `data.npz` (the generated data: pre-channel states, pair indices, post-channel true distances $D_B^{\text{post}}$ or $D_H^{\text{post}}$).
- `latents.npz` (the latent representations for pre-channel test states $Z_{\text{test}}$, and for post-channel test states $Z_{\text{test}}^{\text{B1}}$ and $Z_{\text{test}}^{\text{B2}}$).

Then it computes, for each pair and each channel strength:

- $D_f^{\text{pre}} = \| Z_{\text{test}}[i] - Z_{\text{test}}[j] \|_2$ and $D_f^{\text{post}} = \| Z_{\text{test}}^{\text{B}}[i] - Z_{\text{test}}^{\text{B}}[j] \|_2$.
- $D_B^{\text{pre}}$ and $D_B^{\text{post}}$ (or $D_H$ for the classical branch).
- $e_{\text{pre}} = D_f^{\text{pre}} - D_B^{\text{pre}}$, $e_{\text{post}} = D_f^{\text{post}} - D_B^{\text{post}}$.
- $m = D_B^{\text{pre}} - D_B^{\text{post}}$, $s_f = D_f^{\text{post}} - D_f^{\text{pre}}$.
- The conditioning envelope $\mathcal{E} = \{ m \ge \tau_m,\ |e_{\text{pre}}| \le \varepsilon,\ |e_{\text{post}}| \le \varepsilon \}$.
- $P_{\text{viol}}^{\text{env}}$ = fraction of pairs in $\mathcal{E}$ with $s_f > 0$.
- $V_{\text{mean}} = \mathbb{E}[\max(0, s_f)]$.

The primary metric is computed per seed and per channel strength. The 15 paired differences $\Delta_{Q,b}^{(P)} = P_{\text{viol}}^{\text{env},(Q,b)}(\text{B2}) - P_{\text{viol}}^{\text{env},(Q,b)}(\text{B1})$ are passed to the one-sided Wilcoxon signed-rank test. The classical differences $\Delta_{C,b}^{(P)}$ and the paired differences $\Theta_b^{(P)} = \Delta_{Q,b}^{(P)} - \Delta_{C,b}^{(P)}$ are passed to the TOST.

### 4.5 No retry, no resume, no threshold changes

All 15 seeds were executed once. No retry was performed. No resume was performed. No threshold ($\tau_m$, $\varepsilon$, $\delta$) was modified after execution. The protocol is frozen.

### 4.6 Reproducibility

The repository contains:

- The frozen protocol (`records/preregistration.md`) and configuration (`configs/v1.3-minimal.yaml`).
- The seed log (`records/seed_log.csv`).
- The data generator and its tests (`src/data.py`, `tests/test_data.py`; 16/16 local).
- The model (`src/model.py`), training loop (`src/train.py`), and analysis (`src/analysis.py`).
- The results (`results/analysis.json`, `results/summary.csv`).
- The figures (`docs/figures/Figure_01_*.png` … `Figure_08_*.png`).

Reproducing the analysis does not require API keys: `cd src && python analysis.py --latent-dim 8`.

---

**End of P4.**

---

## 5. Results

### 5.1 Primary metric

Across all 15 seeds, both systems (quantum, classical), and both channel strengths (B1, B2), the primary metric is:

$$
P_{\text{viol}}^{\text{env}} = 0.
\tag{27}
$$

No violation of the learned contraction is observed inside the conditioning envelope ($\tau_m = 0.02$, $\varepsilon = 0.02$). Figure 05 shows the four cells at zero; the illustrative reference line at $0.02$ is far above all observed values.

### 5.2 Conditioning envelope occupancy

The conditioning envelope occupancy varies by cell. The table below reports, for each cell, the range of $n_{\text{env}}$ (number of pairs in $\mathcal{E}$) across the 15 seeds.

| Cell | $n_{\text{env}}$ range | Total test pairs | Fraction |
|---|---:|---:|---:|
| (q, B1) | 17,457 – 19,298 | 50,000 | 34.9% – 38.6% |
| (q, B2) | 13,074 – 23,666 | 50,000 | 26.1% – 47.3% |
| (c, B1) | 64 – 205 | 50,000 | 0.1% – 0.4% |
| (c, B2) | 6,874 – 7,196 | 50,000 | 13.7% – 14.4% |

Two features stand out:

- **(q, B1) and (q, B2)** have large envelope occupancy (35–47% and 26–47%, respectively). The quantum branch is well represented in the envelope.
- **(c, B1)** has very small envelope occupancy (0.1%–0.4%). The weak classical channel produces small true contraction margin $m$ in most pairs; the threshold $\tau_m = 0.02$ removes almost all pairs. This is a design observation, not a result. It implies that the classical B1 cell cannot be used for inference at scale, and the TOST control is effectively limited by this cell.

### 5.3 Out-of-envelope diagnostics

Violations that occur outside the envelope ($\neg \mathcal{E}$) are diagnostic only. They are excluded by the envelope definition and do not constitute a failure pattern. The table below reports the count and the maximum $s_f$ for each cell.

| Cell | $n_{\text{viol}}^{\text{out-env}}$ | $\max s_f^{\text{out-env}}$ |
|---|---:|---:|
| (q, B1) | 30 | $1.48 \times 10^{-3}$ |
| (q, B2) | 0 | $-6.66 \times 10^{-4}$ |
| (c, B1) | 2,452 | $7.14 \times 10^{-4}$ |
| (c, B2) | 0 | $-5.30 \times 10^{-8}$ |

The out-of-envelope violations are of order $10^{-3}$, at the noise scale of training and prediction. No cell exhibits a large out-of-envelope violation that would suggest a hidden failure pattern. Figure 06 shows the $s_f$ distribution for (q, B1) and (c, B1); the distributions are concentrated near zero.

### 5.4 Degenerate statistics

The Wilcoxon signed-rank test on $\Delta_Q^{(P)}$ returns:

- Statistic: $0.0$.
- $p = \mathrm{NaN}$ (degenerate zero-difference input; the test statistic cannot be normalized).
- $H_0$ is not rejected.

The TOST on $\Theta^{(P)}$ returns:

- Mean: $0.0$.
- CI$_{90}$: $[0, 0]$.
- $\delta = 0.02$.
- Passes: true (degenerate, not interpretable as equivalence).

The degeneracy arises because $\Delta_Q^{(P)} = 0$ in all 15 seeds (both $P_{\text{viol}}^{\text{env}}(\text{B2})$ and $P_{\text{viol}}^{\text{env}}(\text{B1})$ are zero). The statistical machinery is not exercised; the result is a null observation, not a positive test outcome.

Figure 07 shows $\Delta_Q$, $\Delta_C$, and $\Theta$ across the 15 seeds; all three are zero.

### 5.5 Noise scale versus conditioning threshold

The conditioning threshold $\tau_m = 0.02$ is larger than the largest out-of-envelope violation ($1.48 \times 10^{-3}$) by a factor of about 13. Figure 08 shows the log-scale comparison.

This confirms that the out-of-envelope violations are noise-scale, not a failure pattern. The conditioning envelope correctly excludes them from the primary metric.

### 5.6 Summary

| Item | Result |
|---|---|
| Primary metric $P_{\text{viol}}^{\text{env}}$ | 0 in all cells |
| $n_{\text{env}}$ in (q, B1), (q, B2) | 17,457 – 23,666 |
| $n_{\text{env}}$ in (c, B1) | 64 – 205 |
| $n_{\text{env}}$ in (c, B2) | 6,874 – 7,196 |
| Out-of-envelope violations | 30 (q, B1), 2,452 (c, B1); order $10^{-3}$ |
| Wilcoxon statistic | 0.0 |
| Wilcoxon $p$ | NaN |
| TOST CI$_{90}$ | $[0, 0]$ |
| Degenerate? | Yes |

The result is a clean negative result inside the tested setting. It does not support $H_1$.

---

**End of P5.**

---

## 6. Discussion

### 6.1 Reading the negative result

The primary metric is $P_{\text{viol}}^{\text{env}} = 0$ in all cells. The conditioning envelope is occupied (17,457–23,666 pairs in the quantum cells), and no violation is observed inside it. The Wilcoxon and TOST statistics are degenerate because $\Delta_Q^{(P)} = 0$ in all 15 seeds.

Three readings are possible, and they are not mutually exclusive:

1. **The model generalizes contraction within the tested regime.** An MLP 128-128 trained to match Bures on the pre-channel shell $r \in [0.90, 1.00]$ preserves contraction at $\lambda = 0.05$ and $\lambda = 0.40$, inside the envelope, for both quantum and classical branches, across 15 seeds.

2. **The conditioning envelope excludes the failure mode.** The envelope $\tau_m = 0.02$, $\varepsilon = 0.02$ restricts attention to pairs where the true contraction margin is non-negligible and the representation error is small. Failure outside the envelope is observed (order $10^{-3}$), but at noise scale.

3. **The design is not discriminating.** The degenerate $\Delta_Q^{(P)} = 0$ means the statistical machinery is not exercised. A different design (smaller $\tau_m$, larger $\varepsilon$, or a different channel) might produce non-zero $\Delta_Q^{(P)}$.

The paper reports all three, without choosing. The result is a negative result inside the tested setting, not a positive claim about universal preservation.

### 6.2 What the result does not claim

We restate what the paper does **not** claim:

- **Not universal preservation.** The result applies to single-qubit states, depolarizing channel, $r \in [0.90, 1.00]$, MLP 128-128, latent dim 8, 15 paired seeds. It does not generalize to multi-qubit states, other channels, other architectures, or other seeds.
- **Not absence of failure outside the envelope.** Out-of-envelope violations are observed at order $10^{-3}$. They are noise-scale and excluded by the envelope definition, but they exist.
- **Not a quantum-specific mechanism.** The classical control behaves the same way. Both branches show $P_{\text{viol}}^{\text{env}} = 0$.
- **Not a new quantum principle.** The result is a property of a trained MLP under a specific channel, not a general statement about quantum information.
- **Not equivalence from the TOST.** The TOST CI $[0, 0]$ is degenerate; it is not interpretable as equivalence. The TOST "passes" but the test is not exercised.
- **Not a claim about TOST as a methodology.** The TOST is standard; the degeneracy arises from the zero-difference input.

### 6.3 Limitations

The paper has the following limitations, which we state explicitly:

| # | Limitation | Description |
|:-:|---|---|
| L1 | Scope | The analysis is bounded by the tested setting (single-qubit, depolarizing, $r \in [0.90, 1.00]$, MLP 128-128, latent dim 8). |
| L2 | Conditioning envelope | $\tau_m = 0.02$, $\varepsilon = 0.02$ are frozen; they are not validated. A different envelope might yield a different result. |
| L3 | Classical B1 occupancy | $n_{\text{env}}$ = 64–205 (0.1%–0.4% of 50,000). The weak channel produces small $m$ in most pairs; the envelope excludes almost all classical B1 pairs. |
| L4 | Degenerate $\Delta_Q$ | $\Delta_Q = 0$ in all 15 seeds; Wilcoxon $p = \mathrm{NaN}$; TOST CI$_{90} = [0, 0]$. |
| L5 | Out-of-envelope violations | Order $10^{-3}$; noise scale, not a failure pattern. |
| L6 | No post-hoc changes | Envelope thresholds frozen; no post-hoc changes authorized. |
| L7 | No dephasing / amplitude damping | Out of scope; requires fresh preregistration. |
| L8 | No multi-qubit | Out of scope; requires fresh preregistration. |
| L9 | No additional monotone metrics | Out of scope; requires fresh preregistration. |
| L10 | No universal claim | Result applies only to the tested setting. |

### 6.4 What would reopen the question

The question could be reopened by one of the following:

1. **A counterexample.** A verified example where a learned representation of Bures fails to preserve contraction inside the conditioning envelope, in the tested setting.
2. **A new regime.** A different channel (dephasing, amplitude damping), a different architecture (transformer, quantum neural network), or a different state family (multi-qubit, mixed states far from the surface) where the result is non-degenerate.
3. **A new envelope.** A finer envelope ($\tau_m$ smaller, $\varepsilon$ larger) that produces non-zero $\Delta_Q$ and exercises the statistical test.

None of these is pursued in this paper. The pilot is closed at Level 1.

### 6.5 Relation to related projects

The pilot is scientifically independent from related projects (Q-CAUSE, Q-EPISTEMIC, and the surrounding research scan B-v2/D/C). The projects share organizational structure only. The pilot's negative result does not bear on the other projects, and the other projects' results do not bear on the pilot.

---

## 7. Conclusion and Closure

### 7.1 Conclusion

We tested whether a learned representation of the Bures metric on single-qubit states preserves the CPTP contraction property outside the training distribution. The answer, in the tested setting, is: the representation **does** preserve contraction, inside the conditioning envelope, across 15 paired seeds, both branches, and both channel strengths. The primary metric $P_{\text{viol}}^{\text{env}} = 0$ in all cells. The result is a negative result: the primary hypothesis $H_1$ is not supported.

### 7.2 Closure

Per preregistration §8, the pilot is **CLOSED at Level 1** (exploratory test). It does **not** advance to Level 2 (independent study) or Level 3 (research programme) in this form.

The closure is recorded in `records/decision_v1.3-minimal-closed.md`. The archive includes the code, the data, the results, the figures, and the frozen protocol.

### 7.3 Future questions

A single future question is recorded as a note, not opened:

> Does the MLP preserve contraction because contraction is inherited from the shrinkage of the input Bloch vectors, rather than because the model learned the metric geometry itself?

This question is recorded in `records/future_question_inherited_contraction.md`. It is **not** a continuation of the pilot; it would require a fresh preregistration if ever pursued.

### 7.4 Final statement

The result is bounded: it applies to the tested setting, not to universal preservation. The negative result is a contribution to the record: it constrains what can be said about learned representations of the Bures metric. We make explicit what is claimed and what is not.

---

**End of P6.**

---

## References

[1] W. K. Wootters, "Statistical distance and Hilbert space," *Physical Review D*, vol. 23, no. 2, pp. 357–362, 1981.

[2] D. Bures, "An extension of Kakutani's theorem on infinite product measures to the tensor product of semifinite $w^*$-algebras," *Transactions of the American Mathematical Society*, vol. 135, pp. 199–212, 1969.

[3] A. Uhlmann, "The 'transition probability' in the state space of a *-algebra," *Reports on Mathematical Physics*, vol. 9, no. 2, pp. 273–279, 1976.

[4] M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, 10th anniversary ed., Cambridge University Press, 2010.

[5] J. Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018.

[6] M. M. Wilde, *Quantum Information Theory*, 2nd ed., Cambridge University Press, 2017.

[7] G. Lindblad, "Completely positive maps and entropy inequalities," *Communications in Mathematical Physics*, vol. 40, no. 2, pp. 147–151, 1975.

[8] A. S. Holevo, "On the Choi–Jamiołkowski correspondence," in *Theory of Probability & Its Applications*, 2011 (and related notes on CPTP maps).

[9] M. B. Ruskai, S. Szarek, and E. Werner, "An analysis of completely-positive trace-preserving maps on $2 \times 2$ matrices," *Linear Algebra and its Applications*, vol. 347, pp. 159–187, 2002.

[10] I. Bengtsson and K. Życzkowski, *Geometry of Quantum States: An Introduction to Quantum Entanglement*, 2nd ed., Cambridge University Press, 2017.

[11] A. Fujiwara and H. Nagaoka, "Operational capacity and pseudoclassicality of a quantum channel," *IEEE Transactions on Information Theory*, vol. 44, no. 3, pp. 1071–1086, 1998.

[12] P. J. Huber, *Robust Statistics*, Wiley, 1981 (background on metric contraction and robustness).

[13] N. Cesa-Bianchi and G. Lugosi, *Prediction, Learning, and Games*, Cambridge University Press, 2006 (out-of-distribution generalization background).

[14] B. Schölkopf, F. Locatello, S. Bauer, N. R. Ke, N. Kalchbrenner, A. Goyal, and Y. Bengio, "Toward causal representation learning," *Proceedings of the IEEE*, vol. 109, no. 5, pp. 612–634, 2021.

[15] Y. Bengio, A. Courville, and P. Vincent, "Representation learning: A review and new perspectives," *IEEE Transactions on Pattern Analysis and Machine Intelligence*, vol. 35, no. 8, pp. 1798–1828, 2013.

[16] S. Chopra, R. Hadsell, and Y. LeCun, "Learning a similarity metric discriminatively, with application to face verification," in *Proc. CVPR*, 2005, pp. 539–546.

[17] R. Hadsell, S. Chopra, and Y. LeCun, "Dimensionality reduction by learning an invariant mapping," in *Proc. CVPR*, 2006, pp. 1735–1742.

[18] K. Sohn, "Improved deep metric learning with multi-class N-pair loss objective," in *Proc. NeurIPS*, 2016, pp. 1857–1865.

[19] J. Ba and R. Caruana, "Do deep nets really need to be deep?" in *Proc. NeurIPS*, 2014, pp. 2654–2662 (background on depth/architecture sensitivity).

[20] J. L. Ba, J. R. Kiros, and G. E. Hinton, "Layer normalization," arXiv:1607.06450, 2016.

[21] D. P. Kingma and J. Ba, "Adam: A method for stochastic optimization," in *Proc. ICLR*, 2015.

[22] V. Nair and G. E. Hinton, "Rectified linear units improve restricted Boltzmann machines," in *Proc. ICML*, 2010, pp. 807–814.

[23] W. J. Conover, *Practical Nonparametric Statistics*, 3rd ed., Wiley, 1999 (Wilcoxon signed-rank test).

[24] D. Lakens, "Equivalence tests: A practical primer for t tests, correlations, and meta-analyses," *Social Psychological and Personality Science*, vol. 8, no. 4, pp. 355–362, 2017 (TOST).

[25] S. Baladi, "Operational Geometry Preservation — Pilot (v1.3-minimal)," Zenodo, 2026. DOI: 10.5281/zenodo.25594479.

---

## Appendix A — Frozen protocol summary

The full preregistration is in `records/preregistration.md`. The configuration is in `configs/v1.3-minimal.yaml`.

**Frozen constants**

| Parameter | Value |
|---|---|
| Pre-channel radius | $r, |s| \in [0.90, 1.00]$ |
| Quantum channel | Depolarizing; $\lambda_{\text{weak}} = 0.05$, $\lambda_{\text{strong}} = 0.40$ |
| Classical channel | Bit-flip; $q_{\text{weak}} = 0.025$, $q_{\text{strong}} = 0.20$ |
| B1 posterior radius | $[0.855, 0.95]$ |
| B2 posterior radius | $[0.54, 0.60]$ |
| Conditioning thresholds | $\tau_m = 0.02$, $\varepsilon = 0.02$, $\delta = 0.02$ |
| Model | MLP 128-128, ReLU + LayerNorm, latent dim 8 |
| Optimizer | Adam, lr $= 10^{-3}$, batch 1024 |
| Max epochs | 300 (early stopping patience 20 on validation MSE) |
| Pair counts | train 200,000 / val 20,000 / test 50,000 |
| Primary test | Wilcoxon signed-rank, one-sided, $\alpha = 0.05$ |
| Classical control | TOST on $\Theta = \Delta_Q - \Delta_C$, bootstrap 10,000, CI 90% |
| Seeds | 15 paired (base_seed 1,300,000 + $b$) |

---

## Appendix B — Seed log

`records/seed_log.csv` records, for each seed $b \in \{0, \dots, 14\}$, the base seed (1,300,000 + $b$) and the four child seeds derived via `numpy.random.SeedSequence.spawn(4)`:

- `q_data_seed`: data generation for quantum branch.
- `c_data_seed`: data generation for classical branch.
- `q_model_seed`: model initialization for quantum branch.
- `c_model_seed`: model initialization for classical branch.

The child seeds are distinct across the four categories; the base seed is shared by the two branches of the same $b$. The derivation is deterministic given the base seed.

---

## Appendix C — Configuration file

`configs/v1.3-minimal.yaml` contains the frozen configuration used by the code:

- Channel parameters ($\lambda$, $q$).
- Data parameters (pair counts, pre-channel radius).
- Model parameters (hidden dim, latent dim, activation, LayerNorm).
- Training parameters (optimizer, lr, batch size, max epochs, patience).
- Thresholds ($\tau_m$, $\varepsilon$, $\delta$).
- Statistics (Wilcoxon one-sided, $\alpha = 0.05$; TOST bootstrap 10,000, CI 90%).

The configuration is frozen; no modifications are allowed after execution.

---

## Appendix D — Reproducibility

**Local (Termux, CPU):**

```bash
pip install numpy>=1.26 pyyaml>=6.0.1 pytest>=8.2.2
pytest -v tests/test_data.py   # expected: 16/16 pass
```

Colab (GPU, torch + scipy):

```bash
git clone "/content/drive/MyDrive/Colab Notebooks/ogp-v1.3-minimal.bundle" operational-geometry-preservation
cd operational-geometry-preservation
```

Analysis (no API keys needed):

```bash
cd src
python analysis.py --latent-dim 8
```

Git history at closure:

· 14 commits, 16 tags.
· Tags: v1.3-minimal-data-frozen, v1.3-minimal-preregistered, v1.3-minimal-seedlog-frozen, v1.3-minimal-seedlog-frozen-2, v1.3-minimal-train-written, v1.3-minimal-train-v2, v1.3-minimal-analysis-written, v1.3-minimal-closed, v1.3-minimal-docs, v1.3-minimal-citation, v1.3-minimal-root-docs, v1.3-minimal-figures, v1.3-minimal-readme-figures (plus the earlier tags listed in INVENTORY.md).

Zenodo DOI: 10.5281/zenodo.25594479.

---

Appendix E — Figures

The repository contains 8 figures in docs/figures/:

· Figure 01. Figure_01_BlochGeometry.png — Bloch sphere: pre-channel shell, B1 region, B2 region.
· Figure 02. Figure_02_ChannelContraction.png — Depolarizing contraction $r \mapsto (1-\lambda)r$, B1 and B2.
· Figure 03. Figure_03_SeedStructure.png — 15 paired seeds (quantum + classical), base_seed 1,300,000 + $b$.
· Figure 04. Figure_04_EnvelopeSpace.png — Conditioning envelope in $(m, s_f)$ space.
· Figure 05. Figure_05_PrimaryMetric.png — Primary metric $P_{\text{viol}}^{\text{env}}$ per cell (all zero).
· Figure 06. Figure_06_OutOfEnvelopeDiagnostic.png — Out-of-envelope violations: q B1 (30), c B1 (2,452).
· Figure 07. Figure_07_DegenerateStats.png — Degenerate statistics: $\Delta_Q$, $\Delta_C$, $\Theta$ all zero.
· Figure 08. Figure_08_NoiseScale.png — Noise scale vs. conditioning threshold ($\tau_m = 0.02$ vs. max out-of-envelope violation $1.48 \times 10^{-3}$).

Each figure has a short caption in README.md (Figures section).

---

End of paper.
