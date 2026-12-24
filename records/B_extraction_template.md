# B-v2 — CISS Model Extraction

Status: Active Research Scan
Classification: Narrowed candidate; not a programme; not closed.
Date: 2026-12-24

---

## Comparison protocol (fixed before any numerical work)

Do not assume that all models predict the same observable.

Separate three observables:
- Photoinduced electron-transfer polarization (B1).
- Interfacial spin density and spin current (Spinterface).
- DC transport spin polarization (B2).

Before any numerical comparison:
1. Fix the physical observable and normalization.
2. Fix chirality convention and spin axis.
3. Specify the physical platform for each model.
4. Separate intrinsic mechanism parameters from device parameters.
5. Record each model's validity regime.
6. Compare only predictions that refer to the same operational measurement.
7. Do not infer biological function from physical spin polarization.

---

## B1 — Vibrationally Mediated DMI

- Citation: Chiesa et al. (2026), Nano Letters 26, 9465–9472.
- DOI: 10.1021/acs.nanolett.6c01653
- arXiv: 2604.03210
- Platform: Donor–chiral bridge–acceptor.
- Dynamics: Redfield equation with coherent effective spin Hamiltonian and
  incoherent transfer rates.
- Hamiltonian: H = H_0 + H_1; parameters t, λ, t_{1ν}, λ_{1ν}, ω_ν.
- Effective spin Hamiltonian:
    H_eff = J s_1·s_2 + J_D (2 s_{z1} s_{z2} − s_{x1} s_{x2} − s_{y1} s_{y2})
            + D_z (s_{x1} s_{y2} − s_{y1} s_{x2})
- DMI coupling:
    D_z = −(4 λ t / Δ') − Σ_ν 4 λ_{1ν} t_{1ν} f(n_ν)
- Observable: P_z = ⟨s_{zD} − s_{zA}⟩
- In the axial model: P_z = ⟨S|T_0⟩ + ⟨T_0|S⟩ (real part of S–T coherence).
- Thermal dependence: vibrational occupation n_ν and f(n_ν).
- Important limitation: no general P(V, T, L) law in the minimal model.
  The paper computes in photoinduced electron transfer and reports at the
  end of the transfer.
- Variables:
    T — appears through vibrational occupation n_ν (not independent).
    V — not a bias variable in this model.
    L — not an independent variable in the minimal model.
    Γ — transfer rate.
- Extraction status: Hamiltonian and observable identified; full parameter
  scan and supporting-information verification pending.
- TODO: verify DOI and arXiv; extract SI (Redfield rates, parameter values).

---

## Spinterface — Metal Interface

- Critical reference: Fransson (2026),
  "An argument why the Spinterface model cannot explain the chirality
  induced spin selectivity effect",
  J. Chem. Phys. 164(22), DOI 10.1063/5.0337054, arXiv 2604.03719,
  PMID 42262048.
- Positive framework reference: Monti, Sharoni & Dubi (2026),
  "The CISS effect as a case of emergent magnetization at metal-molecule
  interfaces", Newton, Article 100736, DOI 10.1016/j.newton.2026.100736.
- Quantum formulation (separate, not the target of the Fransson critique):
  Alwan (2026), "Quantum Formulation of the Spinterface Model",
  arXiv 2610.28406 — NEGF, Au atom with local moment + chiral chain with
  Rashba SOC + two non-magnetic electrodes;
  I_{S_z}(φ) = I_{S_z}^{even}(φ) + I_{S_z}^{odd}(φ).
- Platform: Metal–molecule interface.
- Formalism (Fransson): Green functions, self-energy, interfacial spin
  density and spin current.
  Hamiltonian:
    H = Σ_k ψ_k† ε_k ψ_k + H_mol + ∫ (ψ†(r) v(r) ψ_1 + H.c.) d r
  Spin density:
    ⟨s(r,t)⟩ = −(i/2) lim_{t'→t+} sp σ ∫ G^<_{kk'}(t,t') e^{i(k−k')·r} dk dk'
- Observable to extract: interfacial spin density and/or spin-current
  polarization.
- Important limitation: Fransson's paper is a critique and does not supply
  a universal P(V,T,L) prediction for the positive model.
- Extraction status: formalism identified; exact positive-model
  implementation and quantitative output require separate identification
  (Monti et al. and original spinterface references).
- TODO: extract quantitative predictions from Monti et al.; confront
  Fransson point-by-point; identify observable in the Alwan formulation.

---

## B2 — Tunneling Amplification

- Citation: Baranov, Gali, Lemut & Breitkreiz (2026),
  "Tunneling amplifies chirality-induced spin selectivity and explains
  its current-direction invariance", arXiv 2606.17823,
  DOI 10.48550/arXiv.2606.17823.
  Note: preprint, not a peer-reviewed journal paper (as of this scan).
- Platform: Insulating chiral molecular barrier with electrode contacts.
- Formalism: spin-dependent tunneling, current-induced Zeeman splitting,
  Landauer–Büttiker transport, WKB approximation.
- Current-induced Zeeman splitting:
    H_Z = −σ χ α(I),   α(I) = α_0 · I / I_0
- Transmission:
    T_σ(E) = [ 1 + V_σ^2 sinh^2( L sqrt(2m(V_σ − E))/ℏ ) / (4E(V_σ − E)) ]^{−1}
  WKB:
    T_σ^{WKB} = exp[ −(2L/ℏ) sqrt(2m(V_0 − σ χ α(I) − E)) ]
- Polarization:
    P = |I_+ − I_-| / |I_+ + I_-|
- Current:
    I_σ = (e/h) ∫ T_σ(E) [f_L(E) − f_R(E)] dE
- Interface resistance:
    V_mol = V_b − I R
- Self-consistent: α(I) depends on total current.
- Dissipation role: widens the bias window in which large polarization
  appears; does not directly create polarization.
- Parameters: V_b, T, L, m, V_0, α_0, R.
- Extraction status: transmission and current equations identified.
- TODO: extract typical values, temperature dependence, resistance
  dependence; confirm arXiv ID.

---

## B3 — Geometric SOC (reserved)

- Not entered in current comparison.
- TODO: citation, P(V,T,L) formula.

---

## Structural finding of this scan

The three models do NOT predict the same observable.

| Item | B1 | Spinterface | B2 |
|---|---|---|---|
| Process | photoinduced electron transfer | metal–molecule interface transport | DC tunneling transport |
| Platform | donor–bridge–acceptor | metal–molecule | film/junction with electrodes |
| Output | P_z, S–T coherence | spin density / spin current | current spin polarization |
| Bias V | not a native variable | depends on transport setup | native variable |
| Length L | not independent in minimal model | needs specific geometry | native variable |
| Temperature T | vibrational occupation | interface dynamics | Fermi distribution + dissipation |

Consequence: a direct numerical comparison between B1 and B2 (or B1 and
Spinterface) as currently formulated would compare different physical
quantities that happen to share the symbol P. This is not a fair
comparison and violates the fair-comparison constraint.

---

## Decision gate

The comparison remains open until:
1. The positive Spinterface model is specified quantitatively
   (Monti et al. and original references).
2. The observable mapping between photoinduced (B1) and DC-transport
   (B2) platforms is justified, or the two platforms are explicitly
   separated.
3. Each model's validity regime is recorded.

No numerical search for a (V, T, L) discriminating region is permitted
before (1)–(3) are satisfied.

---

## Next steps (order fixed)

1. Complete B1 extraction: SI, Redfield rates, thermal dependence.
2. Extract positive Spinterface model from Monti et al. and original
   references; confront Fransson point-by-point.
3. Complete B2 extraction: temperature and resistance dependence.
4. Then decide: common platform with a shared observable, OR two
   separate platforms with a justified comparison.
