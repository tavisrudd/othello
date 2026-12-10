# Check: Theorem `thm:general-cap` and `lem:tube-limit` (conference-noise-metastability)

Scope: `papers/conference-noise-metastability/body.tex` (working tree, 2026-12-10): paragraph
"Arcs and tubes" (l.855), `lem:tube-limit` (l.973), `thm:general-cap` (l.998), and the citing
places `thm:cap` (l.214), Step 4 of `thm:general` (l.324), `lem:general-cyl`(i),(iii) (l.863),
`lem:profile` (l.1096); radius delta_1 in `thm:general` (l.297), Section 4 (l.197), (R3) (l.564).
Read-only check; nothing in the paper was edited.

## What was verified (no defect)

1. **Arcs and tubes.** Near an interior point p of an arc, U, grad U vanish on e and H_perp > 0,
   so U >= c|y_perp|^2 and M = e near p; D^2U(p) = diag(0, H_perp) has a 1-dimensional kernel,
   and d > 2, so p is not a vertex. A second arc e' through p is interior at p (p is not a
   vertex), coincides with e near p, hence lies on the same geodesic; it cannot end strictly
   inside e (its endpoint would be a vertex interior to e), and at an endpoint of e it must end
   (that vertex cannot be interior to e'). So e' = e as point sets. Disjointness of the S_e,
   embedding and U >= c|y_perp|^2 on a common rho-tube follow by compactness. Correct.
2. **lem:tube-limit.** Disjoint cylinders give the summed energy bound; the Taylor estimate is
   O(sqrt(eps) R^3) with a global third-derivative bound; uniform convergence of the weight plus
   a positive lower bound gives H^1 bounds and grad_Y F_n -> 0. Lower semicontinuity with a
   varying weight is valid: the error term is ||varpi_n - varpi_0||_inf times a bounded L^2
   norm, and the fixed-weight functional is convex and continuous, hence weakly lsc. Summing
   uses sum_e liminf <= liminf sum_e. Monotone R -> infinity is fine since the bound is
   R-independent. Correct.
3. **Upper bound.** Order of choice eta -> r(eta, P) -> rho_T <= min(r, rho of the paragraph) ->
   u_S -> eps -> 0 -> eta -> 0 is consistent. The separation claims hold: e([delta+eta/2,
   L-delta/2]) is compact and, by (P1) and "distinct arcs meet only at endpoints", disjoint from
   the closed set P_i; a point of T_e within r of P_i would put e(s) within 2r < 3r of P_i.
   Values agree on overlaps (T_e cap N_i lies in s < delta+eta/2, where phi = a_i). The
   cross-piece Lipschitz argument is right (different values only on compact sets at positive
   distance). McShane extension plus truncation keeps the values on S. M is in int S, so
   U >= u_S > 0 off S. Energy scaling eps^{-(N+1)/2} * eps * eps^{(N-1)/2} = 1; domination by
   e^{sup|V|} e^{-c_T |Y|^2}; the identity int w e^{-V} phi'^2 = g_{e,delta+eta}(a_i-a_j)^2 checks.
   The upper bound uses only (P1), closedness and disjointness, which agrees with the remark at l.1005.
4. **Lower bound.** Near-minimizers truncated; bounded scaled energy; eps_n realizes the
   liminf, so the subsequence liminf equals it. (P2) first clause at eta < delta/2 gives
   F_n = a_i a.e. on (delta/2, delta-eta) x B_R once sqrt(eps_n) R <= rho; the weak limit of a
   constant is that constant, and continuity extends it to the closed interval. Cauchy-Schwarz on
   [delta-eta, L-delta+eta] (contained in [delta/2, L-delta/2]) gives g_{e,delta-eta}(a_i-a_j)^2;
   g_{e,delta'} is continuous in delta' since 1/w_e is bounded. Correct.
5. **Citing places.** thm:cap: Section 4's delta_1 < (1/4) vertex distance <= (1/4) arc length,
   and eq:weight equals (2 pi)^{(N-1)/2}/sqrt(det H_perp) at N = 9. general-cyl(i): the computation
   (delta-eta)^2 + eta^2 <= delta^2 and |Y| <= 2 rho <= delta_f checks; (iii) applies via
   delta <= delta_0 <= delta_1. lem:profile: same eta range (0, delta/4); (ii) uses
   eq:general-cap-upper and general-cyl(iii); gamma_eta >= 0 because g_{e,delta+eta} >= g_{e,delta};
   (iii) has the same complement-of-S bound and the same Y-tail bound, and the overlap of N_k and
   T_e causes no double count because grad phi = 0 there. (R3) is consistent with both delta_1s.
6. **Circularity.** None. thm:general-cap uses only the hypotheses of thm:general, the arcs
   paragraph (first paragraph only; it does not need Step 1 of thm:general) and lem:tube-limit.
   thm:cap, Step 4 of thm:general, general-cyl(iii) and lem:profile all sit downstream.
   general-cyl uses thm:general's Steps 1-3, which do not use Step 4.

## Issues

### M1 (minor gap, statement of thm:general and Section 4): no injectivity-radius condition on delta_1

- *Location:* thm:general l.297 (delta_1), Section 4 l.197/l.202 (balls are plateau sets), Step 4
  l.324 ("uses only that the torus is flat and that the arcs are straight within 2 delta_1").
- *What is wrong:* the ball argument uses that a point at chart coordinates (s, y) lies at ambient
  distance (s^2+|y|^2)^{1/2} from the vertex. That holds only below the injectivity radius, and
  delta_1 is not required to be below it. ((R2) imposes 3 delta_0 < inj radius, but only for delta_0.)
  The phrase "M within 2 delta_1 is the union of the straight segments of the incident arcs" does
  not exclude a later pass of an incident arc through the ball.
- *Failing step:* take a flat torus with a short period ell in direction e_1 and an arc leaving i in
  direction omega at a small angle theta to e_1. At s = k ell cos(theta) the arc passes at ambient
  distance k ell sin(theta) from i. With ell = delta/2, k = 3 and theta small, this point has
  s > delta but lies at distance < delta from i. It is a point of an incident arc, so it satisfies
  the literal straightness hypothesis. A_i^delta cap M is then not the star, so (P1) fails for the balls.
  thm:general-cap itself (arbitrary plateau sets) is unaffected. Only the claim that the default
  plateau sets A_i^delta are plateau sets is affected. The cylinders are also unaffected, because
  they sit inside delta_0 and (R2) applies there.
- *Fix:* add "2 delta_1 is less than the injectivity radius" to the delta_1 conditions of
  thm:general and of Section 4, or state the straightness as "M cap B(i, 2 delta_1) is the union of
  the radial segments of length 2 delta_1 of the incident arcs". For ten oscillators, state or check
  that the Section 4 delta_1 meets the condition.

### M2 (exposition, Section 4 l.202): "(P2) with rho^2 = eta delta" covers only part of (P2)

- The distance formula gives the first clause and the second clause for the arc's own two endpoint
  balls near the vertices. It does not show that the far part of the arc, or other vertices' balls,
  stay away. That follows from (P1) plus compactness: the segment [delta+eta, L-delta-eta] is
  compact and disjoint from the closed balls. The same compactness argument is the one used in
  general-cyl(i). *Fix:* add one clause. Also note that the second clause of (P2) is used by
  none of the checked results, because it follows from (P1) and closedness by compactness. It could be
  dropped from the definition, or kept and labelled as redundant.

### M3 (nit, l.212): reason for finiteness/positivity of the conductances

- "Both are finite and positive because 1/w_e vanishes cubically at the endpoints." Positivity of g
  needs the resistance integral to be finite, which follows from boundedness of 1/w_e. Finiteness of
  g needs the integral to be positive, which follows from 1/w_e > 0 inside. Cubic vanishing is not
  the reason. Step 4 of thm:general (l.324) states this correctly. *Fix:* copy that wording.

### M4 (nit): unstated routine points

- l.1018 "Lipschitz on each compact piece": for T_e, that s is Lipschitz in the *ambient* metric
  follows from the chart being a local isometry that is injective on the compact tube (locally
  1-Lipschitz, plus boundedness at separated pairs). Half a sentence would cover it.
- l.989 kappa_delta: the Taylor constant is sup|D^3 U|/6 and does not depend on delta.
- l.1005 "The junction hypotheses enter only through the paragraph on arcs and tubes": they also
  enter through delta_1 <= L_e/4, which keeps [delta+eta, L-delta-eta] nonempty. This is harmless.

## Verdict

**Correct with minor gaps.** thm:general-cap and lem:tube-limit are correct as stated for
arbitrary plateau sets. The order of choices, admissibility and Lipschitz property of the test
function, the overlap claims, the recovery of F_e = a_i near the ends from (P2), the summed lower
semicontinuity and the argument that distinct arcs meet only at endpoints all hold. No circular
dependency was found. The only substantive gap is M1: the delta_1 of thm:general (and of
Section 4) needs an injectivity-radius clause for the balls A_i^delta to be plateau sets. It does
not touch the cylinder-based results.

## Disposition (2026-12-10)

- Finding 1 (δ₁ vs injectivity radius): fixed. Both δ₁ (Section 4 and `thm:general`) now require
  δ₁ < half the injectivity radius; `thm:general` claim row re-reviewed, digest refreshed.
- Finding 2 (l.202, (P2) for the balls): fixed with the compactness clause for the second clause.
  Redundancy of (P2)'s second clause noted, not changed (definition kept stable; the new proof says
  (P2) is used only in the lower bound).
- Nit l.212 (finiteness/positivity of conductances): fixed. Other nits (Lipschitz of s on T_e,
  κ_δ independent of δ): left as is.
