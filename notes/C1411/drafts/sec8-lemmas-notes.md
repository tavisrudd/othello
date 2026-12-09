# C1411 draft notes: lemmas for Section 8 of conference-noise-metastability

Companion to `sec8-lemmas.tex` (same directory). Source read: `papers/conference-noise-metastability/body.tex`,
labels `sec:junction`, `lem:comparison`, `thm:mass`, `thm:cap`, `thm:general`, `sec:poincare`, `thm:poincare`,
`thm:markov`. Nothing was built or compiled; the fragment was only checked statically (balanced
environments and delimiters, no duplicate labels, external references exist in `body.tex`).

## Verdict in one paragraph

No step of Section 8 is false. Every sketched step is now a lemma with a proof, with one stated
dependency left as in the manuscript (Theorem `thm:cap` for the sheared cylinders, see "Open
dependencies"). Four passages of the current text need a correction of statement or citation
rather than of mathematics; they are listed under "Corrections to the current text". No exponent
in Section 8 was found inconsistent.

## What each lemma closes

| Lemma (label)       | Referee item        | Content                                                                                                              |
|---------------------|---------------------|----------------------------------------------------------------------------------------------------------------------|
| `lem:neumann`       | A(iii)              | Neumann Poincaré inequality under Ric + Hess W ≥ ϱ on a domain with smooth boundary and II ≥ 0; proof by the integrated weighted Bochner identity. Covers Euclidean balls and spherical caps of radius < π/2. |
| `eq:s8-hs`          | A(iii)              | Holley–Stroock in the only form used (two-sided density bound multiplies the Poincaré constant by b/a).              |
| `eq:s8-hardy`       | A(iii)              | Muckenhoupt's Hardy inequality in the form used (constant 4 B_H, anchor at the left endpoint).                       |
| `lem:cap-geometry`  | A(i)                | Spherical Hessian of U_eff(r·) between c_2 r^4 and κ r^4 on the caps, including the O(\|x\|^5) remainder of hypothesis (b); two-sided bound U_eff(rω) ≍ r^4 θ^2; radial derivative bounds inside and outside the caps. |
| `lem:cap-measure`   | A(ii)               | Cap Poincaré constant ε/(c_2 r^4); cap mass ≍ (ε/r^4)^{(d-1)/2}; fourth moment of θ ≤ κ (ε/r^4)^2; hence Var(∂_r log μ_{r,k}) ≤ κ/r^2. |
| `lem:fibre`         | A(v), Step 1        | Fibre Poincaré, fibre partition function ζ_ε ≍ ε^{f/2}, gradient bound for the fibre average, and the reduction inequality `eq:s8-reduction` that shows exactly where ε ≤ δ^2 enters. |
| `lem:core`          | Step 2 core         | Core Poincaré constant κ ε^{1/2}, without Payne–Weinberger (Gaussian reference weight plus `eq:s8-hs`).              |
| `lem:horn`          | A(ii), Step 2 horn  | ρ_k ≍ ε^{(d-1)/2} r^{-(d-1)}; derivative bound (the manuscript's `eq:horn-deriv`); horn Poincaré constant κ δ^2 for d > 2. |
| `lem:exterior`      | A(iv)               | Exterior-ray anchoring written out with explicit constants: Hardy on each ray anchored at t ∈ [r_0, 2r_0], averaged over t against the ray weight. |
| proof of `thm:poincare` | A(v), A(vi)     | Assembly; replaces Step 3 gluing by a direct estimate about the core mean; lists the three uses of ε ≤ c_0 δ^4; records `eq:s8-Z`. |
| `lem:slice`         | B, A(vi)            | Fixes the conditional measures defining f̄_e (true conditional law of μ_{ε,V} on the slice: fibre average against μ_x, then cap average against the ω-marginal λ_r ∝ e^{-U_eff/ε} ζ_ε dω). Weight ρ_e ≍ ε^4 r^{-3}, energy bound, Hölder bound, collar bound, all δ-uniform. |
| `lem:tube-limit`    | B                   | Explicit subsequence and weak H^1 limits F_e on all cylinders and all thirty arcs; energy bound for F_e.             |
| `lem:trace`         | B                   | lim f̄_e(δ) = F_e(δ) along the subsequence.                                                                           |
| `lem:profile`       | C                   | φ̃_η built from the one-dimensional harmonic profile; Dirichlet identity; limit of the pairing; where optimality is used. |
| Block 4             | B, C                | Replacement for the middle of the proof of `thm:markov` in terms of the lemmas.                                      |

### How the trace lemma avoids the curved sphere and the shear

The manuscript's sentence invokes a trace embedding on {s = δ} and notes that the sphere \|x\| = δ is
at s = δ + O(ε R^2/δ). Two further effects are present at the same scale and are not mentioned: the
fibre coordinate Y = y − y(x) differs from the tube coordinate y by y(sω_e + ξ), which is O(\|ξ\|) =
O(√ε) on the tube, i.e. a non-vanishing linear shear in rescaled variables; and the cap/ball
truncations differ from the tube truncation. `lem:trace` sidesteps all of this. By the coarea
identity `eq:s8-coarea`, the ρ_e-weighted mean of f̄_e over a radial interval [δ − ϑ, δ] is a ratio
of two volume integrals over the horn region H_J. Volume integrals are chart-independent, so only
the set H_J has to be compared with a straight tube piece: inside the tube of radius √ε R they
differ by two slabs of s-width ε R^2/δ (curvature), and outside the tube the Gaussian tail is
uniform in ε (from U ≥ c_δ(θ^2 + \|Y\|^2), which uses `lem:cap-geometry`(ii) and (J3)). The interval is
then removed by the uniform Hölder bound `eq:s8-holder` for f̄_e and continuity of F_e. No trace
theorem and no pointwise Laplace asymptotics of ρ_e(δ) are needed. The L^∞ bound is used for the
tails; the energy bound is used for the Hölder bound and for compactness.

## Corrections to the current text

1. **Citation for the Bakry–Émery steps (Step 1 and the horn step).** `\cite{bakryemery}` treats
   diffusions without boundary. Both uses are on domains with boundary (the ball B^f_{δ_f}; the cap
   C_k with Neumann condition). The statement actually needed is `lem:neumann`. The result is true
   and classical; the manuscript should state it as in `lem:neumann` (proof included, so no new
   bibliography entry is strictly required). Also "since Ric_{S^{d-1}} ≥ 0" is correct but the proof
   additionally needs II ≥ 0 on ∂C_k, which is what "geodesically convex ball of radius α < π/2"
   provides.

2. **Hidden use of ε ≤ Cδ^2 in Step 1.** "By the law of total variance and Holley–Stroock it
   suffices to prove (`eq:poincare-eff`)" is correct only together with ε ≤ Cδ^2: the fibre variance
   contributes (2ε/c_1)∫\|∇_Y f\|^2, with no factor δ^2, and must be absorbed into Cδ^2∫\|∇f\|^2. See
   `eq:s8-reduction` and the paragraph after `lem:fibre`. It follows from ε ≤ c_0 δ^4, δ ≤ δ_0 ≤ 1.
   Step 1 also needs ε ≤ ε_1 (junction data only) for log-concavity with V present and for the
   Gaussian normalization on the truncated ball; "for small ε" in the manuscript should be tied to
   c_0 δ_0^4 ≤ ε_1.

3. **Step 3 gluing constant.** The overlap inequality is stated with constant (1 + 2/γ). The
   indicated Cauchy–Schwarz argument gives (2 + 4/γ) by my derivation; I did not find a proof of
   (1 + 2/γ) and did not find a counterexample. Harmless for the theorem. The replacement proof
   does not use this inequality: it estimates all pieces about the core mean (Step 2 of the new
   proof), which also removes the induction over horns.

4. **Exterior estimate, normalization.** The manuscript's bound has "plus C Var_{ν̃|Ω_0}(g)"; with
   the unnormalized integral on the left this term must carry the mass ν̃(Ω_0) (it is
   C∫_{Ω_0}\|g − m_{Ω_0}\|^2 dν̃). `eq:s8-ext` states it with the integral. Also the anchored estimate
   controls the part of Ω_ext with r ≥ 2r_0; the part with r ∈ [r_0, 2r_0] lies in the core.

5. **Definition of f̄_e.** "Iterated conditional expectation ... first over Y, then over ω" does
   not say which measure on ω. With ρ_e ≍ ε^4 r^{-3} the intended one is the true ω-marginal
   λ_r ∝ e^{-U_eff(rω)/ε} ζ_ε(rω) dω, not μ_{r,e} ∝ e^{-U_eff(rω)/ε} dω of `thm:poincare`. Then
   "`eq:horn-deriv` applied to that average" is not literally applicable: the score acquires the
   extra term ∂_r log ζ_ε(rω), bounded by κ (`lem:fibre`(iii)), and the cap Poincaré constant
   acquires the factor κ_1 by Holley–Stroock. `lem:slice`(ii) does this. The conclusion
   ∫\|f̄_e'\|^2 ρ_e ≤ Cε^{-1} D(f) is as in the manuscript.

6. **Test function φ̃_η.** The manuscript takes "the smooth tube test function from Theorem
   `thm:cap`". For a smooth near-optimal profile the limit of the pairing is not exactly
   g_{e,δ,V}(b_j − b_i)(F_e(L−δ) − F_e(δ)); the displayed limit needs the flux w_e e^{-V} φ' to be
   constant on the transition interval. The fix is to take the Lipschitz harmonic profile
   `eq:s8-profile` (kinks at δ+η and L−δ−η are admissible in H^1). Then the pairing limit is exact
   for each η (`lem:profile`(iii)).

7. **Dirichlet-principle identity.** D(φ_ε − φ̃_η) = D(φ̃_η) − D(φ_ε) holds as written. It needs
   φ_ε to be the minimizer and φ̃_η merely admissible (Euler–Lagrange: D(φ_ε, φ̃_η − φ_ε) = 0). The
   manuscript should define φ_ε as the minimizer of D among H^1 functions equal to b_i a.e. on each
   cylinder (this is the harmonic extension). Optimality of the one-dimensional profile is not used
   in the identity; it is used twice elsewhere: (a) so that ε^{-5}[D(φ̃_η) − D(φ_ε)] →
   Σ(g_{e,δ+η,V} − g_{e,δ,V})(b_i − b_j)^2 → 0 as η ↓ 0, and (b) to evaluate the pairing limit as in
   item 6.

8. **Minor.** The limit ⟨f, φ_ε⟩ → Z_0^{-1} Σ m̃_i a_i b_i does not need `eq:val-var`; it follows
   from φ_ε = b_i on the cylinder, the definition of a_i^{ε,δ}, Theorem `thm:mass`, and the L^∞
   bounds. `eq:val-var` is needed for the collar step and for the final L^2 statement.

## Open dependencies and gaps

1. **`thm:cap` for the sheared cylinders (not re-proved).** `lem:profile`(ii) uses
   ε^{-5} D(φ_ε) → Σ g_{e,δ,V}(b_i − b_j)^2 with Ã_i^δ in place of A_i^δ, which the manuscript
   asserts in the paragraph before `thm:poincare` ("hold verbatim"). I checked that the lower-bound
   argument adapts (a tube point with s ≤ δ − εR^2/δ and \|ŷ\| < R lies in Ã_i^δ for small ε by
   `eq:s8-charts`, so the weak limit equals b_i for s < δ), but did not write it as a lemma. The
   referee did not ask for it; if wanted it is a five-line remark using `eq:s8-charts`.
2. **Generality.** Blocks 1–2 (`thm:poincare`) are written for general d > 2 and f under the
   hypotheses of `thm:general`. Block 3 (`lem:slice`–`lem:profile`) is written for order ten
   (d = 4, f = 5, tube dimension 8), as `thm:markov` is. For general (d, f, N): ρ_e ≍
   ε^{(N-1)/2} r^{-(d-1)}; Hölder bound κ r^{d-1}(r − r') ε^{-(N+1)/2} D; horn bound κ δ^d
   (so \|F_e(δ) − a_i\| ≤ κ δ^{d/2}); collar bound κ R_0^d ε^{d/4}; scalings ε^{-(N-1)/2} in
   `eq:s8-ratio`. These agree with the substitutions listed after `thm:markov`.
3. **Density arguments.** Derivative formulas are proved for smooth functions and extended to H^1
   by density at fixed ε (all weights bounded above and below on the compact domains). Stated in
   `lem:fibre`(iv), `lem:horn`, `lem:slice`, `lem:exterior`; not expanded further.
4. **Regularity in `lem:neumann`.** Uses smoothness of the first Neumann eigenfunction up to the
   boundary (smooth boundary, smooth weight) and compactness of H^1 ⊂ L^2. Standard; no citation
   given in the fragment.

## δ-uniformity (referee item A(vi))

Convention in the fragment: κ depends only on the junction data and on (δ_0, α, c_2, c_3, R_0),
never on ε, δ. Order of choice: δ_f, c_1 (Section 8 opening) → δ_0, α, c_2, c_3
(`lem:cap-geometry`) → R_0 with R_0^4 ≥ 2(d+2)/c_3 (`lem:exterior`) → ε_1 (`lem:fibre`) →
c_0 = min((4R_0)^{-4}, ε_1, 1). Constants later used in `thm:markov`, all of type κ:
the Poincaré constant in `eq:poincare`; Z_i^{ε,δ} ≍ ε^{7/2} (`eq:s8-Z`), hence the constant in
`eq:val-var`; ρ_e ≍ ε^4 r^{-3}; the slice derivative constant; the collar fraction
(∫_{r_0}^{2r_0} ρ_e ≥ κ^{-1} R_0^{-2} ε^{7/2}); the horn bound \|f̄_e(δ) − f̄_e(r_0)\|^2 ≤ κ δ^4 Λ_D.
Constants that do depend on δ occur only inside `lem:trace` and `lem:profile` (written κ_δ, c_δ,
τ_δ(R), κ_{δ,R}, κ_{δ,η}) and disappear in limits taken at fixed δ.

The three uses of ε ≤ c_0 δ^4 in `thm:poincare`: 4r_0 ≤ δ (collars inside the ball); ε ≤ δ^2
(fibre term); ε^{1/2} ≤ δ^2 (core and exterior constants κ ε^{1/2} absorbed into κ δ^2). Only the
last needs the fourth power.

## Classical inputs, with the statement believed and citation status

1. **Weighted Bochner identity** ½ L_W\|∇φ\|^2 = \|Hess φ\|^2 + ⟨∇φ, ∇L_W φ⟩ + (Ric + Hess W)(∇φ, ∇φ),
   L_W = Δ − ⟨∇W, ∇·⟩. This is the Γ_2 computation of `\cite{bakryemery}`. Already cited.
2. **Integrated form with boundary (Reilly-type identity)** for ∂_ν φ = 0:
   ∫(L_W φ)^2 e^{-W} = ∫[\|Hess φ\|^2 + (Ric + Hess W)(∇φ,∇φ)] e^{-W} + ∫_{∂Ω} II(∇φ,∇φ) e^{-W}.
   Derived in the proof of `lem:neumann`. Possible references — **citation to verify**: R. C. Reilly,
   "Applications of the Hessian operator in a Riemannian manifold", Indiana Univ. Math. J. 26
   (1977); for the weighted Poincaré/Brascamp–Lieb consequence with II ≥ 0 and Neumann condition,
   A. V. Kolesnikov and E. Milman, "Brascamp–Lieb-type inequalities on weighted Riemannian
   manifolds with boundary", J. Geom. Anal. 27 (2017); for the unweighted eigenvalue bound with
   convex boundary, J. F. Escobar, Comm. Pure Appl. Math. 43 (1990). Theorem numbers not checked.
3. **Holley–Stroock** `\cite{holleystroock}`: used only as `eq:s8-hs`, proved in one line
   (Var ≤ second moment about the other mean; compare densities). Already cited.
4. **Muckenhoupt** `\cite{muckenhoupt}`, Theorem 1 with p = 2: for weights 𝖴, 𝖵,
   ‖𝖴 ∫_a^r φ'‖_2 ≤ C‖𝖵 φ'‖_2 with B ≤ C ≤ 2B, B^2 = sup_r (∫_r^b 𝖴^2)(∫_a^r 𝖵^{-2}). With
   ρ_1 = 𝖴^2, ρ_2 = 𝖵^2 this is `eq:s8-hardy` with constant 4 B_H, B_H = B^2. Already cited;
   **verify the constant p^{1/p} p'^{1/p'} = 2 at p = 2 and the finite-interval form** against the source.
5. **Lipschitz extension** (McShane–Whitney: a real Lipschitz function on a subset of a metric space
   extends with the same constant). Used in `lem:profile` to extend φ̃_η off the tubes. Named in
   the notes only; the fragment says "extend it to the torus with the same Lipschitz constant".
   **Citation to verify** if one is wanted: E. J. McShane, Bull. Amer. Math. Soc. 40 (1934).
6. **Payne–Weinberger** is *not* used (the core uses a Gaussian reference weight and `lem:neumann`).

## Insertion points in body.tex

- **Block 1** (standing conventions, `lem:neumann` through `lem:exterior`): after the paragraph
  that defines Ã_i^δ, μ_i^{ε,δ}, Z_i^{ε,δ} (currently ending "...and Z_i^{ε,δ} = ∫_{Ã_i^δ} e^{-U/ε-V} dvol.")
  and before `\begin{theorem}[Local Poincaré inequality at a quartic junction]`. The lemmas refer
  to `thm:general` hypotheses only, so they may precede the theorem statement. Alternative: move
  them to an appendix and keep the present proof as a proof outline citing them.
- **Block 2** (proof of `thm:poincare` and the uniformity paragraph with `eq:s8-Z`): replaces the
  current proof of `thm:poincare` in full. It redefines the label `eq:poincare-eff` (the current
  proof's display of that label disappears with the old proof). The label `eq:horn-deriv` also
  disappears; the proof of `thm:markov` cites it twice, and both citations are inside the passage
  that Block 4 replaces. If the old proof is kept instead, drop the `\label{eq:poincare-eff}` in
  Block 2.
- **Block 3** (`lem:slice`, chart relation `eq:s8-charts`, `lem:tube-limit`, `lem:trace`,
  `lem:profile`): after the definition of Q (`eq:chain`, "acting on ℝ^6 with invariant
  distribution π.") and before `\begin{theorem}[Resolvent and finite-dimensional Markov-chain convergence]`.
- **Block 4**: inside the proof of `thm:markov`, replaces the passage from
  "Let a_i^{ε,δ} = ∫ ..." through "...and likewise \|F_e(L−δ) − a_j^{(δ)}\| ≤ Cδ^2." The opening
  (L^∞ bound, energy bound, `eq:val-var`) and everything from "Every limit point a^{(δ)}
  therefore satisfies" onward are unchanged.
- **Before pasting**: add the formal-annotation macros (`\coverage`, `\uses`, `\imports`) to the
  new lemmas per `notes/formal-annotation-conventions.md`; the fragment has none.

## Notation introduced

κ (generic constant, dependence fixed in the standing conventions), κ_1, ε_1, c_3 (the
manuscript's c_α'), Ξ = U_eff − q (the manuscript's local "R"), Φ (fibre excess), Ṽ, ψ̃,
ζ_ε (fibre partition function), ν_ε (unnormalized effective measure), θ_k, β = r^4/ε, ϱ
(curvature lower bound in `lem:neumann`), 𝖾 (Euler derivative), u (test function on B^d_δ, the
manuscript's "g"), ψ (test function on the cylinder, the manuscript's "f"), χ, w_ω (ray potential
and weight), K_k (collars), Σ_{r,e}, μ^Σ_{r,e}, λ_r, H_J, G_J, 𝖳_R^ε, ϖ_n, ϖ_0, Λ_∞, Λ_D,
F_n, τ_δ(R), ϑ, φ_{e,η} (written `\varphi_{e,\eta}`), ϱ_𝖳, 𝖲, 𝖳_e, u_𝖲, c_𝖳, γ_η(b).
None of g, R, R_0, M, Q, h, C is newly introduced; R_0 and R keep the manuscript's meanings
(core scale; cylinder radius). The interval in `lem:trace` is called J, which is also the all-ones
matrix in Section 2; rename if that matters. The manuscript's c_α (lower bound on U_eff outside
the caps) is not needed.
