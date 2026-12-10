# Merge check: `thm:general` (items 1-4) in conference-noise-metastability

Scope: papers/conference-noise-metastability/body.tex against the pre-merge copy
(scratchpad body.before-merge.tex). Read-only review; nothing edited.

## Verdict

**Correct with minor issues.** The merged statement is a faithful superset of the old
`thm:general`, `thm:general-markov` (i)-(iii) and `cor:conditioned-start`; no hypothesis is lost
or weakened. The proof is complete and the step renumbering (old Markov Steps 1-8 to 9-13 plus
14) is consistent, apart from two leftover "This is (i)/(iii)" tags and one "part (iii)" in
Section 7. `lem:ten-check` covers every hypothesis and m_i = K is correct. There is no logical
circularity, but the merge creates two cycles in the `\uses` graph (labels only), which should be
broken or explained.

## Issues

### 1. Stale part labels (must fix)
- body.tex line 1182, end of Step 11: "This is (i)." It should say "This is
  \eqref{eq:general-resolvent} of item~3."
- line 1204, end of Step 13: "This is (iii)." It should say "This is the finite-dimensional
  statement of item~3."
- line 345 (Section 7, after the Kuwae-Shioya paragraph): "Together with part~(iii) this is the
  natural input...". "Part (iii)" no longer exists. It should say "Together with
  Theorem~\ref{thm:general}(3) (Theorem~\ref{thm:markov} for ten oscillators)".

### 2. Punctuation in item 3 of the statement (minor)
Line 384-386: the resolvent display ends with " ." and the text continues "and, for every
$t\ge0$,". The fix is to replace the period with a comma (`=0 ,`), or to end the sentence and
write "Moreover, for every $t\ge0$,".

### 3. `\uses` cycles created by the merge (annotation-level, not logical)
- `thm:general` (statement `\uses{thm:time, thm:poincare}`, proof `\uses{... thm:poincare,
  lem:general-cyl ...}`) and `thm:poincare` (statement and proof `\uses{thm:general}`) now cite each
  other. Before the merge only `thm:general-markov` used `thm:poincare`, so the graph was acyclic.
- `thm:general` (proof) and `lem:general-cyl` (`\uses{thm:general}`; its (ii) uses item 1 through
  Steps 2-3, and its (iv) uses Step 4) now cite each other in the same way.
- The logic is acyclic. Steps 1-5 (items 1-2) use only the hypotheses, `thm:general-cap` and
  `lem:tube-limit`. `thm:poincare` needs from `thm:general` only its hypotheses and the Step 1
  comparison (through (R1)). `lem:general-cyl` needs only Steps 1-4. Steps 6-14 then use those
  lemmas.
- Fix, either way: (a) add one sentence at the head of "Items 3 and 4" or at the start of
  Appendix A: "Steps 1-5 use none of the results of this appendix except
  Theorem~\ref{thm:general-cap} and Lemma~\ref{lem:tube-limit}; Theorem~\ref{thm:poincare} and
  Lemma~\ref{lem:general-cyl} use only the hypotheses of Theorem~\ref{thm:general} and Steps 1-4,
  so the argument is not circular." Or (b) drop `thm:poincare` from the statement-level `\uses`
  of `thm:general` (it is cited only to name δ₀, which is fixed in "Choice of constants") and
  annotate the back-references as step-level. If a checker or graph renderer consumes `\uses`,
  run it to see whether it flags the cycles.

### 4. Forward reference to Step 1 inside Appendix A (minor; the forward direction is new)
(R1) at line 503 uses "the comparison $|U_{\rm eff}-q|\le\kappa|x|q$ in the proof of
Theorem~\ref{thm:general}". That proof now comes about 600 lines later in the same appendix. Step 1
in turn states the comparison "for $|x|\le\delta_0$", while δ₀ is chosen in (R1) using that
comparison. Both naming problems predate the merge.
Fix: in Step 1 state the comparison on $|x|\le r_1$ for some $r_1>0$ depending only on U, and in
(R1) require $2\delta_0\le r_1$. Say in (R1) that Step 1 uses only hypotheses (a) and (b).

### 5. Self-references in Steps 4 and 5 that now point inside the same appendix (cosmetic)
- Step 4 (line 1103): "Theorem~\ref{thm:general-cap} of Appendix~\ref{app:poincare}" and "as
  shown in Appendix~\ref{app:poincare}". These should be "Theorem~\ref{thm:general-cap} above" and
  "as shown in the paragraph on plateau sets".
- Step 5 cites the Green identity "as in Theorem~\ref{thm:time}" (a ten-oscillator theorem), but
  the proof's `\uses` and `\imports` carry no capacitary-identity import. Add
  `\imports{Bovier:capacitary-identity}` to the proof, matching `thm:time`.
- The proof's `\uses` lists `lem:comparison`, which is ten-oscillator specific; Step 1 proves only
  an "analogue" of it. This predates the merge. Consider dropping it.

### 6. `lem:ten-check`: correct and sufficient; wording points (minor)
Checked hypothesis by hypothesis:
- The flat compact torus is satisfied: T^10/S^1 with the horizontal metric is a flat 9-torus.
- The graph of embedded geodesic arcs, the incidence of every vertex (ten arcs each), and edges
  between distinct vertices are all satisfied, by `thm:graph`.
- H_⊥ > 0 holds by `thm:bridge`. That theorem is stated for one arc with 0<τ<π/2, so the
  remaining arcs need "by the S_6 symmetry of Section 2 and τ↦π−τ". Add that phrase.
- The kernel has dimension 4, the fast block is 6I_5 and f=5=N−d, from Section 4.
- (a) holds: the five lines carry the incident arcs as whole line germs (Section 4, after
  eq:quartic).
- (b) holds: U_eff = q + O(|x|^6), which is stronger than O(|x|^5), q ≥ 0, and the zero set is
  exactly the five lines.
- The δ₁ conditions hold. The arc-length bound follows from "arc length ≥ distance between
  endpoints". The injectivity-radius and straight-segment conditions match Section 5 verbatim.
- m_i = (2π)^{5/2} det(6I_5)^{-1/2} ∫e^{-q} = (π/3)^{5/2} ∫_{ker} e^{-q} dx = K by eq:K
  (first form). This is correct and consistent with thm:mass, where e^{-3|Z|^2} gives
  (π/3)^{5/2}.

Wording points:
- "The spherical Hessian of q at each null direction is 100I in u-coordinates" is loose. 100I is
  the Euclidean Hessian of Q at the unnormalized point (4,−1,−1,−1,−1) on the normal directions
  (`lem:comparison`). At the unit null direction of the x-sphere it is (5/9)I, consistent with the
  5/9 of Section 4. Only positive definiteness is needed, and that is preserved because the map
  x = Mu is conformal on {Σu=0} and the gradient vanishes at zeros. Suggested wording: "the
  Hessian of $\Q$ on the normal directions at $(4,-1,-1,-1,-1)$ is $100I$ (proof of
  Lemma~\ref{lem:comparison}); since $q$ and $\nabla q$ vanish there and $x=Mu$ is a similarity,
  the spherical Hessian is positive definite."
- U ≥ 0 and smoothness on the quotient are not stated in the proof. Cite eq:defect (U=ℓ‖P₋z‖² ≥ 0)
  and note that U is a trigonometric polynomial invariant under common rotation.

### 7. `thm:markov` and `thm:main` (OK)
- The `thm:markov` statement (resolvent, stationary finite-dimensional distributions, start from μ
  conditioned on one cylinder) is exactly item 3 plus the first sentence of item 4 at d=4,
  timescale ε^{-3/2}, with \tilde m_i = K e^{-V(s_i)}. The new proof (line 410-414) is complete
  given `lem:ten-check`. Its `\uses{thm:general, lem:ten-check}` is right.
- `thm:main` follows from what it cites. Item 3 at V=0 gives rate 2g/K (two arcs of conductance
  g, weight K), independence from δ (Q does not depend on δ), and record 0 having probability → 0
  (the limit law lives on the six states, for both starts). The eigenvalue −12g/K gives
  1/6 + 5/6·e^{-12gt/K}.

### 8. Section 8 prose (minor)
- "The hypotheses" paragraph: "If d varied, only the vertices with the largest d would carry mass
  in the limit" reads as an unproved claim. It is true, since the local Step 2 gives the vertex
  scale ε^{N/2−d/4}. Suggested wording: "If $d$ varied, the local computation of Step~2 would give
  vertex masses of different orders in $\varepsilon$, so only the vertices with the largest $d$
  would carry mass in the limit; we do not treat that case."
- The flatness and curvature sentence is correctly hedged ("which we do not treat").
- "Strategy of proof": the claims are accurate (items 1-2 from the normal form and the 1D resistor
  problem, items 3-4 additionally from `thm:poincare`, all proofs in Appendix A).
- The section intro says "An elementary instance with d=3 closes the section", but the d=2 and
  n=26 paragraph follows it. It also says "(see the remark after Theorem~\ref{thm:general})"; that
  remark is now three blocks later. Suggested wording: "the last paragraph of this section".

### 9. Material dropped with the old remarks (informational)
The following pre-merge remarks are gone:
- The general autocorrelation formula Σ_i π_i (e^{tQ})_{ii}.
- The paragraph explaining that the fixed-δ error is O(δ^{d/2}) and is then removed by comparing
  two values of δ. The O(δ^{d/2}) part survives in Section 7 prose and in Steps 9-11.
- The "part (iii) at t_1=0" lead-in.
- The ten-oscillator conditioned-start autocorrelation.

None of these was a theorem statement, so nothing proved was lost. The general autocorrelation
formula may be worth one line after the theorem.

### 10. Stale retired labels outside body.tex (foreign files; report only)
- lean/verification/claims.json, the `thm:main` row (line 29): its cautions still cite
  `cor:conditioned-start`.
- claim-ledger.md: line 21 (the `prop:three-torus` row) cites `thm:general-markov`, and line 24 is
  still a `cor:conditioned-start` row that cites `thm:general-markov`. Retire or redirect both to
  `thm:general`.

## Answers to the six questions (short)
1. The statement is faithful. No hypothesis was dropped. Every symbol is defined before use or has
   a pointer: Ã, ι_δ, m̃, π and Q point to Section 7 and item 1, δ₀ to `thm:poincare`, μ_i^{ε,δ}
   is defined inline in item 4, and ν_{A,B} points to `thm:time` (it is defined in the Section 6
   preamble). One small defect is the punctuation in issue 2.
2. The proof is complete. Leftovers are issues 1, 3, 4 and 5.
3. `lem:ten-check` is correct and sufficient, and m_i = K is confirmed. Wording points are in
   issue 6.
4. Yes for both: `thm:markov` matches its new proof, and `thm:main` still follows from the
   theorems it cites.
5. There is no logical circularity. There are two `\uses`-graph cycles (issue 3).
6. One aside reads as a claim (issue 8). Otherwise the prose claims only what is proved.
