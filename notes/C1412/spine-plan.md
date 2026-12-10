# C1412: spine plan for conference-noise-metastability

Revision 2 (2026-12-10), adopted by Tavis: "keep the core tight and easy to read by Steven. Anything
that distracts from the flow and isn't essential to the proof and story goes into appendix or is
dropped." Revision 1 is below the line; reviews: `spine-review-reader.md`, `spine-review-fable.md`.

## Revision 2: the adopted spine

| Step | Content | Notes |
|---|---|---|
| 0 | Question and hook: noisy frustrated Kuramoto network; the order parameter is 2/5 on every ground state, so it cannot see the switching; a hop turns four oscillators half a turn against the other six at no energy cost | First paragraph; abstract about 200 words, "We prove", true strength |
| 1 | Ground states form the doubled K₆ (`thm:graph`) | Algebra kept; order-parameter remark moves to step 0 |
| 2 | Along an arc: Hessian for n = 10, w(τ) ∝ sin⁻³(2τ) | General optical identity dropped to one sentence |
| 3 | Junction: quartic form, mass law, selection, Gamma(7/2) (`lem:comparison`, `thm:mass`) | Key idea: volume, not energy |
| 4 | Arcs are resistors: capacity limit, g = √30π⁴/96 (`thm:cap`) | Proved once in general form in the mechanism theorem / appendix |
| 5 | Local mixing at a junction (`thm:poincare`) | The hard step; second use of d > 2; statement plus one strategy paragraph |
| 6 | Barrierless switching: hitting time, Markov chain on the doubled K₆, start in one valley (`thm:time`, `thm:markov`, `cor:conditioned-start` for n = 10); simulation plotted against the chain curve; switching time in physical units | Cylinders as the valleys |
| 7 | Mechanism: one merged general theorem (selection, capacity, Markov limit whenever d > 2 soft directions meet), ten oscillators as its corollary via an explicit hypothesis-check lemma; three-torus as a short remark | Proofs in Appendix A |
| 8 | Contrast: six oscillators are Arrhenius (`thm:six-census`, `prop:six-arrhenius` statements) | Proofs in Appendix B |
| 9 | Open problems, including higher-energy local minima as a signed counterpart to expander synchronization | |

Main Theorem (introduction): ten oscillators, steps 3–6, valleys = junction cylinders.
New figure: phasor diagrams of a binary and a mid-arc state, with a cartoon of a junction and its arcs
(doubles as the three-torus picture). Appendices: A proofs of the mechanism theorem and local mixing;
B order six; C verification. Off-spine seeds: `off-spine-holding.md`.

---

## Revision 1 (superseded)

Date: 2026-12-10. Governing brief: `notes/C1412/paper-brief.md`. Supersedes
`restructure-plan.md` (section budgets) until the spine is agreed.

Target (Tavis): a clear, sharp paper that Steven Strogatz would appreciate. Anything non-essential
to that reader, or written for a different audience, moves to a new companion paper.

## The one story

Ten identical Kuramoto oscillators with signed couplings (a conference matrix) cannot satisfy every
pair, so their ground state is not a point but a network: thirty zero-energy arcs joining six
binary states. Weak noise selects those six states by volume, not energy, and the system switches
between them with no barrier, on the polynomial timescale ε^{-3/2}, as a random walk on the doubled
K₆ whose arcs are resistors of exact conductance √30π⁴/96. The reason is a count: more than two
soft directions meet at each junction. Six oscillators, with the analogous couplings, have isolated
minima and switch by classical Arrhenius activation.

## Spine (each step needs the previous one)

| Step | Content | Current material | Reader gets |
|---|---|---|---|
| 0 | Question: what does weak noise do when frustration makes a Kuramoto ground state degenerate? | Intro model paragraph, landscapes figure | The phenomenon in Kuramoto language |
| 1 | The ground state is a network: 15 circles, doubled K₆ | `thm:graph`, Section 2 (Paley(9)/rook/Petersen algebra), order-parameter remark | An exact, elegant classification |
| 2 | Along an arc: the restoring rates and transverse volume w(τ) ∝ sin⁻³(2τ) | `thm:bridge` specialised to n = 10, `eq:weight` | Why arcs are cheap to stay on yet narrow |
| 3 | At a junction: quartic form, finite mass, selection, Z ~ 6Kε^{7/2}, Gamma(7/2) energy law | `lem:comparison`, `thm:mass` | The key idea: volume, not energy |
| 4 | The arcs are resistors: capacity limit, g = √30π⁴/96 | `thm:cap` (ten oscillators) | An exact electrical network |
| 5 | Barrierless switching: hitting time K/(10g) ε^{-3/2}; Markov chain on the doubled K₆; start in one valley; simulation | `thm:time`, `thm:markov`, `cor:conditioned-start` (n = 10), switching figure | The headline dynamics, seen and proved |
| 6 | Why: d > 2 soft directions (one statement, the counting argument) | `thm:general` statement and the d > 2 / d = 2 dichotomy | The mechanism, beyond this example |
| 7 | Contrast: six oscillators are Arrhenius | `thm:six-census` statement, `prop:six-arrhenius` statement | Two landscapes, one question |
| 8 | Open problems | Section 10 | What is not proved |

Main Theorem in the introduction packages steps 3–5 for ten oscillators, at true strength
(finite-dimensional distributions from stationary or valley-conditioned starts; capacitary
hitting time).

Appendices carry proofs only: A, local mixing and the Markov limit; B, the order-six census and
Michel's theorem; C, verification (evidence bundles, Lean companion, simulation).

Target length: main text about 6,500 words (v0.2.0: about 5,700; now about 11,300).

## Material off the spine (proposed destination)

| Material | Why off the spine | Destination |
|---|---|---|
| General optical–dynamical identity for all conference matrices (`thm:bridge` in general, `eq:wgeneral`, `eq:opticalresistance`, transmission vocabulary) | Conference-matrix spectral theory; only the n = 10 Hessian is used | Companion paper, or the `conference-cut-spectra` series |
| Three-torus proposition (`prop:three-torus`) | Example of the general theorem for probabilists | Companion paper |
| Order-26 remark (130 binary states, higher strata) | Outside the theorem's scope; a research thread of its own (cards C1403, C1437) | Companion paper |
| General capacity theorem in dimension N, general Markov theorem `thm:general-markov` as a headline, plateau-set generality, soft-topology discussion | Verifier material | See decision D1 |
| Method literature (resolvent route, Kramers–Smoluchowski / Γ-convergence, dumbbells, narrow tubes) at length | Verifier material | One short paragraph in Section 5; full account in the companion paper |
| Non-coercive Laplace lemmas (C1404 theory) | Never in this paper | Companion paper |

## Decisions the reviews should test

- **D1 — where the general machinery lives.**
  (A) Keep it in this paper's appendix as the proof route: Section 6 states `thm:general`; the
  ten-oscillator theorems are proved by specialising the general appendix proofs (as now). Least
  rework, no risk to settled proofs; the generality stays a visible selling point in one statement.
  (B) Prove everything for ten oscillators only (d = 4, f = 5, N = 9) and move the general theory
  (with `thm:general-markov`, the general capacity theorem, three-torus, d = 2 log case) to the
  companion paper. Concrete and shorter in concept, but the appendix proofs must be rewritten and
  re-verified, and the "mechanism" section can only state the general principle with a pointer.
  Recommendation: (A).
- **D2 — order six.** Keep as the contrast (step 7), with statements in the main text and proofs in
  Appendix B (recommended), or move to the companion paper and cite.
- **D3 — general optical identity.** Keep only the n = 10 Hessian computation (recommended), or keep
  the general identity as a short remark.
- **D4 — companion paper scope.** "Metastability at quartic junctions" for probabilists and
  analysts: the general principle in full, the three-torus example, d = 2, the order-26 stratified
  picture, the non-coercive Laplace lemmas, and the method literature. Is that a coherent paper,
  or two?

## Constraints (unchanged)

- Every proof stays complete in this paper for whatever it states; no theorem may rest on the
  companion paper unless that paper is released first.
- The acknowledgment stays as written. The AI-assistance disclosure is not edited.
- Correctness fixes from referee report 7 (majors 2–4) proceed regardless of the spine.
