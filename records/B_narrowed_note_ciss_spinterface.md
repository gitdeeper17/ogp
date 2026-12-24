# B — CISS: Level (2) Narrowed Candidate

Status: NARROWED NOTE — not a programme, not closed, not a benchmark.
Date: 2026-12-24
Scope: Branch "CISS" of B-v2 (Spin dynamics + biological output), Level (2).

## Question (narrow)

For a fixed two-terminal transport model on a common platform (same
chiral geometry, same SOC, same electrodes, same nonequilibrium
conditions), does there exist a value of (V, T, L) where the
vibrationally mediated DMI model (B1) and the metal-interface
spinterface model (Spinterface) predict P(V, T, L) values that differ
beyond uncertainty, such that a single measurement discriminates
between them?

## Three levels (must not be conflated)

1. Existence of a quantum resource in the system — consumed (CISS
   observed experimentally in a wide variety of helical systems).
2. Effect on a physical or chemical output — THIS BRANCH.
3. Contribution to a biological function — not addressed here.

## Model pair (fixed)

### Primary pair

| ID | Model | Role |
|----|-------|------|
| B1 | Vibrationally mediated DMI | Intra-molecular spin-vibration mechanism |
| Spinterface | Metal-molecule interfacial moment feedback | Metal-interface mechanism; target of the Fransson 2026 critique |

Note on Spinterface versions. "Spinterface" covers multiple distinct
models. The version targeted here is the metal-interface mechanism
(feedback between electron motion and a local magnetic moment at the
metal-molecule interface), as discussed in the Fransson 2026 critique.
Other versions — intra-molecular spinterface-like models (Sarkar,
Monti & Dubi, July 2026) and the quantum NEGF spinterface formulation
(Oct 2026) — are NOT the target here, and no verdict applies to them.

### Secondary pair

| ID | Model | Role |
|----|-------|------|
| B1 | (same) | — |
| B2 | Tunneling amplification with dissipation | Magnitude test; reference paper to be fixed |

### Reserved (not entered)

| ID | Model | Role |
|----|-------|------|
| B3 | Geometric SOC (D-B_chi-A) | Requires flexible/stiff junction comparison; higher experimental complexity |

## What is consumed (do not reopen)

- Level (1): CISS observed experimentally in many helical systems.
- SOC alone is insufficient (no-go): structural chirality + SOC alone
  cannot generate spin splitting; CISS still awaits a complete
  theoretical explanation.
- Nonequilibrium requirement (2026): in non-magnetic conductors,
  invariant under time reversal, all measurable CISS signals are odd
  under time reversal and vanish near equilibrium. Structural chirality
  alone is insufficient.
- 26 theoretical mechanisms classified across 4 transport levels
  (unified test, Oct 2026).
- Fransson critique (June 2026): SOC in metal + electron flow does not
  suffice to form a stable local moment at the interface.

## What is NOT consumed (the narrow opening)

- Discrimination between specific fixed versions of B1 and Spinterface
  on a common platform.
- Quantitative P(V, T, L) predictions extracted from the source papers
  (not assumed).
- A region of (V, T, L) where predictions diverge beyond uncertainty.

## Predictions to be derived (NOT established facts)

Each row is a discriminating prediction that must be derived from the
model equations and checked against the source papers. They are NOT
recorded as established facts.

| Test | B1 (expected) | Spinterface (expected) | Status |
|------|---------------|------------------------|--------|
| H->D isotopes | P changes (vibrational frequencies) | P unchanged (electronic) | TO DERIVE |
| Temperature | strong dependence (phonon population) | weak dependence (Fermi-Dirac) | TO DERIVE — 2026 quantum spinterface includes thermal dependence |
| Electrode material | weak dependence | strong dependence (metal SOC) | TO DERIVE |
| Coherence | 10% (coherent) vs <1% (incoherent) | no coherent/incoherent difference | TO DERIVE |

## Fair comparison constraint (from B-v2_active_scan.md)

For each context, fix before seeing results:
- physical resources available,
- empirical information the model may use,
- degrees of freedom and allowed parameters,
- comparison criterion and performance measure,
- rejection conditions.

Additional constraints:
- Common platform: do not compare a donor-acceptor molecular model
  against a metal junction experiment and attribute differences to
  mechanism alone.
- Same geometry, same SOC, same electrodes, same nonequilibrium
  conditions, same P(V, T, L) definition, same number of parameters.

## Reopening conditions (all required for progress)

1. Specific citation for B1 and for Spinterface (metal-interface
   version, target of the Fransson critique).
2. Equations for P(V, T, L) from each paper.
3. Common platform with fixed resources.
4. A region of (V, T, L) with discriminating predictions exceeding
   uncertainty.

## Pre-registered failure condition

- If P(V, T, L) curves for B1 and Spinterface coincide over the entire
  physical parameter region -> question closed as undiscriminable on
  this platform.
- If both isotope and electrode tests show no effect -> both models
  falsified; indicates a third mechanism (B3 candidate).
- If both show effect -> indicates a third mechanism; no winner crowned.
- If isotope only -> B1 supported.
- If electrode only -> Spinterface supported.

## Not claimed

- No quantum advantage.
- No biological function (Level 3 not addressed).
- No programme approval.
- No H1 proved.
- No originality claim.
- No benchmark.
- No verdict on Spinterface versions other than the metal-interface
  version.

## Next step

Extract equations for P(V, T, L) from the source papers (B1, Spinterface,
B2), fix the common platform, and identify a discriminating region
(V, T, L) before any numerical calculation.

## Status update 2 (2026-12-24) — extraction findings change the framing

Three findings from extraction modify the comparison framing:

### 1) Fransson critique is narrower than a universal refutation

- Fransson (2026) attacks a specific claim: SOC + electron flow
  suffices to form a stable local moment at the interface.
- Does NOT prove that all interfacial spin polarization is impossible.
- Distinguishes: spin density in metal / in molecule / mixed component /
  charge current / spin current.

Consequence: Spinterface is NOT falsified — one specific version is.
The B_narrowed_note must not claim Spinterface is refuted.

### 2) B1 mentions possible DMI at metal-organic interfaces

- Chiesa et al. note that vibrationally mediated DMI may also appear at
  metal-organic interfaces.
- If true, B1 and Spinterface are not necessarily mutually exclusive —
  they may be overlapping mechanisms, not competing ones.

Consequence: the "B1 vs Spinterface" discrimination question is weakened.
The reframed question is: overlapping or distinct mechanisms?
This is a different question from "which one wins".

### 3) B1 vs B2 — temperature dependence differs qualitatively

| Model | T dependence |
|-------|--------------|
| B1    | via n_ν (vibrational occupation) — non-monotonic in general |
| B2    | k_B T >= alpha_0 — monotonic suppression at high T |

This is a qualitative discriminator in shape (increase-then-decrease vs
monotonic suppression). It does NOT require the same platform, IF the
observable mapping (P_z vs P) is justified.

But P_z (B1) != P (B2). Numerical comparison remains blocked.
Qualitative shape comparison is possible only after observable mapping.

## Updated priority

- Primary discrimination: B1 vs B2 (quantitative, separated platforms).
- Secondary / reframed: B1 vs Spinterface — overlap or distinct?
- No numerical P(V,T,L) search until Decision gate passes.

## What remains blocked

- Numerical P(V,T,L) comparison: blocked (observable mismatch).
- Observable mapping between photoinduced (B1) and DC-transport (B2):
  needs justification before any comparison, numerical or qualitative.
