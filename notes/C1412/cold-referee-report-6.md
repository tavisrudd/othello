# Cold referee report 6: conference-noise-metastability

Manuscript: *Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators*
(`papers/conference-noise-metastability/body.tex`, December 2026).
Report written in the role of a referee from the metastability community (resolvent approach,
Markov-chain reduction, capacities). Independent cold read: no earlier review or note was consulted.
Locations are given by label and by line of `body.tex`.

## 1. Summary and contribution

The paper studies the reversible diffusion `L = eps*Delta - grad(U + eps*V).grad` on the quotient
torus of ten phases, where `U` is the Kuramoto energy of the order-ten conference matrix shifted
to have minimum zero. The zero set of `U` is not a finite set of wells but a connected graph:
thirty geodesic arcs joining six "binary" points in the pattern of a doubled `K_6`
(`thm:graph`). Along an open arc the normal Hessian is positive, with eigenvalues given by a
cut of the coupling matrix (`thm:bridge`); at a binary point three further eigenvalues vanish and
the effective potential in the four soft directions is an explicit nonnegative quartic vanishing
exactly on the incident lines (`eq:quartic`, `lem:comparison`).

From this local picture the paper proves:

1. Selection (`thm:mass`): `Z ~ K eps^{7/2} sum_i e^{-V(s_i)}`, the Gibbs measure concentrates on
   the six points, and `U/eps` converges in law to Gamma(7/2, 1).
2. Capacities (`thm:cap`): `eps^{-5}` times the capacity between plateau sets converges to the
   energy of an electrical network whose arc conductances are reciprocal integrals of the
   transverse Gaussian volume; at `V = 0` every arc has conductance `sqrt(30) pi^4 / 96`.
3. A mean hitting time from the capacitary start (`thm:time`) on the scale `eps^{-3/2}`, and a
   one-sided spectral bound (`eq:gapupper`).
4. A local Poincaré inequality on a junction cylinder of radius `delta`, with constant
   `delta^2/eps` uniformly for `eps <= c0 delta^4` (`thm:poincare`).
5. Convergence in `L^2(mu_eps)` of the resolvent of the accelerated generator applied to
   valley-wise constant data to the resolvent of a six-state reversible chain, hence convergence
   of the semigroups and of the finite-dimensional distributions of the valley index for the
   stationary process and for the process started from the stationary law conditioned on one
   valley (`thm:general-markov`, `cor:conditioned-start`, `thm:markov`).
6. The same statements for a general class: a nonnegative potential on a flat torus whose zero
   set is a graph of geodesic arcs meeting at quartic junctions with `d > 2` soft directions
   (`thm:general`), with an elementary three-torus instance at `d = 3`.
7. A contrast case: for the order-six conference matrix an exact census of critical points by a
   Bézout count, a dodecahedral saddle graph, and an Arrhenius spectral gap through Michel's
   theorem (`thm:six-census`, `eq:sixgap`).

The genuinely new analytic content, from the standpoint of metastability theory, is items 4 and
5: wells that are singular points of a connected minimum set, with no energy barrier, a
polynomial time scale fixed by the ratio of a singular Laplace mass to a tube capacity, and a
local equilibration estimate at a point where the rescaled limit measure has no spectral gap.

## 2. Significance and scope

The mechanism is clean and, to my knowledge, has not been treated at this level of rigour:
metastable states selected by a singular Laplace exponent (the real log canonical threshold)
rather than by depth, joined by flat channels acting as resistors, with the threshold `d > 2`
entering twice (finiteness of the vertex mass, and local mixing faster than hopping). The
explicit order-ten example with closed-form conductance and the six-versus-ten contrast give the
paper a concrete centre. The local Poincaré inequality with the horn/Hardy decomposition is the
technical contribution I would expect other authors to reuse.

The scope has three limits that the authors state, and that I think the editor should weigh.

1. The dynamical theorem is an `L^2(mu_eps)` statement. It yields finite-dimensional
   distributions for the stationary process and for the valley-conditioned stationary start. The
   resolvent approach of Landim, Marcondes and Seo and its diffusion applications (Rezakhanlou and
   Seo; Lee and Seo; Landim, Lee and Seo) obtain convergence uniformly over starting points in a
   well, and in the path topology. The present result is therefore weaker in mode than the
   literature it cites as closest, although it is proved in a setting those papers do not cover.
2. The general theorem asks for rigid geometry: a flat torus, geodesic arcs, whole line germs at
   each vertex, one common soft dimension. At present two instances are known (order ten, and the
   constructed three-torus potential).
3. No matching spectral lower bound is proved, and at order ten the absence of other local minima
   is open.

Within these limits the results are of interest to both the metastability community and the
oscillator-network community. The manuscript is long and heterogeneous (matrix algebra, singular
Laplace asymptotics, Dirichlet-form analysis, an algebraic-geometric census, a simulation and a
formal-proof companion); see Section 4.

## 3. Correctness

I found no error in any theorem. The details of what was checked follow.

### 3.1 Algebra and local geometry (checked by hand and numerically)

- `eq:simplex`, `C^2 = 9I`, `C = BB^T/2 - 3I`: confirmed numerically from the apex-plus-rook
  description.
- `thm:bridge`: the block computation is correct (diagonal of the switched Hessian, the
  `2 x 2` blocks with eigenvalues `+-sqrt(a^2 + c^2 sigma^2)`, the trace argument for the
  multiplicities of `0` and `2l`). At order ten the predicted spectrum and
  `sqrt(det H_perp) = 96 sqrt2 sin^3(2 tau)` agree with a numerical Hessian to machine precision
  at two values of `tau`.
- `eq:quartic`: rederived by hand (`M^T b = -u^{o2}`, `(3I+J)^{-1} = (I - J/8)/3`), including the
  value `13/20` on the null rays and the normal Hessian `100 I`. A numerical minimization over the
  fast variables gives `U_eff/Q = 1 - O(|u|^2)` as claimed.
- Matching of the horn with the arc: `(100/3)(s^2/60) = 5 s^2/9` against
  `l h sin^2(2 tau)/2` with `tau = s/v`: correct.
- `eq:g`, arc speed and length: correct. `K`: a crude Monte Carlo of `eq:Kpolar` gives about
  `122.4`, consistent with the quoted `122.87`-`122.89` for an estimator of infinite variance.
- `thm:graph` proof: the identity for unit `u, v, w` and the rectangle case are correct; I rely on
  the stated Lean coverage for completeness of the case analysis.

### 3.2 Mass, capacity, hitting time

- `thm:mass`: dominated convergence with the dominating function from `eq:compare` is sound; the
  Laplace-transform identification of the Gamma law is correct. The identity
  `d<U>/d eps = Var(U/eps)` (line 187) is correct.
- `thm:cap`: both bounds are sound for general plateau sets. The use of (P1) with compactness to
  get the neighbourhoods `N_i`, and of (P2) at parameter `eta/2` for the collars, is correct.
- `thm:time`: standard; the right side of Green's identity is evaluated correctly.
- `eq:gapupper`: correct as an upper bound.

### 3.3 The general theorem and the three-torus instance

- `thm:general`, Steps 1-5: correct. The convergence criterion `d > 2` for the angular integral,
  the Gamma(`d/4`) law of a homogeneous quartic, the Schur-complement argument for
  `1/w_e(s) = O(s^{d-1})` and the exponent bookkeeping are all right.
- Three-torus example (line 355): I checked every assertion. The zero set is the doubled cube
  graph; `q = x1^2 x2^2 + x1^2 x3^2 + x2^2 x3^2`; the spherical Hessian at `e_1` is `2 I_2`; the
  normal Hessian on an arc is `2 sin^2 s I_2`; `w_e = pi/sin^2 s`; the full conductance is `2`.
  The exponents (`3/4`, `2`, `5/4`) are right. The constant can be made explicit:
  `int_{R^3} e^{-q} = Gamma(1/4)^3 / 2 ~ 23.83` (I verified this numerically), so neighbouring
  vertices are joined at rate `8/Gamma(1/4)^3` and the chain relaxes at rate `16/Gamma(1/4)^3`
  in units of `eps^{5/4}`.

### 3.4 Local Poincaré inequality (Appendix A)

I checked each lemma line by line.

- `lem:neumann`: the Bochner argument with the boundary term is correct; a geodesic ball of radius
  below `pi/2` in the sphere is convex.
- `lem:cap-geometry`, `lem:cap-measure`: correct, including the Euler-derivative argument for
  (iii) and the exponent `beta^{-2}` in (iii).
- `lem:fibre`: the covariance formula, the bound on `G`, and the reduction `eq:junction-reduction`
  are correct.
- `lem:horn`: the Muckenhoupt constant for the weight `r^{-(d-1)}` on `[r_0, delta]` is at most
  `delta^2/(d(d-2))`; correct.
- `lem:exterior`: I verified both differential inequalities, the tails `eq:junction-tails`, the
  constant `4 eps^{1/2}/(c_3^2 R_0^6)`, and the quotient `2^{d-3}/(c_3 R_0^4)`.
- Proof of `thm:poincare`: the gluing through collars and the three uses of `eps <= c0 delta^4`
  are correct.

### 3.5 The Markov-chain theorem

- Step 1: the energy bound and the variance bound `kappa Lambda delta^2 eps^{(d-2)/4}` are
  correct.
- `lem:slice`, `lem:tube-limit`, `lem:trace`, `lem:profile`: correct. The trace matching avoids a
  trace on the curved sphere by averaging over a radial interval; the symmetric-difference and
  tail estimates hold. The pairing with the harmonic profile is evaluated correctly, and the
  passage from `phi~_eta` to the true minimizer by the Euler-Lagrange identity is sound.
- Steps 4-6: the mouth error `delta^{d/2}` does not vanish with `eps`; it is removed in Step 6 by
  the observation that `Theta(delta)` does not depend on `delta`. This argument is correct: the
  data `v_delta` and the lifts `a_{iota_delta}` for two radii differ on a set of vanishing
  measure and the resolvent is a contraction. The constant in `eq:general-theta` is independent
  of `delta`, as required.
- Step 7 (Weierstrass on the resolvent) and Step 8 (induction over times) are standard and
  correct.
- `cor:conditioned-start`: correct; it is part (iii) at `t_1 = 0` divided by
  `mu(A~_i) -> pi_i > 0`.
- `thm:markov`: the hypotheses of the general theorem do hold at order ten (`N = 9`, `d = 4`,
  `f = 5`, `m_i = K`).

Relation to the resolvent literature. The theorem is strong resolvent convergence on varying
Hilbert spaces, as the authors say (line 556), and the Kuwae-Shioya equivalence is cited
correctly. It is not condition `R_L` of Landim-Marcondes-Seo, which is uniform on wells. See
major comment 1.

### 3.6 Six oscillators

- Boundary classification, the ampleness argument, the degree `binom(10,5) = 252` and the
  saturation `60 + 192` are correct as an argument; the rank and obstruction data, the orbits and
  the Hessian polynomials are computations I did not rerun.
- The invariant two-torus argument is correct. The inequality `E(0, phi) >= E_s` (line 1185) is
  asserted without proof; it needs one line.
- Numerics: `Delta E`, `a`, `b`, `kappa ~ 0.03088`, and the dodecahedral Laplacian spectrum are
  correct.

### 3.7 Cited statements checked against sources

Checked in the literature cache, at the cited pinpoint:

- Bovier-Eckhoff-Gayrard-Klein, eq. (2.27): present, the capacitary mean-time identity.
- Landim-Lee-Seo: Theorem 2.2 is the resolvent statement (uniform on wells); Theorem 2.1 is the
  parabolic-equation statement. The manuscript's pinpoint "Thms 2.1-2.2" for the resolvent
  statement should be "Thm 2.2" (minor comment 3).
- Lee-Seo, Theorem 3.5: convergence of the order process for any initial laws concentrated on a
  well, with a rate; matches the description.
- Hsu, Theorem 1.2: assumes one vertex with radius of strictly smaller order; matches.
- Michel, Theorems 2.8, 5.8, 7.1 and the type I/II definition: present and consistent with the
  use made. I did not check every standing hypothesis of Michel's paper against the order-six
  landscape.
- Kuwae-Shioya, Theorem 2.4: the Mosco/resolvent/semigroup equivalence; matches.
- Holmes-Cerfon-Gortler-Brenner, eqs. (28)-(29); Avelin-Julin-Viitasaari, Theorems 1-2;
  Rezakhanlou-Seo: present and consistent.

Not obtained (not in the cache; not fetched): Landim-Marcondes-Seo, Moessner-Chalker eq. (4.3)
and Sec. IV.A, Lin Thm 2.10, Muckenhoupt, Bakry-Émery, Holley-Stroock, Post-Simmer,
Leimkuhler-Matthews, Hwang, Katzenberger, Freidlin-Wentzell, and the oscillator and spin-system
references. The statements attributed to the first of these agree with my knowledge of the paper.

## 4. Exposition and organization

Strengths. The introduction is well shaped: object, list of results, scope, key idea, strategy,
then literature. The "Key idea" paragraph (line 38) and the free-energy reading after `thm:time`
(line 296) transfer real understanding. The paragraph before the proof of `thm:general-markov`
(line 414) names the difficulty exactly (the mouth value, an error of order `delta^{d/2}` that
survives `eps -> 0`). Appendix A is written to be checked: constants are tracked, and each use of
`eps <= c0 delta^4` is listed. The trust boundary for the computations is stated in one place.

Weaknesses.

1. Section `sec:poincare` proves the main dynamical theorem in the body but states its lemmas, and
   defines its notation (`r_0`, `R_0`, the slice average `eq:junction-slice`, the collar mean,
   the class of constants `kappa`), only in Appendix A. A reader of the eight-step proof must read
   the appendix first. See major comment 3.
2. The order-ten theorem `thm:markov`, which is the headline result (D), appears after the general
   theorem, its proof, a remark and the corollary.
3. Notation is heavily overloaded (Section 6, "Terminology and notation").
4. Simulation paragraph (line 558) and `fig:switching`. The paragraph is accurate against the
   tracked data: I recomputed `tau_0 = 0.3243`, the arc length `1.005`, `c ~ 2.37`, the ratios
   `2.21`-`2.29`, and the residence and agreement values from `summary.json`. Its faults are of
   emphasis and of missing uncertainty: about half of it explains a residence-time statistic that
   no theorem concerns; panels (b) and (c) carry no error bars; and the cores are called "plateau
   sets" without verification of (P1)-(P2). See major comment 6.
5. The paper carries two long single paragraphs that each do several jobs: the model paragraph
   (line 21) and the second literature paragraph (line 46).

## 5. Comments

### Major comments

1. **Mode of convergence, and what it gives (`thm:general-markov`, `cor:conditioned-start`,
   lines 36, 46, 522, 556).** The paper should say explicitly, where it compares itself with
   Lee-Seo and Landim-Lee-Seo, that those theorems hold uniformly over starting points in a well
   (and Lee-Seo in the path topology with a rate), while the present theorem is in
   `L^2(mu_eps)`. The Scope paragraph lists what is not claimed, but the comparison with the cited
   theorems is not drawn. Two strengthenings follow from the proof as written and should be
   stated:
   - (a) In Step 8 the functions `W_r` are bounded and converge in `L^2(mu_eps)`, hence in
     `L^1(mu_eps)`. Therefore the corollary holds for any initial laws `nu_eps` supported in
     `A~_i^delta` whose densities with respect to `mu_i^{eps,delta}` are uniformly integrable (in
     particular bounded in `L^2`). This covers the stationary law conditioned on any subset of the
     valley carrying a fixed fraction of its mass, for instance the quartic core
     `{|x| <= R eps^{1/4}}`, which is a far more localized start than the full cylinder.
   - (b) Under the stationary law the expected time spent outside the valleys in `[0, T]` is
     `T mu(E_delta^c) -> 0`. Together with (iii) this is the natural input for convergence of the
     valley index in a topology that ignores short excursions (the soft topology). The authors
     should either state such a result or say why they stop at finite-dimensional distributions.
   It would also help to say in one sentence what is missing for a pointwise start: an `L^infty`
   (or `L^1 -> L^2` smoothing) estimate inside a valley on a time scale short compared with
   `eps^{-(d+2)/4}`, which the local Poincaré inequality alone does not give.

2. **Closest literature in method is missing (line 46).** The proof tests the resolvent equation
   against an approximate equilibrium potential and passes to the limit in a weighted Dirichlet
   form, with a Poincaré inequality in each well. This is the scheme of the Γ-convergence and
   partial-differential-equation treatments of the reversible diffusion-to-chain limit: Peletier,
   Savaré and Veneroni (from diffusion to reaction via Γ-convergence); Arnrich, Mielke, Peletier,
   Savaré and Veneroni; Herrmann and Niethammer; Evans and Tabrizian, and Seo and Tabrizian, on
   scaled Kramers-Smoluchowski equations. Those results are also of weak/`L^2` type from
   well-prepared data, so they are the fair comparison for the mode of convergence obtained here.
   Three further items: the classical dumbbell-domain literature (Jimbo; Arrieta) is the
   deterministic counterpart of "volume of the bulbs over conductance of the channel", closer in
   spirit than the sticky-sphere reference; Wang and Zhu, *An Eyring-Kramers Formula for Singular
   Wells* (arXiv:2611.14603), treat singular, non-isolated wells whose mass is governed by a
   sublevel-volume coefficient, with a nondegenerate saddle and hence an exponential law, which is
   the barrier-crossing complement of the present paper and should be cited next to Lin; and a
   survey reference for the martingale/trace approach would serve readers from the oscillator
   side.

3. **Organization of Section `sec:poincare` and Appendix A.** Either move the eight-step proof of
   `thm:general-markov` into Appendix A after `lem:profile`, keeping in the body the statement,
   the paragraph at line 414 and a ten-line sketch; or bring the definitions of the cylinder,
   slice averages, `r_0` and the constant convention into the body. I prefer the first. In either
   case state `thm:markov` and the order-ten form of the corollary (with the explicit return
   probability `1/6 + (5/6) e^{-12 g t/K}`) immediately after `thm:poincare`, as the model case,
   and the general theorem after it. The constant `delta_0` is redefined several times
   ("after decreasing", "we halve"); `thm:general-markov` has to refer to "the constant of that
   theorem after the reduction made before Lemma ...". Fix one `delta_0` at the start of the
   appendix with all requirements listed.

4. **A complete example is within reach (line 355).** The three-torus potential has an explicit
   critical set and no local minimum off the zero set. I checked this: `d_i U = sin 2x_i * S_i`
   with `S_i = sum_{j != i} sin^2 x_j > 0` off the zero set, so every coordinate of a critical
   point there is a multiple of `pi/2`, the Hessian is diagonal with entries `2 cos 2x_i * S_i`,
   and a coordinate at `pi/2` gives a negative entry. The example is therefore a case in
   which the reading "switching from every initial condition" and a matching spectral lower bound
   are not obstructed by unknown traps, and a short argument or a clearly stated conjecture there
   would strengthen the paper more than the open problem at order ten. At minimum, give the
   explicit constants (`m = Gamma(1/4)^3/2`, pair rate `8/Gamma(1/4)^3`), and warn that for
   `d = 3` the arcs carry a fraction of order `eps^{1/4}` of the mass, so numerical agreement with
   the limit is slow.

5. **Hypotheses of the general theorem (`thm:general`, line 313; item (E), line 32).** Item (E)
   says "any finite graph of geodesic ground-state arcs meeting at nondegenerate quartic
   junctions". The theorem needs more: a flat torus, whole line germs at each vertex, a common
   soft dimension, edges with distinct endpoints. State these in (E) and in the abstract's last
   sentence ("on a flat torus"). Add a remark saying which hypotheses are structural and which
   are for convenience. My reading is that flatness and geodesic arcs enter only through isometric
   tubular charts and the chart relation `eq:junction-charts`, and that Fermi coordinates would
   serve; that unequal soft dimensions would give a hierarchy in which only the vertices of
   largest `d` carry mass; and that hypothesis (a) is structural. The authors should confirm or
   correct this.

6. **Simulation paragraph and figure (line 558, `fig:switching`).**
   - Give uncertainties. With twelve replicas, replica-to-replica standard errors for the
     conditioned agreement and the outside fraction are available; in panel (b) the residuals at
     the two smallest noise levels are of order `0.01` and are not ordered in the noise level at
     lags beyond four, and the reader cannot tell signal from noise.
   - The cores are called "plateau sets of fixed size". The argument given (each core contains a
     cylinder, and the difference has vanishing mass) is sufficient for the finite-dimensional
     limits and does not need (P1)-(P2); delete the plateau claim or verify it. Add the one-line
     reason the cores are disjoint: `sum_alpha m_alpha^2 = (60 - 4E)/100 <= 6/5` by `eq:simplex`,
     so two overlaps cannot both exceed `0.95`.
   - The outside fraction is reported as `2.21`-`2.29` times `eps^{1/2}` against `c ~ 2.37`.
     Say that the deficit is of the relative order `c eps^{1/2}` expected from normalization (at
     the smallest noise level `c eps^{1/2}/(1 + c eps^{1/2}) = 0.0402`, against `0.0403`
     observed; at larger noise other corrections of the same order enter).
   - Residence times: no theorem concerns them, and the paragraph spends its second half on their
     dependence on the sampling interval. Move this to the simulation README and keep one
     sentence, or drop the statistic from the body.
   - The replicas start at binary states after a short burn-in. The figure illustrates the
     stationary statement; an illustration of `cor:conditioned-start` (probability of being in
     the starting valley at time `u`) is available from the same data and would match the new
     corollary.

7. **Notation.** The collisions listed in Section 6 are numerous enough to slow a careful reader.
   The ones that cause real ambiguity should be removed: `u` as a vector of `R^I` and as the real
   variable of the Weierstrass approximation in the same step (line 492); `kappa` for the junction
   constants and for the Eyring-Kramers prefactor (acknowledged at line 602 but better avoided);
   `l` for `sqrt(n-1)` and for a left null vector (line 1171); `tau` for the arc parameter, the
   hitting time, a time lag (line 508) and a tail bound (line 1066); "core" for the
   `eps^{1/4}`-ball of `lem:core` and for the fixed overlap neighbourhood of the simulation;
   `s_alpha` and `s_i` for the same six states.

8. **Order six: display the use of Michel's theorem (line 575).** The passage from Michel's
   Theorem 7.1 to "the dodecahedral graph Laplacian times a common edge rate" is asserted. Write
   the matrix `Upsilon` for this landscape (one saddle per edge, equal Hessian data by symmetry)
   and note that `Upsilon^* Upsilon` is the graph Laplacian up to the factor that becomes `kappa`.
   The phrase "every minimum is global, so each is of type II" should respect Michel's
   convention, in which one global minimum is the root and the other minima are classified.

### Minor comments

1. Line 13: "couplings are not divided by `n`" is a convention; it also appears in the abstract,
   where it could be dropped.
2. Line 26: "junctions", "valleys", "vertices", "binary states", and later "binary eigenstates",
   "binary vertices", "binary points", "wells" (line 590). Keep the three declared terms.
3. Line 46: cite Landim-Lee-Seo Theorem 2.2 for the resolvent statement; Theorem 2.1 is the
   parabolic statement.
4. Line 66: "switching" is used here and in `thm:bridge` before it is explained at line 91.
5. Line 93: the Betti-number sentence is stranded after the order-parameter paragraph; move it to
   follow `thm:graph`.
6. Line 124: "The formal harmonic measure on the graph is non-integrable" - say "the Gaussian
   (harmonic) approximation `w(s) ds`".
7. Lines 134, 223: boxed displays are unusual in a journal article.
8. Line 187: "the arcs contributing 4" - say "the arcs alone would give exponent 4".
9. Line 304: the numerical values are used later (lines 538, 558); say once that every numerical
   comparison uses the uncertified value of `K`.
10. Line 324: "the zero-noise Gibbs measure `mu_{eps,V}` concentrates" - "as `eps -> 0` the Gibbs
    measure concentrates".
11. Line 360: "whose Muckenhoupt constant on `[1, infty)` is infinite; hence ... zero spectral
    gap". The constant is defined only at `eq:junction-hardy`, and "hence" needs a test function
    depending on the radial variable along a horn. Either give it or write "which indicates".
12. Line 394: the theorem restates all hypotheses of `thm:general` in prose; a reference suffices.
13. Line 520: the paragraph begins with a stray space and is attached to the preceding display.
14. Line 554: "The two differ by `O(delta^4)`" - this is `O(delta^d)` with `d = 4`; say so.
15. Line 573: `kappa ~ 0.0309` and `Delta E ~ 0.0311` are close by coincidence; a reader will
    suspect a copying error. Say that they are unrelated.
16. `eq:sixgap`: `lambda_1` has multiplicity three; say so.
17. Line 594: the coupled scaling `delta_eps = eps^{1/8}` is compatible with
    `eps <= c0 delta^4`; say that this is why it is the natural candidate.
18. `lem:neumann`: the manifold `N^m` collides with the torus dimension `N`.
19. Line 1185: prove `E(0, phi) >= E_s` or cite the computation that certifies it.
20. Line 1190: one sentence carries nested parentheses and a semicolon-separated description of
    three replays; split it.
21. Spelling is mixed: "neighborhood"/"neighbourhood", "parameterize"/"parametrize".
22. Bibliography: `lms` gives volume and pages but "published online 2023" in place of the volume
    year; `moessner` and `halmos` lack DOIs; the key `strogatz` denotes Abdalla et al.
23. `fig:landscapes` first appears several pages after the introduction begins; a first-pass
    reader would benefit from it beside the "Key idea" paragraph.

## 6. Conformance with `papers/style-guide.md`

The wording of the AI assistance disclosure, the README "AI assistance" section, and the
Acknowledgments, License and Citation blocks is excluded, as instructed. Placement of those
blocks is noted only.

**Stylistic model; governing principles.** Conforms in the main. The central idea is visible
early; the tone is calm; no self-advertisement; none of the listed excess words occurs; no
"clearly/obviously/it follows". Hierarchy is imperfect: the order-six census, the optical
identity, the Betti number, the heat-capacity reading and the order-26 remark receive weight
comparable to the main line.

**Layered exposition.** Mostly conforms: capacity, Poincaré inequality, horns, plateau sets and
the capacitary start are glossed at first use. Departures: "switching" (line 66), "Muckenhoupt
constant" (line 360), "regular two-graph" and "Kneser labeling" are used without a gloss or
before it.

**Two-track architecture.** Conforms: conceptual overview before the literature; order ten as the
model case with its scope stated. A results-and-mechanisms table (six oscillators, ten
oscillators, general `d`: mass exponent, capacity exponent, time scale, mechanism) would replace
repeated prose in lines 32, 296 and 590; optional.

**Abstract.** Answers the four diagnostic questions; says "We prove"; the mechanism is one
sentence and is highlighted. Departures: the closing third reads as a list of contents (six
oscillators, cut eigenvalues, general theorem); the unit convention is a body-level detail; the
restriction to a flat torus in the general theorem is omitted.

**README lede.** Identical in substance to the abstract; "We prove". Conforms.

**Introduction and default opening sequence.** The order is right. Departure: no precisely
stated main theorem appears on the first pages; the list (A)-(F) paraphrases and points forward,
and item (E) understates the hypotheses (major comment 5). The roadmap sentence at the end of
line 48 is acceptable since section titles are descriptive but not sequentially obvious.

**Programme papers.** Conforms: the companion is named by title at first mention; no programme
apparatus in the front matter.

**README math.** No `\operatorname` or custom macro; subscripts and superscripts are braced.
Departure: short symbols in running text are set as inline math (`$\pm 1$`, `$C^2 = 9I$`,
`$\varepsilon^{-3/2}$`) where the guide prefers Unicode; this must stay in step with any lede
checker.

**README DOI and citation hygiene.** Conforms: one concept-DOI badge with the original
publication date and first-version DOI on the same line; no version badge; no pre-deposit
disclaimer.

**Theorem and proof architecture.** Conforms on stable semantic labels, `\eqref` without `\tag`,
strategy paragraphs before the substantial proofs, the listing of classical inputs before
Appendix A, the "Division of labour" paragraph in `thm:six-census`, and the absence of filenames
and hashes inside proofs. Departures: the proof of `thm:general-markov` uses objects defined
later (major comment 3); `thm:general-markov` restates another theorem's hypotheses; the
inequality at line 1185 and the "hence" at line 360 are the kind of omitted bridge the guide
warns about.

**Computational and formal evidence.** Conforms on the five-way distinction (Appendix C, README
table, `EVIDENCE.md`), on search domain and completeness for the order-26 search, on toolchain
versions, axioms and admitted declarations, on the archival DOI, and on "no proof uses" for the
diagnostics and simulation. Departures:
- The Lean companion is first mentioned in Appendix C. The guide asks for one matter-of-fact
  mention in the abstract or introduction saying which statements it covers.
- The paper does not explain the correspondence between the formal terminal
  `groundStateLocus_decomposition` and the statement of `thm:graph`; it defers to
  `lean/README.md`. One or two sentences in Appendix C are needed.
- Resource requirements and expected run time are not stated for the order-26 search or for
  `./run.sh all` of the simulation, which integrates a very large number of steps at the smallest
  noise level.
- `verification/README.md` embeds a coverage snapshot with specific tallies; these go stale unless
  the checker regenerates them, and the guide's hierarchy principle suggests keeping them in the
  generated artifact.

**AI assistance disclosure.** Placement conforms: unnumbered, immediately before the
bibliography; README section immediately before Citation. Wording not reviewed.

**No process details.** Body and README conform (the only matches of the process-word list are
inside the excluded disclosure). `verification/README.md` has one borderline sentence ("Internal
workflow identifiers and host-specific paths are excluded and rejected by `verify.py`"), which
describes workflow hygiene and could be reduced to what the check certifies.

**Literature, novelty and tone.** Pinpoints are given at theorem or equation level and those I
could check are accurate, with the exception in minor comment 3. Departures: the closest
predecessors in method are missing (major comment 2), and the neighbouring theorems are not
described at their full strength as to mode of convergence (major comment 1). The first
literature paragraph (line 42) describes several neighbouring models at greater length than the
guide recommends for work on a different object. No novelty claim is made without support.

**Terminology and notation.** This is the weakest area. One notation serves several roles for
`a`, `A`, `B`, `R`, `L`, `tau`, `s`, `u`, `v`, `h`, `f`, `c`, `m`, `P`, `G`, `kappa`, `alpha`,
`l`, `N`, `Z` and `D` (examples in major comment 7). Near-synonyms: the six states carry at least
seven names; "arc" and "edge"; "optical", "transmission", "cut" and "relaxation" eigenvalues
(line 96 addresses part of this); "junction neighbourhood", "vertex neighbourhood", "plateau
set", "cylinder", "ball", "core". Spelling is mixed between American and British forms. Title
case and the front-matter date conform. Acronyms are defined at first use.

**Figures, tables, exact data.** Each figure has a job, and captions define the encodings.
`fig:switching` is interpretable without colour (markers and line styles differ). Departures: no
uncertainty in panels (b) and (c); `fig:landscapes` floats far from the paragraph it
supports. Rendered float placement was checked only by page position.

**Sentence and paragraph discipline.** Generally good and direct. Departures: the paragraphs at
lines 21, 46 and 558 each do several jobs; line 1190 has parentheses containing a second
argument; a few symmetric contrasts ("win by volume, not by energy"; "There is no energy barrier,
but there is an entropic trap") are apt once but recur in the conclusion. No banned phrase
occurs in the manuscript, README or verification guides.

**Conclusions and open problems.** Conforms: the conclusion restates the mechanism without
repeating the abstract, and gives three concrete problems. The last substantive section a reader
meets is the verification appendix; since the body ends with the conclusion this is acceptable,
but placing Appendix C before the long proofs appendix, or ending Appendix A's Markov proof last,
would keep the final impression mathematical.

## 7. Recommendation

**Accept after a moderate revision.** The revision concerns exposition, positioning and scope
statements, not the validity of the results.

Reasons. I checked the proofs of every theorem and lemma on the main line, with independent
numerical confirmation of the algebraic inputs, and found no error. The local Poincaré inequality
at a quartic junction and the removal of the mouth error by comparing two radii are sound and
are a real addition to the toolkit for metastability without barriers. The model is special and
the general hypotheses are rigid, but the mechanism is described with a precision that makes it
portable, and the paper marks its limits accurately.

What the revision must do:

1. State the mode of convergence against the cited theorems at their full strength, and record
   the two strengthenings that the present proof already gives (major comment 1).
2. Add the Γ-convergence and Kramers-Smoluchowski literature, the singular-wells paper and the
   dumbbell literature, and correct the Landim-Lee-Seo pinpoint (major comment 2, minor
   comment 3).
3. Reorganize Section `sec:poincare` and Appendix A so that the proof of the main dynamical
   theorem does not precede its definitions, and put the order-ten statement first (major
   comment 3).
4. State the hypotheses of the general theorem in the introduction and abstract as they are in
   the theorem (major comment 5).
5. Repair the simulation paragraph and figure (major comment 6) and the notation collisions
   (major comment 7).

Desirable but not required: the explicit constants and a complete treatment of the three-torus
example (major comment 4), and the displayed use of Michel's theorem (major comment 8).

I would be glad to see the revised version, and I expect the second round to be short.
