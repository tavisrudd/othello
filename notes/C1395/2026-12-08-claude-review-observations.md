# C1395 second-reviewer observations (Claude Opus, independent of Fable)

Scope: `papers/conference-noise-metastability/main.tex` as of d9f31651a. Read-only review.
Line numbers refer to main.tex. Items checked by hand are marked (checked); items checked by
script are marked (script: path).

## Verified by hand (no defect)

- Exponents: N=9, d=4, f=5; vertex mass eps^{f/2+d/4}=eps^{7/2}; arc tube eps^4; Dirichlet
  eps*eps^4=eps^5; time eps^{-3/2}; Gamma(7/2) = 5 quadratic + 4 quartic modes (5/2+1). (checked)
- Thm bridge (l.74-86): diagonal l*I, 2x2 block eigenvalues, multiplicity count, det formula,
  order-ten h=8/9, k=3, sqrt det = 96 sqrt2 sin^3. (checked)
- Arc speed v=2 sqrt(|S||T|/n), L=2 sqrt15 pi/5; g^{-1}=16 sqrt30/(5 pi^4), g = sqrt30 pi^4/96. (checked)
- Quartic (l.104-113): M^T b = -u^2, (3I+J)^{-1}=(I-J/8)/3, 3||P_- b||^2 = (13p2^2-20p4)/8;
  normal Hessian 100I at (4,-1,-1,-1,-1). (checked)
- Polar formula for K (l.138), integrability near null directions. (checked)
- Thm time Green identity, Thm markov energy bound eps^{-5}D <= C, val-var exponent
  delta^2 eps^{1/2}, horn bound |F_e(delta)-a_i| <= C delta^2 (rho_e ~ eps^4 r^{-3}). (checked)
- Six-mode: a root of f(x)=x^4+2x^3+x^2-2x-1 (numerically), a^2+b^2=1, kappa ~ 0.0308782
  reproduced, dodecahedron Laplacian smallest root 3-sqrt5, restricted energy on psi=+-pi/2 is
  2(sin phi+1)^2-5, minima (1,3,5,-3,-1,1)pi/6. Saddle-connection argument on the invariant
  2-torus is rigorous (tangent vectors orthogonal to 1, so restricted flow is a gradient flow). (checked)

## Gaps (proof / exposition)

1. Thm markov (l.387): "Trotter-Kato for symmetric Markov semigroups" is applied across
   varying Hilbert spaces L^2(mu_eps) -> R^6 with resolvent convergence proved only for
   valley-constant data g_delta, and with a delta-dependent projection pi_delta. Needs the
   varying-space version (Kurtz's approximation theorem, or Kuwae-Shioya) with explicit
   embedding/projection maps, or the Landim-Marcondes-Seo resolvent approach to metastability,
   which is exactly this proof's architecture and should be cited (it also supplies the
   fdd conclusion). No reference is given at all for the step now.
2. Thm markov (l.382): |fbar_e(r0) - a_i| -> 0 "by val-var and the core Poincare bound" uses a
   single-radius angular average, which an L^2 variance bound does not control. Fix: average
   over the collar r in [r0,2r0] and use the radial-derivative bound (horn-deriv) to pass to a
   single radius.
3. l.281 "Theorems ... hold verbatim with tilde A in place of A": the cylinders extend a fixed
   delta_f in fast directions, possibly larger than delta, so the Thm cap test function must be
   re-patched to be constant on tilde A_i. Fine because U >= c delta_f^2 > 0 off M there; say so.
4. Appendix l.446: "any such component would lie in the open torus, which is impossible" needs
   the reason: on the solution set the boundary is {z0 w0 = 0}, a (1,1) divisor, ample on
   P^5 x P^5, so it meets every positive-dimensional subvariety.
5. Section six l.399: Michel's Theorem 7.1 is invoked for a non-generic (all minima equal depth,
   symmetric) configuration. State which hypotheses of Michel's framework are being checked
   (his separating-saddle/labeling assumption), not only the conclusion.
6. l.50: the S6 symmetry is asserted. One-line proof: C = (1/2) B B^T - 3I (script:
   /tmp/claude-1000/s/583402922348/scratchpad/petersen.py confirms), and S6 permutes the rows of
   B up to sign, so preserves C. Put this next to eq:simplex.
7. Abstract overclaim: "Every result persists under an arbitrary smooth energy perturbation"
   but the gap bound (l.241, -L_{eps,0}) and all of Section six are V=0 only.
8. Open-problem 2 (l.417) versus the gap paragraph: correct that a spurious local minimum would
   give an exponentially small eigenvalue below the six-state cluster; the abstract and
   README should not suggest a two-sided spectral result.
9. Notation collisions (exposition): i is both an index and the imaginary unit in Thm graph
   (s_i cos tau + i s_j sin tau); g = conductance, resolvent data vector, and Poincare test
   function; Q = quartic and chain generator; B = sign matrix, target set, B_H; A = agreement
   block, target set; h = equilibrium potential, optical eigenvalues h_j, and h=eps in the
   Witten step; L = arc length, generator; a = saddle coordinate, value vector; m_i defined
   twice (general theorem and eq:chain, different normalization); Z_0 used in Thm markov
   (l.359) before definition.
10. Thm general hypothesis (b) and the Markov theorem: Thm poincare is stated for the general
    setting but Thm markov only at order ten; the generalization (timescale eps^{-(d+2)/4},
    generator with m_i and g_{e,V}) is free and should be stated.

## Extra juice (ej)

E1. The six selected states are the six Petersen graphs in the switching class of the regular
    two-graph on 10 points (script above: every switch by s_i gives the 3-regular, triangle-free,
    4-cycle-free graph on 10 vertices, i.e. Petersen). |S6|/|Aut Petersen| = 720/120 = 6. The
    junction coordinates "pairs ab of the other five labels" (l.102) are the Kneser K(5,2)
    labeling of that Petersen graph. S6 = Sp(4,2) ~ PSigmaL(2,9) is the automorphism group of
    the two-graph; the order-ten matrix is the Paley(9) conference matrix. Naming this makes
    Sections 2 and 4 canonical rather than coordinate tricks.
E2. Free cross-check linking Sections 3 and 4: the small arc eigenvalues
    lambda_-(tau) ~ l h sin^2(2 tau)/2 = (16/3) tau^2 = (5/9) s^2 at arc distance s, and the
    quartic's normal Hessian 100 t^2 in u-coordinates converts to (100/3)(s^2/60) = (5/9) s^2 in
    x-coordinates. So the junction's normal curvature is determined by the optical eigenvalue
    h=8/9 (general rule: normal Hessian along a zero line = 2 l h / v^2 per unit s^2). Same
    computation shows the horn radial weight eps^4 r^{-3} is the endpoint asymptotic of w(s), so
    the quartic core carries zero resistance at leading order and the full-arc g is the
    genuine inter-junction conductance. Worth a remark.
E3. The constant 13/20 is forced: S5-invariant quartics on the sum-zero 4-space are spanned by
    p2^2 and p4, and Q is the extremal nonnegative one, since max p4/p2^2 on that sphere is
    13/20, attained exactly at the S5-orbit of (4,-1,-1,-1,-1). Only the overall scale 1/8 is
    data, and E2 says it is optical. (Mystery settled.)
E4. Arithmetic dichotomy explaining Section six: a binary +l eigenvector needs s^T C s = n l
    with integer left side, so l = sqrt(n-1) must be an integer; with n = 2 mod 4 this gives
    n = 10, 26, 50, 82, ... Order six (l = sqrt5) cannot have binary saturating states, which is
    why it is Morse/Arrhenius. In Thm bridge language d = k+1, so the entropic criterion d>2 is
    k>=2. Natural next instance: order 26 (Paley(25) and the other order-26 conference matrices).
E5. d=2 is not merely excluded: the vertex integral grows like log(delta eps^{-1/4}), so vertex
    mass ~ eps^{(f+1)/2} log(1/eps) against arc mass eps^{(f+1)/2}. Vertices still win, but only
    logarithmically, and the weights come from the horn coefficients. A short proposition.
E6. General Gamma law: U/eps -> Gamma(f/2 + d/4) under the hypotheses of Thm general.
E7. ab = sqrt2 - 1 exactly, so 12ab = 12(sqrt2 - 1); |det H_s| and kappa likely have closed
    forms. Barrier Delta E ~ 0.031 is tiny, so the order-six Arrhenius regime needs eps << 0.03;
    a one-line remark on the crossover.

## Bridges to other areas (tt)

B1. Singular learning theory (Watanabe): Z_eps ~ K eps^{7/2} is a free-energy asymptotic with
    real log canonical threshold lambda = f/2 + d/4 and multiplicity 1; the d=2 log factor (E5)
    is exactly multiplicity 2. The Gamma(7/2) law of U/eps is the singular analogue of the
    Wilks chi-square law. Local learning coefficient estimators (Lau et al.) are the same
    object; the quartic junction is a clean exactly solvable example for that literature.
B2. Equiangular tight frames: the rows of B normalized are 10 equiangular lines in R^5 with
    angle 1/3 (the maximum in R^5). Ground states are unimodular vectors in the range of the
    ETF analysis operator: a phase-retrieval / unimodular-frame-coefficient question.
B3. Thin tubes to graphs: Freidlin-Wentzell averaging on graphs and quantum-graph limits of
    thin domains (Kuchment-Zeng, Post). The limit here has sticky vertices (all mass at the
    junctions), i.e. at the arc timescale one expects a sticky diffusion on the metric doubled
    K6; at the eps^{-3/2} scale only the vertex chain survives.
B4. Metastability literature: Landim-Marcondes-Seo resolvent approach (gap 1); Berglund-Gentz
    and Avelin-Julin-Viitasaari for non-quadratic saddles; barrierless/entropic metastability.
B5. SDP / max-cut: the six binary states saturate the spectral bound, so the phase (rank-1
    complex) relaxation is tight with a degenerate optimal face; the arcs are rank-2 optima.
    Burer-Monteiro benign-landscape tools (Ling-Xu-Bandeira; McRae-Boumal) are the natural route
    to Open problem 2 (no spurious local minima) using the two-eigenvalue structure of C.
B6. Unlikely intersections / torsion cosets: the complexified ground locus is
    {z in G_m^10 : z in W, z^{-1} in W}, W = im P_+, and each ground circle is a torsion coset
    of a one-dimensional subtorus (z_k = s_k w^{+-1}). The proof of Thm graph (u+v+w = 1 =
    1/u+1/v+1/w) is a unit-equation argument. Testable conjecture: the complex variety
    W cap W^{-1} cap G_m^10 is exactly the 15 complexified circles; at order 26 the Laurent /
    Aliev-Smyth torsion-coset algorithm gives a finite search for ground-state components.

## Test run: order 26 (follows E4)

Scripts: /tmp/claude-1000/s/583402922348/scratchpad/paley.py, paley2.py (scratch, not evidence).
Paley conference matrix of order 26 (q = 25, l = 5), exhaustive search over binary vectors with
apex +1 and |N| = (q-l)/2 = 10: exactly 130 binary +5 eigenvectors (order 10 reproduces 6),
spanning the 13-dimensional positive eigenspace. 30 of the 130 sets N are unions of two parallel
lines of AG(2,5); 100 are not. Of the C(130,2) = 8385 pairs, only 1950 have optical rank
k = n/2 - 2 = 11 (isolated arcs, Thm bridge); the remaining 6435 have k in {5,7,8,9}, so their
circles carry extra zero modes and lie inside higher-dimensional ground families. Consequence:
order ten is the graph case; order 26 has a stratified ground locus outside Thm general, and the
paper's "next instance" remark must say so. New question: what does noise select on a
stratified ground locus (the junction rule d>2 generalized to strata)?

## Alpoge announcement as a hypothesis generator ("if X held, what follows here")

| Hypothesis (from the post)                    | Consequence for this paper                                                                                                   | Test                                                                                              | Value  |
|-----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|--------|
| Effective Zilber-Pink (torus case)            | Maximal anomalous subvarieties of X_n = W cap W^{-1} cap G_m^n effectively listable, uniform in n; ground strata = torsion cosets | n=10: is X_10 exactly the 15 complexified circles? n=26: are all ground strata generated by the 130 binary states? | high   |
| Uniform abc / unit equations over number fields | Critical points with unit coordinates have uniformly bounded counts per degree                                           | Are all critical-point coordinates algebraic units? Check n=6 minimal polynomials (quartic x already a unit) | medium |
| RH-for-curves via Stepanov                    | Paley clique/character-sum bounds (Hanson-Petridis used Stepanov) constrain binary +l eigenvectors of Paley(l^2)           | Classify the 100 non-line sets N at order 26; test order 50 by structured (non-brute) search        | medium |
| Effective Mordell, Vojta, ERH/Artin, Skolem   | No content: our objects carry no height or integrality, Paley orders l^2+1 exist unconditionally for prime powers l          | none                                                                                              | none   |

Unit-row result (order 6, sympy scratch): the saddle coordinates x -+ i b have minimal polynomial
x^8+4x^7+8x^6-4x^5-2x^4-4x^3+8x^2+4x+1: monic, constant term 1, palindromic, not cyclotomic. With
binary (+-1) and three-phase (cube roots of unity) points, every order-six critical-point
coordinate is an algebraic unit; the saddle ones are non-torsion units on the unit circle
(reciprocal-polynomial / Salem-type). Conjecture U: for every conference order, all isolated
critical-point coordinates are algebraic units. Next test: order-26 isolated critical points.

In each useful row the post is not needed to run the test, and the classical results (Laurent
on torsion points, Evertse-Schlickewei-Schmidt on unit equations, Blokhuis/Sziklai on Paley
cliques) already give unconditional versions. The post only suggests what to look for.

## Relation to the Alpoge announcement (2026-12-07 social post, unverified, no paper)

Its claims (abc, effective Roth/subspace, effective Mordell, Vojta, effective Zilber-Pink,
ERH/Artin) are Diophantine/arithmetic-height statements. This paper has no height or
integrality content: every object is over R or C with exact spectral identities. The only
touchpoint is B6 (torsion cosets in a torus, a Zilber-Pink-flavored structure), and there the
needed statement (Laurent's theorem on torsion points of subvarieties of tori) is classical and
not effective-height-dependent. Paley conference matrices involve Weil/Stepanov character sums
only for non-exact spectral questions, which this paper does not use. Conclusion: no conjecture
from that post is testable here; do not cite it.
