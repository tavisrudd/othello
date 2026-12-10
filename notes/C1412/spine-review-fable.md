# C1412: review of the spine plan (structure and logical soundness)

Date: 2026-12-10. Reviewed: `spine-plan.md` against `paper-brief.md`, v0.2.0, and the current
`papers/conference-noise-metastability/body.tex` (line numbers below are in that file unless
prefixed "plan").

## Verdict

The spine is right and is one story. Adopt it with D1(A), with three corrections:

1. Under (A) the general machinery does not leave the paper: it is the theorem proved in
   Appendix A, and step 5 is its corollary. This limits what a companion can contain (D4).
2. The local Poincaré inequality (`thm:poincare`) is missing from the spine table (plan 23–31).
   It is the paper's one hard step and the second use of d > 2.
3. The check that ten oscillators satisfy the general hypotheses (now the "proof of
   `thm:markov`", 480–484) has no home in the plan. It is the hinge between steps 1–3 and 5.

## 1. Is the spine one story?

Yes for steps 0–5. Step 7 is a leaf: nothing at ten oscillators uses it; it is a contrast (D2).
Step 6 is presented as an afterthought but under (A) it is the logical root of step 5:
`thm:markov` is proved only by specialisation (480–484), and `cor:conditioned-start` (456–475)
and `thm:poincare` (389–392) are stated under the general hypotheses. Stating the general
theorem after the dynamics is fine, provided Appendix A restates its hypotheses.

Should be off, and not listed by the plan: the log-canonical-threshold and Wang–Zhu paragraph
(187); the channel-diffusion gloss (second half of 296; the first three sentences explain the
exponent 3/2 and stay); the Kuwae–Shioya paragraph (488); the Scope paragraph (36), which the
Main Theorem and one sentence replace.

Off the spine but needed:

- **Local mixing.** One paragraph in step 5: the rescaled junction measure has zero spectral gap
  (381), so a six-state chain is not automatic; truncation at radius δ gives gap ≥ cε/δ², which
  beats the hopping rate ε^{3/2}. Statement only; proof in Appendix A. Step 6 must then say that
  d > 2 is used twice: finite junction mass, and local equilibration faster than hopping.
- **Hypothesis check.** A short lemma closing step 3: the ten-oscillator potential is a quartic
  junction graph with (N, d, f) = (9, 4, 5), fast Hessian 6I, spherical Hessian 100I, m_i = K.
- **Spectral upper bound** (298–302): two sentences; open problem 2 refers to it.
- **Plateau sets** cannot vanish: `thm:time` uses balls (269), `thm:markov` sheared cylinders
  (383–387). State `thm:cap` for balls in the main text, as v0.2.0 did, and put (P1)–(P2) with
  the cylinder case in Appendix A.

## 2. Logical dependencies and D1

The dependencies run both ways:

- ten-oscillator → general: the proof of `thm:general` reuses the proofs of `lem:comparison`
  (331) and `thm:cap` (345), as does `lem:general-cyl`(iii) (912);
- general → ten-oscillator: `thm:markov`, `cor:conditioned-start`, `thm:poincare` as above;
- Appendix A cites the proof of `thm:general` (583, 876, 989), so that proof must head
  Appendix A.

There is no circularity: `thm:graph` → arc Hessian → `lem:comparison` → `thm:mass` → `thm:cap` →
`thm:time`; then general theorem → local gap → Markov limit → ten-oscillator corollary.

**D1: (A) is correct, and (B) is worse than the plan says.** The plan calls (B) "shorter in
concept". Every lemma of Appendix A (`lem:cap-geometry` through `lem:profile`) uses only a
quartic vanishing on lines with positive spherical Hessian, a positive fast block, straight arcs,
and d > 2. None uses a special feature of ten oscillators or would shorten at d = 4: evenness
improves the remainder from O(|x|⁵) to O(|x|⁶) and S₆ makes the vertices equivalent, but no
estimate changes. So (B) is a symbol substitution over the whole appendix that:

- saves essentially no words;
- replaces each visible d > 2 (754, 777, 834, 986, 1138) by arithmetic, hiding the mechanism;
- reopens the settled constant bookkeeping (572–595), with risk of exponent slips (e.g. 983);
- disturbs stable labels and their Lean and claim-map annotations;
- leaves step 6 as an unproved pointer, against the plan's own constraint (plan 75–76);
- makes the companion reprint the same proofs with letters restored.

Rework for (B): rewrite and re-verify the whole appendix, then a fresh cold read. For (A):
relocation of text and one merged statement, no proof changes.

Refinement of (A): state **one** general theorem in step 6, merging `thm:general`, `thm:poincare`
and `thm:general-markov`, with the three labels kept on its parts. The main text then has two
headline statements: the Main Theorem and its general form.

## 3. Draft Main Theorem

> **Main Theorem (ten oscillators).** Let $C$ be the conference matrix of order ten, $U=E+15$,
> $V$ a smooth function on $\mathbb T^{10}/S^1$, and $X^\varepsilon$ the diffusion with generator
> $L_{\varepsilon,V}$ and stationary law $\mu_{\varepsilon,V}$. Let $s_1,\dots,s_6$ be the binary
> ground states, $K$ the constant \eqref{eq:K}, and $g_{e,V}$ the conductance \eqref{eq:conductances}
> of the arc $e$; at $V=0$ all thirty equal $g=\sqrt{30}\,\pi^4/96$.
>
> 1. *Selection.* $Z_{\varepsilon,V}\sim K\varepsilon^{7/2}\sum_i e^{-V(s_i)}$, the laws
>    $\mu_{\varepsilon,V}$ converge weakly to $\sum_i\pi_i\delta_{s_i}$ with
>    $\pi_i\propto e^{-V(s_i)}$, and $U/\varepsilon$ converges in law to $\operatorname{Gamma}(7/2,1)$.
> 2. *Switching.* Let $N_1,\dots,N_6$ be pairwise disjoint closed neighbourhoods of
>    $s_1,\dots,s_6$, and let $\iota=i$ on $N_i$ and $0$ elsewhere. If
>    $X^\varepsilon_0\sim\mu_{\varepsilon,V}$, the finite-dimensional distributions of
>    $t\mapsto\iota(X^\varepsilon_{\varepsilon^{-3/2}t})$ converge as $\varepsilon\downarrow0$ to
>    those of the stationary Markov chain on $\{1,\dots,6\}$ with generator
>    $(Qa)_i=\bigl(Ke^{-V(s_i)}\bigr)^{-1}\sum_{e=ij}g_{e,V}(a_j-a_i)$, the sum over the ten arcs
>    at $s_i$. If $X^\varepsilon_0\sim\mu_{\varepsilon,V}(\,\cdot\mid N_i)$, the limit is that chain
>    started at $i$. At $V=0$ each pair of states exchanges at rate $2g/K$.
> 3. *Hitting time.* For the closed balls $A_i^\delta$, the capacitary law $\nu$ on
>    $\partial A_i^\delta$, and $\tau$ the hitting time of $\bigcup_{j\ne i}A_j^\delta$,
>    $\lim_{\delta\downarrow0}\lim_{\varepsilon\downarrow0}\varepsilon^{3/2}\,\mathbb E_\nu\tau
>    =Ke^{-V(s_i)}/\sum_{e\ni i}g_{e,V}$, equal to $K/(10g)$ at $V=0$.

Follow it with one sentence of scope: no path-space convergence, no deterministic start, no rate
in ε, and no exclusion of higher-energy local minima.

Caution on item 2. The paper proves the limit for the cylinders $\widetilde A_i^\delta$. The
form for arbitrary disjoint closed neighbourhoods rests on the vanishing-mass comparison given in
one sentence for the simulation's overlap sets (490). I have not checked that step beyond that
sentence: promote it to a lemma and verify it, or state item 2 for the cylinders at every fixed
δ ∈ (0, δ₀].

## 4. Decisions D2–D4

**D2: keep six oscillators** (statements in main text, both proofs in Appendix B). The integer
test ℓ = √(n−1) explains in one line why six and ten differ, the Arrhenius law gives ε^{−3/2} its
meaning, and v0.2.0 opened with "Two landscapes, one question". Mark its different trust base
(Michel's theorem, exact symbolic computation) in one clause.

**D3: state the arc Hessian for ten oscillators only**, as a lemma keeping the label `thm:bridge`:
k = 3, h = 8/9, the eigenvalues at 115–118 and \eqref{eq:weight}. The proof is the block
computation at 111, which gets no shorter at n = 10; add one sentence that the same lines hold
for every conference matrix, citing the cut-spectra paper. Remove \eqref{eq:wgeneral},
\eqref{eq:opticalresistance}, the vocabulary paragraph (96) and the section title. Keep the
key-idea sentence that one cut spectrum sets both restoring rates and resistance.

**D4: the companion as scoped is not coherent under (A).** Its announced core, "the general
principle in full", will already be published and proved here. The residue is one example, one
unproved remark (d = 2), one computation at order 26, and a literature account: not a paper.

- This paper should not wait on, or cite, a companion.
- Method literature: keep the comparisons that carry the novelty claim (Moessner–Chalker
  counting, Holmes-Cerfon, Hsu, Lee–Seo, Landim–Lee–Seo, the Kramers–Smoluchowski line) in one
  short related-work section after step 7. Verifiers judge novelty in this paper.
- `prop:three-torus`: keep as the closing example of Appendix A. It is the only other instance
  of the general theorem and shows the hypotheses are not tailored to one case.
- A later paper needs a new theorem. There are two candidates, for two audiences: (i) analysis:
  the marginal case d = 2 and stratified minimum sets, with the non-coercive Laplace lemmas as
  the tool; (ii) conference matrices: order 26 and its strata, which belongs with the
  cut-spectra series. Reduce the order-26 remark here to one open-problem sentence.

## 5. Is the main-text target realistic?

Yes, with a little slack. Estimates in words, counted as the plan counts them:

| Block                                                          | Now   | Target |
|----------------------------------------------------------------|-------|--------|
| Introduction (model, Main Theorem, key idea, strategy, figure) | 2,250 | 1,150  |
| Ground-state graph, proof, order-parameter paragraph           | 750   | 700    |
| Arc Hessian at n = 10                                          | 550   | 300    |
| Junction, comparison lemma, mass theorem, hypothesis lemma     | 1,050 | 900    |
| Capacity theorem with proof (balls)                            | 850   | 600    |
| Time, chain, local mixing, valley start, simulation            | 2,400 | 1,000  |
| General theorem: merged statement, the count, d = 2            | 1,650 | 500    |
| Six oscillators, statements only                               | 1,000 | 350    |
| Related work and open problems                                 | 1,250 | 750    |

Total about 6,250. Conditions: the proofs of `thm:general`, `cor:conditioned-start` and
`prop:six-arrhenius`, and `prop:three-torus`, go to appendices; related work is cut to a third;
the simulation paragraph is halved. The paper does not shrink: the appendices grow by what the
main text loses. The plan should say so.

Keep in the main text the proofs of `thm:graph`, `thm:mass`, `thm:cap` and `thm:time`: they are
short and v0.2.0 carried them.
