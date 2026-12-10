# C1412 spine plan: review from the intended reader's chair

Stance: the target reader, an applied mathematician proving Kuramoto/synchronization theorems, who
reads abstracts and introductions closely and proofs selectively and is not a metastability
specialist. Read: brief, spine plan, v0.2.0 abstract and body, current abstract and body through
Section 10, Figures 1–3.

## 1. Is the reader drawn in?

Yes. "The one story" is the right story: frustration makes the minimum a whole graph, noise picks
six states with no energy preference, switching is slow with no barrier, and six oscillators are
classical.

The best hook: **there is no barrier, yet noise traps the system in six states and makes it hop
between them like a random walk, and the Kuramoto order parameter cannot see it (r = 2/5 on the
whole ground-state network).** For this reader the blind order parameter is the surprise. It is
buried after Theorem 2.1, together with the physical picture of a hop (four oscillators turn
through π relative to the other six at zero energy cost). Both belong in the first paragraph; the
hop picture belongs in the abstract.

The current first paragraph (SDE, then "noise nevertheless selects six states") is good, far better
than v0.2.0's "Consider a real symmetric conference matrix". The current abstract has the hook in
its first half, then loses the reader in a 70-word sentence of general-theorem hypotheses.

## 2. Steps read, skipped, missing

| Step                 | Reader                                                                          |
|----------------------|---------------------------------------------------------------------------------|
| 0 Question           | Reads closely. SDE first, conference-matrix definitions second.                 |
| 1 Network            | Reads statement, simplex picture, order-parameter remark; skips proof.          |
| 2 Along an arc       | Reads Figure 2 (excellent); skips Hessian algebra.                              |
| 3 Junction mass      | Reads ε^{7/2} vs ε^4 and heat capacity 7/2 (5/2 equipartition + 1 quartic).     |
| 4 Resistors          | Likes the metaphor and exact g; skips proof and plateau sets (P1)–(P2).         |
| 5 Switching          | The headline: theorem, ε^{-1}·ε^{-1/2} explanation, simulation.                 |
| 6 d > 2              | One statement and the count; skips the general proof.                           |
| 7 Six oscillators    | Census and dodecahedron; skips Michel's labelling.                              |
| 8 Open problems      | Reads closely: problems 2 and 3 are this reader's field.                        |

Missing or under-weighted:

1. **A picture of the states.** Figure 1 (right) is an abstract K₆. Add phasor diagrams (a binary
   state as two antipodal clusters, 4 and 6; an arc midpoint with four oscillators rotated π/2) and
   a cartoon of a fat junction with thin arcs: "volume, not energy" at a glance.
2. **Figure 3(b) plots agreement minus the chain limit**, a verifier's plot. Show the curves against
   1/6 + (5/6)e^{−12gu/K} itself. Figure 3(a), the hopping trajectory, is the paper's most vivid
   image; cite it from the introduction or move it into Figure 1.
3. **Global landscape as a question to this community.** Open problem 2 (no spurious local minima)
   is the signed counterpart of global synchronization on expanders and of the landscape theorems.
   Pose it in the introduction.
4. **Physical units next to the Main Theorem:** mean switching time ≈ 2.21 ε^{-3/2}/J, ε = D/J.
5. **The free-energy funnel paragraph** (Section 6; entropic barriers in channels) is the physical
   interpretation this reader wants. The plan does not name it; keep it in step 5 or the key idea.
6. Optional: a six-oscillator simulation. With ΔE ≈ 0.031, at ε ≈ 10⁻² six oscillators may also
   look barrierless; one panel of exponentially growing residence times makes the contrast visible.

## 3. v0.2.0 against the current text

v0.2.0 did better: about 5,700 words; a short linear section sequence; a one-clause
general-theorem sentence in the abstract; methods literature in one sentence; no plateau sets,
three-torus, Kuwae–Shioya or log-canonical-threshold paragraphs. Its weaknesses: no SDE, no order
parameter, no simulation, no units, almost no Kuramoto related work.

The current text adds value for this reader: the SDE opening; the J, D translation; the
Ott–Antonsen/Watanabe–Strogatz remark; the order-parameter paragraph and hop picture; Kuramoto
related work (dense networks, landscapes, twisted states, contrarians, random frustration) and the
social-balance triads; the heat capacity; the funnel; the start-in-one-valley corollary (how this
reader thinks of metastability); the simulation; the natural-frequency open problem.

It adds cost: the Scope paragraph with Lee–Seo comparisons; item (E) and a Muckenhoupt strategy
paragraph on page 2; two long metastability-literature paragraphs placed before Figure 1; plateau
sets; the log-canonical-threshold/Wang–Zhu, Kuwae–Shioya and truncated-versus-full-conductance
paragraphs; a 330-word abstract.

## 4. Items moved off the spine

- **General optical identity (D3):** agree. Keep one sentence ("restoring rates along an arc are
  eigenvalues of a cut of the coupling matrix"); drop the transmission vocabulary.
- **Three-torus:** partly disagree. U = Σ sin²xᵢ sin²xⱼ is the toy model this reader likes: a cube
  of junctions, Γ(1/4)³ constants, drawable in 3-D. Keep a short remark with a picture of a
  junction's horns (no figure shows one now); move the proof out.
- **Order 26:** agree, but keep one sentence in the open problems; "is there a family?" is the
  reader's first question.
- **General capacity/Markov theorems (D1):** agree they leave the front matter. The reader does not
  care where proofs live, so (A) is fine; state Theorem 7.1 once, in words first.
- **Method literature:** agree strongly; one paragraph, after the results.
- **Non-coercive Laplace lemmas:** agree.
- **Order six (D2):** keep as contrast; Michel labelling to Appendix B.
- **Unlisted, should leave:** plateau sets, Kuwae–Shioya, log-canonical thresholds/Wang–Zhu,
  truncated-versus-full conductances.
- **Unlisted, must stay:** order parameter, units, Ott–Antonsen, heat capacity, funnel, triads.

## 5. Title and abstract

Title: keep **"Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators."**
Alternative: "Order by Disorder Without a Barrier in Ten Frustrated Kuramoto Oscillators."

> Ten identical Kuramoto phase oscillators with symmetric attractive and repulsive couplings of unit
> strength, arranged as a conference matrix, are frustrated: no configuration satisfies every pair.
> Their minimum energy is attained not at a point but on a network of fifteen circles meeting at
> six binary states, in which every oscillator is in phase or in antiphase with the others; along
> each circle four oscillators turn through a half-turn relative to the other six at no energy
> cost. The Kuramoto order parameter is constant on this network. We prove that weak noise of
> strength ε nevertheless selects the six binary states, by volume rather than energy: at each,
> three restoring forces vanish and the basin is quartically flat. Started from equilibrium, or
> from equilibrium restricted to one state's neighbourhood, the process converges in
> finite-dimensional distributions on the timescale ε^{-3/2} to a random walk on the six states,
> whose connections are resistors of exact conductance √30π⁴/96. The mean transit time from the
> capacitary starting law has the same order. Switching is polynomially slow with no barrier to
> cross. The cause is a count: more than two soft directions meet at each junction. Six oscillators
> with analogous couplings instead have twenty isolated minima and switch by Arrhenius activation.
