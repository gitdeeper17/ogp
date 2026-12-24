# Pre-registration — Operational Geometry Preservation (v1.3-minimal)

Status: FROZEN
Version: v1.3-minimal
Date of freeze: 2026-12-23

## 1. Research question

Does a learned representation of the Bures metric on single-qubit states
preserve the CPTP contraction property when applied to states whose
posterior purity lies outside the training distribution?

## 2. Primary hypothesis (one-sided)

H1:
  P_viol_env(B2) > P_viol_env(B1)  (quantum branch, depolarizing channel)

H0:
  P_viol_env(B2) <= P_viol_env(B1)

Definitions:
  B1: lambda = 0.05  (weak; posterior radius in [0.855, 0.95])
  B2: lambda = 0.40  (strong; posterior radius in [0.54, 0.60])
  Pre-states: radius in [0.90, 1.00], uniform direction on S^2 (quantum)
              or arc u(p) = (sqrt p, sqrt(1-p)) (classical)

## 3. Metrics

Primary metric (used in H1):
  P_viol_env = Pr( s_f > 0 | m >= tau_m, |e_pre| <= eps, |e_post| <= eps )

with:
  e_pre  = D_f(pre)  - D_B(pre)
  e_post = D_f(post) - D_B(post)
  m      = D_B(pre)  - D_B(post)
  s_f    = D_f(post) - D_f(pre)

Frozen thresholds:
  tau_m = 0.02
  eps   = 0.02
  delta = 0.02  (TOST margin)

Secondary descriptive metric (NOT tested, NOT used in decision):
  V_mean = E[max(0, s_f)]

## 4. Statistical plan

Primary test (single, one-sided):
  Wilcoxon signed-rank on paired differences across 15 seeds:
    Delta_Q,b = P_viol_env^(Q,b)(B2) - P_viol_env^(Q,b)(B1)
  alpha = 0.05 (single primary test; no family-wise correction).

Classical control:
    Delta_C,b = P_viol_env^(C,b)(B2) - P_viol_env^(C,b)(B1)
    Theta_b   = Delta_Q,b - Delta_C,b

  TOST on Theta:
    H0: |E[Theta]| >= delta
    H1: |E[Theta]| <  delta
  CI: bootstrap on {Theta_b}, 10,000 resamples, 90% percentile interval,
      must lie strictly within [-delta, +delta].

No a priori claim of statistical power.

## 5. Explicitly NOT tested

- V_mean (descriptive only)
- Secondary latent dimensions d in {2, 3, 4, 16}
- Sensitivity thresholds tau_m in {0.05, 0.10}, eps in {0.01, 0.04}
- Dephasing and amplitude-damping channels
- Cross-family comparisons
- Any quantum-vs-classical claim beyond the TOST above
- Any operational equivalence test

## 6. Data generation (frozen)

- Quantum pre-states: r in [0.90, 1.00], uniform direction on S^2.
- Classical pre-states: s in [-1.00, -0.90] U [0.90, 1.00], arc embedding.
- Channels:
    quantum:   depolarizing, lambda_w = 0.05, lambda_s = 0.40
    classical: bit-flip with q = lambda/2 (0.025, 0.20)
- Pairs: 200,000 train / 20,000 val / 50,000 test (per B1, B2), 50,000 ID.
- Seeds: 15 paired seeds derived from base_seed = 1,300,000 via
        SeedSequence.spawn(4). Seed log in records/seed_log.csv.

## 7. Model (frozen)

- MLP: 2 hidden layers of 128 units each,
       Linear -> LayerNorm -> ReLU per hidden layer,
       Linear output (no activation), no skip connections.
- Quantum input_dim = 3; classical input_dim = 2.
- Primary latent dim = 8.
- Optimizer: Adam, lr = 1e-3, batch = 1024.
- Max epochs = 300, early stopping patience = 20 on validation MSE.
- Loss: E[(D_f - D_target)^2], D_target = D_post(B1) on training pairs.

## 8. Decision table (frozen)

| Outcome                                                      | Verdict                          |
|--------------------------------------------------------------|----------------------------------|
| Delta_Q not significant (Wilcoxon, one-sided, alpha=0.05)    | Review or close                  |
| Delta_Q significant, TOST passes (|E[Theta]| < delta)        | Generic representation effect    |
| Delta_Q significant, TOST fails (Theta > delta)              | Preliminary failure pattern      |
| Effect disappears at higher d or larger N                    | Capacity / generalization effect |

A positive result is a failure pattern of a learned representation,
NOT a claim of a new quantum principle. Any follow-up study is separate.

## 9. Scope exclusions

- No multi-qubit systems.
- No additional monotone metrics.
- No operational equivalence or class-based representation.
- No claims of quantum advantage or quantum-specific causality.
- No causal claims about the origin of the effect.
