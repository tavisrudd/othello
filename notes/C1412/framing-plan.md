# Plan: reframing "Noise Chooses Six States" for a synchronization / nonlinear-dynamics reader

Paper: *Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators* (repository
`conference-noise-metastability`, current release v0.12.0). The plan responds to an advisory read
by a reader from the Kuramoto / synchronization community. The mathematics is settled: four
independent cold referee reads found no error. The goal is that a dynamicist meets the
phenomenon first and finds conventions, terminology and evidence in the form they expect, without
weakening any precise statement.

## Setting, for a reviewer who has not seen the paper

Ten identical phase oscillators with energy E(θ) = −½ z*Cz, z_j = e^{iθ_j}, and gradient flow
θ̇_j = Σ_k C_jk sin(θ_k − θ_j). C is a 10×10 symmetric ±1 matrix with zero diagonal and C² = 9I
(the Paley(9) conference matrix). The noise is the reversible diffusion with generator
εΔ − ∇(U + εV)·∇, where U = E + 15 ≥ 0, on the torus modulo common rotation. The ground state is
not isolated: it is a network of 30 zero-energy arcs (15 circles) joining six "binary" states, at
which every oscillator is in phase or antiphase. The paper proves:
- weak noise concentrates on the six binary states (an entropic effect: three restoring forces
  vanish there and the basin is quartically flat);
- the stationary dynamics, coarse-grained to junction neighbourhoods, converge on timescale
  ε^{−3/2} to a six-state Markov chain whose rates come from exact arc conductances
  (g = √30π⁴/96);
- a general version for any network of ground-state arcs meeting at quartic junctions with d > 2
  soft directions (timescale ε^{−(d+2)/4});
- by contrast, six oscillators with the corresponding couplings have 20 isolated minima joined by
  30 saddles in a dodecahedral pattern, with Arrhenius switching.

## Proposed changes

1. **Illustrative simulation figure (new numerics).** Euler–Maruyama simulation of the order-ten
   diffusion at several ε (for example 0.02, 0.01, 0.005, 0.0025), with:
   (a) a time series of the valley index (which of the six junction neighbourhoods the state is
   in), showing hops between six states;
   (b) mean residence time against ε on log–log axes, compared with slope −3/2 and the predicted
   prefactor K/(10g) ≈ 2.21 (in the paper's time units);
   (c) optionally the empirical two-time agreement probability against 1/6 + (5/6)e^{−12gt/K}.
   It would be labelled illustrative and non-load-bearing: no theorem depends on it. A seeded,
   reproducible script, its output data and SHA-256 hashes would ship in the verification
   directory. The order-six Arrhenius contrast could be added as a second panel.
   Open questions: which ε range shows the scaling cleanly (the scale separation is only about
   ε^{−1/2} ≈ 10 at ε = 0.01); how to define the valley index robustly in simulation (fixed
   δ cylinders versus nearest binary state); finite-ε corrections to the prefactor.

2. **Opening leads with the phenomenon.** Rewrite the first paragraph of Section 1 (and retitle
   the section, currently "Two landscapes, one question") so it begins with ten oscillators,
   noise, and what happens. Introduce the conference matrix second. Add the order-parameter
   hook: on every ground state the Kuramoto order parameter is r = |Σ_j z_j|/10 = 2/5 (checked by
   hand: every binary state has coordinate sum ±4, and along each arc |Σ z_j| = 4). So the
   standard synchronization observable is constant on the whole ground-state network and cannot
   see the switching. This would be stated as a proposition with a two-line proof.

3. **"Barrierless" made precise.** Keep "no energy barrier", and add that there is an entropic
   (free-energy) barrier: the log-ratio of junction mass to arc mass is about ½ε ln(1/ε) in energy
   units, and it accounts for the extra ε^{−1/2} in the timescale relative to diffusion along an
   arc. Relate this to the entropic-barrier and narrow-channel (Fick–Jacobs) literature, citing
   only sources verified at the depth stated. State the Gamma(7/2) law of U/ε also as an effective
   heat capacity of 7/2 (generalized equipartition: five quadratic fast modes give 5/2 and four
   quartic soft modes give 4 × 1/4).
   The title keeps "Barrierless"; the abstract already says "with no barrier to cross". The open
   question is whether to change that to "with no energy barrier".

4. **Kuramoto conventions.** Add one paragraph after the model:
   (a) the conversion to the standard form θ̇_i = ω_i + (K/N)Σ_j a_ij sin(θ_j − θ_i) with additive
   noise of strength D, giving ε = DN/K with time measured in units of N/K (to be checked);
   (b) a sentence that z here is the vector of phasors, not the order parameter;
   (c) why natural frequencies are absent: a frequency spread is a non-reversible drift, so the
   reversible perturbation εV cannot represent it. Narrow the current sentence "A fixed V
   accommodates weak coupling biases" accordingly; frequency spread is the paper's third open
   problem;
   (d) one sentence on why Ott–Antonsen and Watanabe–Strogatz reductions do not apply here (signed,
   non-identical-coupling, non-global network; small n).
   Renaming z (it appears throughout) is not proposed.

5. **Terminology, figures and caveats.**
   (a) Prefer "ten oscillators" and "six oscillators" to "order ten" and "order six" in prose
   (keep "order" where the matrix order is meant);
   (b) gloss "binary state" once as a collinear (in-phase/antiphase) configuration;
   (c) reduce the names for the six states and their neighbourhoods to two (state and
   neighbourhood); "plateau set" stays only as the technical name in the capacity section;
   (d) add a small inset to Figure 1 showing the ten phases on the unit circle at a binary state
   and at an arc midpoint, and draw both arcs of each doubled pair;
   (e) collect the repeated scope caveats (stationary process, finite-dimensional distributions,
   no path-space or holding-time claim, higher-energy minima not excluded) into one "Scope"
   paragraph after the main results;
   (f) move the list of Lean axioms from the paper's verification section to the repository
   README, keeping one sentence on formal coverage in the paper.

6. **Literature this community expects.** Candidates suggested from memory by the advisory reader,
   each to be fetched and read before citing, with read depth recorded:
   Daido (1992) on quasientrainment / order functions; Hong and Strogatz (2011) on conformists and
   contrarians (mixed-sign couplings); van Hemmen and Wreszinski on the Lyapunov function of
   Kuramoto models; work on spurious local minima / stable equilibria in Kuramoto networks (for
   example Wiley–Strogatz–Girvan 2006 on twisted states, and more recent results on
   non-synchronizing stable states). Only verified sources would be cited, each in one sentence
   saying how it relates.

## Constraints

- No theorem statement changes content. Statement-level wording changes go through the claim-map
  review.
- Every new numerical claim ships with a reproducible bundle and is marked illustrative.
- The style guide applies: lead with the object and result, one notation per role, no defensive
  repetition, no process narration, no "first/novel" claims.
- The AI-assistance disclosure and the Acknowledgments are not edited.
- A fresh cold referee read precedes the next release.

## Questions for reviewers

1. Is anything here likely to make the paper worse for its primary (probability / mathematical
   physics) audience while helping the dynamics audience?
2. Is the entropic-barrier framing in item 3 correct as stated (½ε ln(1/ε), and the attribution
   of the ε^{−1/2})?
3. Is the conversion in item 4(a) right?
4. For item 1, what simulation design would convincingly show the six-state chain and the ε^{−3/2}
   law at accessible ε, and what pitfalls should it avoid?
5. What is missing from this plan that a synchronization reader would expect?

---

# Revision 2 after the Astra and Fable reviews (2026-12-09)

Reviews: `notes/C1412/astra-plan-review.md` (GPT-6.2-Astra via Codex) and
`notes/C1412/fable-plan-review.md` (Fable). Both verified the math of items 2–4 and agree on every
point below except where noted.

Changes to the plan:
- **Item 1 (simulation).** The primary panel is the stationary two-time agreement probability
  against 1/6 + (5/6)e^{−12gt/K}, because that is what `thm:markov` proves. Astra adds the
  7/12-crossing lag t_{1/2} ≈ (K log 2/12g) ε^{−3/2} as the exponent-and-clock test. Residence
  times, if shown, are captioned as an observation outside the theorems (the paper claims no
  holding-time convergence). Design:
  - Simulate all ten phases with independent noises (do not pin an oscillator), quotient only when
    measuring.
  - Fable: dt ≤ 0.005 or the Leimkuhler–Matthews scheme (Euler–Maruyama at 0.02 biases the
    prefactor by about 7%). Astra: start at 0.02 and refine. Either way, refine until stable.
  - Valley cores via the overlaps m_α = |s_α*z|/10 > 0.95, with 0.90 as a robustness check;
    core-to-core hops; at least ~2000 hops per ε; extend ε as low as the budget allows (Fable:
    to ~6×10⁻⁴; ~18% of time is in transit at ε = 0.01).
  - Fit with the finite-ε correction (Tε^{3/2} = a + bε^{1/2}).
  - A predeclared pilot with a failure criterion; report all attempted ε if the curves fail to
    collapse.
  - Omit the six-oscillator simulation.
  - Ship seeds, scripts, data and SHA-256 hashes; the figure is illustrative.
- **Item 2 (order parameter).** It becomes a remark, not a proposition. The proof is one line: on
  every ground state Cz = 3z, and the apex row gives Σz_j = 4z_0, so r = 2/5 (Astra). Caveat
  (Fable): r depends on the signed gauge (switching s_1 to all-ones gives r = 1 at s_1 and 1/5
  elsewhere). The gauge-invariant observables that see the hops are the six overlaps m_α. Add the
  physical picture of a hop: four oscillators rotate by π against the other six, and the two arcs of
  a pair are the two senses of rotation.
- **Item 3 (entropy).** Use "entropic trap" or "funnel", not "barrier". Free energy along an arc is
  a monotone logarithmic funnel of depth ¾ ε ln(1/ε) (Fable); the junction-to-arc mass contrast is
  ½ ε ln(1/ε) per unit arc length, and it accounts for the extra ε^{−1/2} (both). The heat capacity
  7/2 needs a moment argument, not just the weak limit: Z_{ε/(1−s)}/Z_ε → (1−s)^{−7/2} (or
  ⟨e^{U/2ε}⟩ → 2^{7/2}) gives convergence of mean and variance to 7/2. Phrase it through homogeneity
  of the quartic, not "four modes × ¼".
- **Item 4 (conventions).** The conversion ε = D/J = DN/K_coup with time unit 1/J = N/K_coup is
  confirmed for dθ_i = J Σ_j C_ij sin(θ_j − θ_i) dt + √(2D) dW_i. Use J for the coupling (K is the
  vertex-mass constant), and state that the full-torus equation projects exactly onto the quotient.
  Correction: the network is a signed **complete** graph, so the reason Watanabe–Strogatz and
  Ott–Antonsen do not apply is that the local fields (Cz)_i differ (no common forcing), not
  "non-global". Call the model an overdamped frustrated XY system with reciprocal couplings.
- **Item 5 (terminology).** Three names, not two: binary state, junction, valley. **Keep the Lean
  axiom sentence in the paper** (the style guide requires reporting axioms). The Scope paragraph
  collects repeated caveats but must not remove the caveats inside `thm:markov`, at the capacitary
  start, or the one-sidedness of the spectral bound. Make explicit decisions on abstract length and
  on Section 3's optical vocabulary.
- **Item 6 (literature).** Hong–Strogatz (2011) is a non-gradient contrast, not a neighbour (one
  clause at most). The rest is unchanged: verify before citing.
- **Added.** Langevin form first; one-clause glosses for capacity, local Poincaré inequality and
  horns at first use; a validity range in ε taken from the simulation.
