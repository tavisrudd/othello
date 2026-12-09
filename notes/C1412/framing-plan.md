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
