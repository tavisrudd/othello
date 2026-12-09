# Referee report: "Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators"

Manuscript: `papers/conference-noise-metastability` (`main.tex`, `body.tex`, rendered `main.pdf`).
Date of report: 2026-12-09. Cold read; no notes, ledgers, verification reports or history consulted.

Sources consulted besides the manuscript: local cached copies (no web access was used) of
Michel, arXiv:1702.01837 (statement of Theorem 7.1 and the standing setting), Moessner--Chalker,
arXiv:cond-mat/9807384 (Eq. (4.3)), and Hsu, arXiv:2511.21548 (statement of Theorem 1.2). Equations are cited by their LaTeX labels (`eq:...`); theorems and lemmas by rendered number. I also ran
my own short floating-point script (not the authors' bundles) to spot-check the explicit formulas;
what it covered is listed in Section 3.

---

## 1. Summary and claimed contribution

The paper studies the overdamped Langevin dynamics `dX = -grad(U + eps V) dt + sqrt(2 eps) dW` on
the quotient torus `T^10/S^1`, where `U = E + 15` and `E = -(1/2) z^* C z` is the Kuramoto phase
energy for the order-ten symmetric conference matrix (Paley(9)), and `V` is a fixed smooth function.

The claimed results are:

1. **Ground-state graph (Theorem 2.1).** The zero set of `U` is exactly fifteen great circles
   `[s_a cos t + i s_b sin t]` through pairs of six binary states; as a graph it is the doubled
   `K_6` (six vertices, thirty open geodesic arcs).
2. **Cut spectrum = relaxation spectrum (Theorem 3.1).** For any conference matrix and any two binary
   top eigenvectors, the Hessian along the connecting circle is diagonalised explicitly by the
   squared singular values `h_j` of the off-diagonal block of the corresponding cut; this gives the
   transverse Gaussian volume `w(tau)` in closed form (`proportional to sin^{-3}(2 tau)` at order ten).
3. **Quartic junction (Lemma 4.1, Theorem 4.2).** At each binary state four Hessian eigenvalues
   vanish; the effective potential on the kernel is an explicit `S_5`-invariant quartic
   `Q = (13 p_2^2 - 20 p_4)/8` vanishing exactly on five lines. A uniform comparison
   `U_eff = q (1 + O(|x|^2))` justifies a singular Laplace asymptotic: `Z_eps ~ K eps^{7/2} sum_i e^{-V(s_i)}`,
   the Gibbs measure concentrates on the six binary states, and `U/eps -> Gamma(7/2, 1)` in law.
4. **Capacities and mean hitting time (Theorems 5.1, 6.1).** `eps^{-5} cap` converges to a resistor
   network energy on the doubled `K_6` with conductances `(int e^{V}/w)^{-1}`, equal to
   `sqrt(30) pi^4/96` at `V = 0`; the mean hitting time from the capacitary law is
   `~ eps^{-3/2} K e^{-V(s_i)}/sum g`. A one-sided spectral bound `limsup lambda_j/eps^{3/2} <= 12g/K`
   follows.
5. **General principle (Theorem 7.1).** The same mass law, capacities and timescale
   `eps^{-(d+2)/4}` for any nonnegative potential on a flat torus whose zero set is a geodesic graph
   with nondegenerate quartic junctions of soft dimension `d > 2`.
6. **Local Poincare inequality and Markov limit (Theorems 8.1, 8.2, Appendix A).** A Neumann
   Poincare inequality on a sheared junction cylinder with constant `C delta^2/eps`, uniform for
   `eps <= c_0 delta^4`; from it, `L^2(mu_eps)` resolvent convergence of the accelerated generator
   to the six-state chain `Q` and convergence of finite-dimensional distributions of the stationary
   valley-index process.
7. **Order six (Section 9, Appendix B).** An exact critical-point census (degree `252` via Bezout,
   `132` real critical points, all Morse), the dodecahedral saddle graph, and the Eyring--Kramers gap
   `(3 - sqrt 5) kappa e^{-Delta E/eps}` through Michel's theorem.

In my own words: the paper exhibits a concrete, fully computable system in which metastability is
entropic rather than energetic. The wells are points where a one-dimensional zero-energy network
has quartic (rather than quadratic) transverse confinement; they hold all the mass by a factor
`eps^{-1/2}`, and the arcs between them act as zero-energy resistors whose resistance is the
reciprocal of the transverse Gaussian volume. The hard analytic content is the uniform local
Poincare inequality at the quartic junction and the horn-to-tube matching in Appendix A.

## 2. Significance and scope; positioning

**Significance.** The combination is unusual and attractive: (i) an exactly solvable frustrated
Kuramoto landscape, (ii) a sharp singular Laplace law with an explicit quartic normal form,
(iii) a rigorous capacity/Markov reduction with *polynomial* timescale and no barrier, and (iv) a
clean contrast with a classical Arrhenius system built from the same family of matrices. The
resolvent proof in Section 8 with the appendix is a genuine piece of analysis, not a routine
adaptation: the limiting measure at the junction has no spectral gap, and the authors handle this
with a core/horn/exterior decomposition and a weighted Hardy inequality in which the role of `d > 2`
is transparent. The identity of Theorem 3.1 is elementary but neat, and the remark that the
`13/20` ratio is forced by `S_5` symmetry is a nice touch.

**Scope limitations the paper should own more prominently.**

- There is exactly one example. The general Theorem 7.1 comes with no second instance, and the
  authors report that the next arithmetic candidate (`n = 26`) violates its hypotheses. The general
  theorem is therefore, at present, an abstraction of one example. That is acceptable, but the
  abstract's last sentence reads as if a class of networks were covered.
- The Markov limit is for the stationary process, in finite-dimensional distributions; no pointwise
  starts, no path-space statement, no sharp spectral gap. These are stated clearly in Section 10,
  which I appreciate.
- The perturbation is `eps V` with `V` fixed. A coupling mismatch of fixed size `eta` destroys the
  degenerate network and creates barriers of height `O(eta)`; the theory is then relevant only for
  `eta` of order `eps` or below. "A fixed `V` accommodates weak coupling biases" should be qualified
  accordingly, since the title and abstract are phrased for physical oscillators.

**Positioning.** The introduction is fair and, on the whole, generous: it credits
Moessner--Chalker for the dimension dichotomy (I checked their Eq. (4.3): the integrand is
`v^{D-S-M-1}` as quoted, and the paper's bookkeeping `D=1, S=0, M=d-1` is right), and it
distinguishes itself from Holmes-Cerfon et al. and Hsu on a specific and accurate point (prescribed
geometry versus geometry emerging from one smooth potential). Hsu's Theorem 1.2, as cached, is
indeed a Markov-chain limit on vertices at the first critical timescale; the paper's one-line
summary is a reasonable paraphrase. Michel's Theorem 7.1 is stated for `X = R^d` or a compact
manifold and for a class with `p(alpha) = 1` whose points are all of type II, as the paper says.

Missing context that would strengthen the positioning:

- **Two-scale Poincare/LSI method.** Lemma A.4 (fibre reduction with a covariance estimate) is the
  two-scale argument of Grunewald--Otto--Villani--Westdickenberg and Otto--Reznikoff, as used for
  Eyring--Kramers by Menz--Schlichting. It should be cited; at present only Bakry--Emery,
  Holley--Stroock and Muckenhoupt are credited.
- **Singular Laplace integrals.** The exponent `7/2` and the `Gamma(7/2,1)` law for `U/eps` are the
  real-log-canonical-threshold statement for this zero set (Arnold--Gusein-Zade--Varchenko;
  Watanabe's singular learning theory), with the `d = 2` logarithm being the multiplicity-two case.
  One sentence and a citation would connect the result to a large literature.
- **Metastable Markov limits for diffusions** beyond [bovier, lms]: Sugiura; Rezakhanlou--Seo;
  Landim--Mariani--Seo; and for degenerate saddles Avelin--Julin--Viitasaari in addition to
  Berglund--Gentz. For entropic bottlenecks, the Fick--Jacobs/Zwanzig tradition.
- **Noisy Kuramoto on a manifold of stationary states**: Bertini--Giacomin--Poquet and
  Lucon--Poquet study long-time dynamics along a degenerate invariant manifold.
- **Landscape of `-z^* C z` on the torus.** The open problem on spurious local minima is a
  Burer--Monteiro / angular-synchronization landscape question (Ling--Xu--Bandeira and successors);
  the expander paper cited is the unsigned endpoint of that literature.

## 3. Correctness

Overall: I found **no error** in any main statement. I found several places where a proof is by
assertion or by reference to a proof given for a slightly different object, one place where a
theorem is stated more weakly than its own proof gives, and a number of small imprecisions. Details
follow.

Independent numerical spot-checks (double precision, my own script): `C^2 = 9I`;
`B^T B = 12I - 2J` and `C = BB^T/2 - 3I`; `E = -15` and the full Hessian spectrum of Theorem 3.1 at
several `tau` on three inequivalent-looking pairs, including `sqrt(det H_perp) = 96 sqrt2 sin^3(2 tau)`;
`M^T M = 3I + J`; `(3/4)|P_- x^{o2}|^2 = Q(u)` at a random point and `U(x)/q(x) -> 1`;
`K = 122.88` by Monte Carlo on `S^3` with an analytic cap correction (the paper quotes
`122.87`--`122.89`), hence `K/(10g) = 2.211`, `12g/K = 0.5427`; at order six `C_6^2 = 5I`, the
minimum (`E=-6`, `det H_m = 9`), the saddle (`E = -sqrt(13+16 sqrt2)`, negative eigenvalue `2a-2`,
`|det H_s|` formula, `kappa = 0.0308782`), invariance of the two-torus and the sum-of-squares
identity, the unstable direction `d/dpsi`, and the Morse indices `2,2,3,3` of the binary equilibria.
All agree with the manuscript.

### Theorem 2.1 (`thm:graph`)

*Verified.* Spectrum of the cell matrix and of `C`; description `eq:additive` of the top eigenspace; the
Gram identities `eq:simplex`, hence the single linear relation among the six vectors; inclusion and
saturation; the one-direction case via `(u+v)(v+w)(w+u) = 0`; the two-direction case via the mixed
second difference, the inscribed-rectangle argument and the apex constraint; disjointness of
distinct circles away from shared vertices (complex independence of any five columns).

*Gaps (all small).* (a) The case in which both lists `a_i`, `b_j` are constant is not mentioned (it
is excluded by `|z_0| = 3|mu|`). (b) The assertion that the arcs are *geodesic* and *embedded* in
the quotient is in the statement but not in the proof; the reason (`z_j = s_{a,j} e^{+-i tau}`, so
phases are affine in `tau`) appears only in Section 4. (c) "The two nonzero real difference spans
are perpendicular lines" deserves one more sentence (each span is nonzero and orthogonal to the
other, hence each is one-dimensional).

### Theorem 3.1 (`thm:bridge`)

*Verified in full*: the row-sum identities, `H = l I - W`, `AR = -RB`, the `2x2` reduction, the
multiplicity count through `tr W = 0`, formula `eq:wgeneral`, and the order-ten specialisation
(`A = J_4 - I_4`, `h = 8/9` thrice, speed `sqrt(48/5)`, length `2 sqrt15 pi/5`, `eq:weight`).

*Remarks.* "Switch by `s`" is never defined (conjugation by `diag(s)`). The theorem does not need
`|S| = |T|`; say so, since "cut" suggests a balanced cut in the companion paper. The phrase "Its
determinant" before `eq:weight` has no antecedent.

### Lemma 4.1 (`lem:comparison`) and the quartic `eq:quartic`

*Verified.* `P_-` annihilates `1` and `x`, so the leading term is `(3/4)|P_- x^{o2}|^2`; the
algebra `x^{o2} = M u^{o2} + 2b`, `M^T b = -u^{o2}`, `(3I+J)^{-1} = (I - J/8)/3` gives `Q`;
the zero set by mixed differences; normal Hessian `100 I`; the consistency check with
`lambda^- ~ (5/9) s^2`. The comparison: `R = U_eff - q` has `D^2 R = O(|x|^4)`, and `R`, `grad R`
vanish on the five lines, so `|R| <= C |x|^4 dist^2 <= C' |x|^2 q`. The lower bound `eq:compare`.

*Gap (small).* `y(x) = O(|x|^3)` is justified by "even and `x` in the kernel"; the actual reason is
that evenness kills the `x^2 y` monomials, so `d_y U(x, 0) = O(|x|^3)`. One should also say
`U_eff(x) - U(x) = O(|x|^6)`, which is what makes `eq:quartic` hold with the stated remainder.

### Theorem 4.2 (`thm:mass`)

*Verified.* Unit Jacobian of the shear, pointwise limit, domination from `eq:compare`, the constant
`K` (fast Gaussian `(pi/3)^{5/2}`, Jacobian `9`, polar form `eq:Kpolar` and its finiteness), the
`O_delta(eps^4)` arc contribution, and the Laplace-transform identification
`E e^{-tU/eps} = Z_{eps/(1+t)}/Z_eps -> (1+t)^{-7/2}`, which is an elegant argument.

*No gap.* The sentence "Theorem 2.1 bounds `U` below" should read "compactness and Theorem 2.1".

### Theorem 5.1 (`thm:cap`)

*Verified.* Scaling `eps * eps^{8/2}`; the lower bound in full (clipping, rescaled `H^1` bound on
cylinders, vanishing transverse gradient, diagonal subsequence, traces from the collars inside the
balls, lower semicontinuity with uniformly convergent weights, one-dimensional Cauchy--Schwarz);
the value `eq:g`.

*Gaps.* (a) The upper bound is a description of a test function rather than a construction. The
construction is in fact carried out carefully in Lemma A.11 (Lipschitz extension, exponential
smallness off the tubes, dominated convergence in the tube). The proof of Theorem 5.1 should use
that construction or refer to it. (b) In the lower bound the final "letting `eta -> 0`" is not
needed: `F_e` is constant on the collars, so the bound with `g_{e,delta,V}` is exact for each `eta`.

### Theorem 6.1 (`thm:time`) and the spectral bound `eq:gapupper`

*Verified.* The capacitary identity, the numerator asymptotic from Theorem 4.2 and `0 <= h <= 1`,
the denominator from Theorem 5.1; the Rayleigh-quotient argument for `eq:gapupper` with Laplacian
eigenvalue `12` of the doubled `K_6`.

*Remarks.* The bound `eq:gapupper` is a result and should be a numbered proposition with a proof environment. The
nonnegativity of `e_{A,B}` and its support on `dA` use smoothness of `dA` and Hopf's lemma, which
could be said.

### Theorem 7.1 (`thm:general`)

*Verified.* Step 1 (comparison with `O(|x|) q` remainder and identification of the local zero
set); Step 2 (finiteness of `int e^{-q}` iff `d > 2`; the two Gamma laws and their sum);
Step 3 (exponent gap `(d-2)/4`); Step 5 (exponent `(d+2)/4`); consistency with order ten.

*Gaps.*

1. **Step 2, uniformity on the ambient ball.** "Up to a factor `1 + o(1)` uniform for
   `|x| <= delta`" is false as written for the ambient ball `A^delta`: the fibre over `x` has radius
   `sqrt(delta^2 - |x|^2)` (after the shear), which degenerates as `|x| -> delta`. The affected
   shell has thickness `O(eps/delta)` in `|x|` and negligible mass, so the conclusion stands, but
   the sentence needs repair (or use the sheared cylinder from the start; see Major comment 2).
2. **Step 4, vanishing of `1/w_e`.** "`d-1` transverse eigenvalues vanish like `s^2`" is asserted.
   What is needed is `det H_perp(s) = O(s^{2(d-1)})`; this follows from the Schur-complement
   identity `det H_perp = det H_yy * det(Hess_perp U_eff)` along the arc together with
   `Hess U_eff(s omega_k) = s^2 Hess q(omega_k) + O(s^3)`. Please include it, since the mixed block
   `D^2_{xy} U` along the arc is only `O(s)`, and a reader may doubt the claim.
3. **Step 4 by reference.** The capacity statement is proved by "the proof of Theorem 5.1 uses
   only...". Acceptable, but see Major comment 2.
4. **Hypotheses versus use.** Hypothesis (a) (whole lines) is genuinely independent of (b) and is
   used as stated. The hypothesis "kernel of common dimension" is used only for the Gamma law and
   for the common timescale; the mass law per vertex does not need it. The theorem tacitly needs
   that each incident arc is tangent to the kernel at the vertex (automatic) and that
   `U_{eff,i}` is `C^5`; fine for smooth `U`.

### Theorem 8.1 (`thm:poincare`) and Appendix A through the proof of the theorem

I checked every lemma line by line.

- **Standing facts (J1)--(J3).** Correct, including `eq:s8-shear` with constant `3` and
  `|grad_x Phi| <= kappa |Y|^2`.
- **Lemma A.1 (Neumann Bakry--Emery).** Correct. The sign of the boundary term
  (`(1/2) d_nu |grad phi|^2 = -II(grad phi, grad phi)`) is right, and both applications (Euclidean
  balls; spherical caps of radius `alpha <= pi/4` with `II = cot(alpha) g`) satisfy the hypotheses.
- **`eq:s8-hs` and `eq:s8-hardy`.** Correct forms of Holley--Stroock and Muckenhoupt.
- **Lemma A.2 (cap geometry).** Correct: the spherical Hessian formula `eq:s8-sphess`, the remainder
  `kappa r^5`, (ii) by double integration along a radial geodesic of the cap, (iii) through the
  Euler derivative `x . grad Xi` (a nice device: it gives the `theta^2` factor that a crude bound
  would miss, and Lemma A.3(iv) depends on it), (iv), (v).
- **Lemma A.3 (cap measures).** Correct. Part (i) does not need `beta >= 1`; (ii)--(iv) do. The
  key scaling `int |d_r U_eff/eps|^2 d mu_{r,k} <= kappa/r^2` checks: `r^6 eps^{-2} beta^{-2} = r^{-2}`.
- **Lemma A.4 (fibre reduction).** Correct, including `eq:s8-fibre-grad` and `eq:s8-reduction`. `eps_1` must include
  `eps_1 <= delta_f^2` and `eps_1 <= c_1/(2 sup|D^2 V|)`; both appear in the proof but not in the
  statement.
- **Lemma A.5 (core).** Correct; the constant depends on `R_0` (exponentially), which is allowed
  only because `R_0` is later fixed. The lemma is stated for arbitrary `R_0 >= 1`; say that `kappa`
  here depends on `R_0`.
- **Lemma A.6 (horn).** Correct: `rho_k ~ eps^{(d-1)/2} r^{-(d-1)}`, the derivative formula for cap
  averages, and `B_H <= kappa delta^2/(d(d-2))`. This is exactly where `d > 2` enters, as claimed.
- **Lemma A.7 (exterior).** Correct; I re-derived both differential inequalities, the tail bounds
  `eq:s8-tails`, the Hardy constant `4 eps^{1/2} c_3^{-2} R_0^{-6}`, and the ratio `2^{d-3}/(c_3 R_0^4)`.
- **Proof of Theorem 8.1.** Correct. Collar, horn and core masses are all of order `eps^{d/4}`
  with `R_0`-dependent constants; the gluing is standard; the three uses of `eps <= c_0 delta^4`
  are correctly identified in the text after the proof. The mass bound `eq:s8-Z` is correct.

*Uniformity in `(eps, delta)`.* I traced every constant: all are `kappa` in the declared sense
(junction data, `alpha, c_2, c_3, R_0, delta_0`), none depends on `delta` or `eps` in the range
`eps <= c_0 delta^4`, `delta <= delta_0`. The claim of the theorem is justified.

*Unverified / to be stated.* The six cylinders must be pairwise disjoint and each must meet `M`
only in its own star; this requires `delta_f` small and is used silently (Section 8, first
display, and Lemma A.11).

### Lemmas A.8--A.11 (`lem:slice`, `lem:tube-limit`, `lem:trace`, `lem:profile`)

- **A.8 (slice averages).** Correct. (i) `rho_e ~ eps^4 r^{-3}`; (ii) the covariance term with
  `S_r` is bounded as claimed (HS ratio is `kappa_1^2`, harmless); (iii) gives the horn resistance
  `delta^4`, consistent with `g_{e,delta} - g_e = O(delta^4)`; (iv) correct.
- **A.9 (tube limits).** Correct and standard.
- **A.10 (trace matching).** Correct. I checked the chart comparison `eq:s8-charts`, the slab estimate of
  Step 1, the Gaussian tail of Step 2 (`c_delta`, the bound `3(theta^2 + |Y|^2)` on the squared
  distance, `s > delta/2`), and Step 4. Avoiding a trace on the curved sphere by averaging over a
  short radial interval and using the Holder bound `eq:s8-holder` is a clean solution to what is the most
  delicate point of the paper.
- **A.11 (harmonic profile).** Correct: the Lipschitz construction, (i) Euler--Lagrange, (ii),
  (iii) (constant flux of the one-dimensional minimizer), (iv). Part (ii) uses "Theorem 5.1 for
  the cylinders"; see Major comment 2.

### Theorem 8.2 (`thm:markov`)

*Verified.* The a priori bounds (`sup` and scaled energy, uniform in `delta`); `eq:val-var`; the tested
resolvent identity; the four-term identification of `F_e(delta)` with `a_i^{(delta)}` and its
`O(delta^2)` error with `delta`-independent constant; the perturbed linear system and its uniform
invertibility; passage from subsequences to the whole family; resolvent powers, Stone--Weierstrass
in the variable `(1+u)^{-1}`, and the induction for finite-dimensional distributions.

*Order of limits.* The stated order (`eps -> 0` at fixed `delta`, then `delta -> 0`) is exactly what
the proof delivers, and the constraint `eps <= c_0 delta^4` is satisfied eventually at fixed
`delta`. There is no hidden diagonal limit. However, **the iterated limit is unnecessary**; see
Major comment 1.

*Gap (small).* The finite-dimensional statement is proved for test functions vanishing at index
`0`; the general case follows from `mu(E_delta^c) -> 0` and stationarity, which should be said.

### Section 9 and Theorem B.1 (`thm:six-census`)

*Verified.* The boundary analysis (support splits; two admissible `T` per pair `S`; `30` points);
the logic of the degree count (isolated boundary points, ampleness of `{z_0 w_0 = 0}`, complete
intersection, `252 = 60 + 192` forcing lengths and reducedness) — this is a tidy argument; the
Euler characteristic and the strong Morse inequalities for `T^5` (the count is consistent, with
equality in the second one); the invariant two-torus argument for the saddle connections; the
dodecahedral Laplacian spectrum; the Witten-Laplacian conjugation and the scaling that turns
Michel's prefactor into `kappa`.

*Not verified.* The group orders, the exact orbit computations (`4 x 30` quartic points and their
distinctness), the rank-`9` Jacobians with nonzero quadratic obstruction at all boundary points,
and the `G(10,2)` isomorphism rest on the authors' computer algebra, which I did not run.
The `Paley(25)` remark likewise.

*Gaps.* (a) Michel's Theorem 7.1, as stated in the source, describes singular values of an
interaction matrix `L^alpha`; the manuscript should cite the precise statement that yields the
weighted graph Laplacian with Eyring--Kramers weights (and explain the labelling: which minimum
is the distinguished one, and why the remaining ones form a single class). (b) Convergence of the
descending trajectory to a critical point should be justified in a phrase (isolated critical
points on a compact manifold). (c) "Because all `20` minima lie at the same global minimum energy
... there are no higher-energy local minima" is a non sequitur; the absence follows from the
census.

## 4. Exposition and organisation

**Strong passages.** The opening of Section 7 (harmonic counting versus quartic normal form); the
remark after Theorem 6.1 explaining the exponent `3/2`; the paragraph after the proof of Theorem
8.1 listing the three uses of `eps <= c_0 delta^4`; the first lines of the proof of Lemma A.10
("No trace on the curved sphere is taken"); the "only place where..." remark in Lemma A.11(iii);
the "Hypothesis (a) is used in Step 1..." paragraph closing Theorem 7.1. These are exactly the
signposts a reader needs.

**Friction.**

1. **Uneven density.** Sections 2--6 are extremely compressed (several proofs are a paragraph of
   assertions), while Appendix A is written at full rigour. The reader meets the easy results in
   telegraphic style and the hard ones in detail, but the telegraphic sections carry statements on
   which the appendix relies (Major comment 2).
2. **No statement of main results.** The introduction is a single paragraph of several hundred
   words that mixes literature, contribution and the arithmetic of `n`. There is no place where
   the reader finds the main theorem(s) with constants before page six or so. A short "Main
   results" subsection is needed.
3. **Notation collisions.** The worst ones:
   - `f` is the fast dimension and, in the same statement (Theorem 8.1, `eq:poincare`), the test function.
   - `tau` is the arc parameter, the hitting time `tau_B`, and `tau_delta(R)` in Lemma A.10.
   - `kappa` is the generic constant of Appendix A and the Eyring--Kramers prefactor in Section 9.
   - `L` is the generator, the arc length, and (calligraphic) the union of null lines.
   - `h` is a cut eigenvalue, the equilibrium potential, and Michel's semiclassical parameter.
   - `a`, `b` are vectors in `R^6` (Sections 5, 8) and saddle coordinates (Section 9); `A`, `B` are
     blocks of `C` (Section 3), sets (Section 6), and `B` is also the `10 x 6` matrix of Section 2.
   - `rho_k` (Lemma A.6, no fibre factor) versus `rho_e` (`eq:s8-slice`, with fibre factor) for the same arc.
   - `Z` is the partition function and the rescaled fast variable inside Theorem 4.2.
   - `l` is `sqrt(n-1)` and a left null vector in Appendix B; `G`, `H` are groups there and
     matrices/sets elsewhere; `N^m` in Lemma A.1 versus the dimension `N`.
4. **Asides that interrupt.** Petersen graphs and two-graphs (Section 2), the long "Notice that
   the ratio `13/20`..." sentence (Section 4), and the Kuwae--Shioya paragraph are interesting but
   are placed mid-argument; move them to remarks.
5. **Reproducibility statement.** The "Computational verification" section points to paths in a
   repository. A journal version needs an archived, versioned artifact (DOI) and a statement of
   software versions.

## 5. Comments

### Major comments

1. **Theorem 8.2 holds at fixed `delta`; the iterated limit should be removed.**
   For `0 < delta' < delta <= delta_0` the cylinders are nested and, by Theorem 4.2,
   `mu_eps(E_delta \ E_delta') -> 0`. Hence `|| v_delta - v_delta' ||_{L^2(mu_eps)} -> 0` and
   `|| a_{iota_delta} - a_{iota_delta'} ||_{L^2(mu_eps)} -> 0`, and by the resolvent contraction
   `|| f_{eps,delta} - f_{eps,delta'} || -> 0`. So
   `limsup_eps || f_{eps,delta} - a_{iota_delta} ||` does not depend on `delta`; since it tends to
   `0` as `delta -> 0`, it is `0` for every `delta`. The same remark (with stationarity) applies
   to the finite-dimensional distributions. The theorem should be stated as: for every fixed
   `delta in (0, delta_0]`, `lim_{eps -> 0} || f_{eps,delta} - a_{iota_delta} || = 0`, and the
   valley-index process converges in finite-dimensional distributions. This also makes the
   abstract's sentence accurate as written, and it should be reflected in `eq:resolvent`, the displays that
   follow, the autocorrelation remark, and Open problem 1.

2. **State the capacity theorem once, for the sets actually used.**
   Theorems 4.2--7.1 are proved for ambient balls `A_i^delta`. Section 8 then asserts in one
   paragraph that they "hold verbatim" for the sheared cylinders, and Lemma A.11(ii), on which
   Theorem 8.2 rests, invokes "Theorem 5.1 for the cylinders". I believe the assertion, and the
   paragraph gives the right reasons, but the paper's main theorem should not depend on a theorem
   proved for a different family of sets. Suggested fix: formulate Theorem 5.1 (and items 1--2 of
   Theorem 7.1) for any family of disjoint closed "plateau sets" `P_i` with (i) `P_i cap M` equal
   to the closed star of radius `delta`, (ii) the open star in the interior of `P_i`, (iii) a
   uniform cone/tube condition at the exits (points of a `sqrt(eps) R` tube with
   `s <= delta - o(1)` lie in `P_i`, those with `s >= delta + o(1)` do not). Balls and sheared
   cylinders are both instances. Then use the construction of Lemma A.11 as the proof of the upper
   bound. This also repairs the imprecision in Step 2 of Theorem 7.1 (Section 3 above), and it is
   the natural place to state that the cylinders are pairwise disjoint for small `delta_f`.

3. **General-`d` Markov limit: prove it or demote it.**
   After Theorem 8.2 the manuscript says that "in outline, the same proof applies" to the general
   graphs of Theorem 7.1 and lists the substitutions. Lemmas A.1--A.7 are already written for
   general `d`; Lemmas A.8--A.11 are written for `d=4, f=5` but use nothing special. Either
   carry the parameters through (my reading is that this is a matter of exponents: `eps^4 r^{-3}`
   becomes `eps^{(N-1)/2} r^{-(d-1)}`, `delta^4` becomes `delta^d`, and so on) and state a general
   theorem, or present the paragraph explicitly as a remark without the force of a claim. Given the
   title of Section 7 and the last sentence of the abstract, the first option is much preferable.

4. **Scope and robustness need an explicit discussion.**
   (a) The general theorem has one known instance; say so in the abstract or introduction, and say
   what is known about other candidates (the `n = 26` remark belongs in the introduction).
   (b) Explain the regime of validity under coupling perturbations of fixed size (crossover when
   the induced barrier is comparable to `eps`), since `eps V` is the only perturbation covered.
   (c) Possible higher-energy local minima at `n = 10`: the paper is careful that Theorems 4.2--8.2
   do not need their absence, but the physical reading "switching is polynomially slow" for
   arbitrary initial conditions does. The exploratory numerical evidence should be described as
   such in the main text near `eq:gapupper`, not only in Section 10.

5. **Literature.** Add the two-scale Poincare references for Lemma A.4, the singular-Laplace /
   real-log-canonical-threshold context for Theorem 4.2, and the diffusion-to-Markov-chain and
   noisy-Kuramoto references listed in Section 2 of this report. For Michel's theorem cite the
   exact statement used for the graph Laplacian (Section 3 above).

6. **Fill the small gaps in the compressed proofs** (each is a sentence or two): geodesic/embedded
   arcs and the constant case in Theorem 2.1; the `x^2 y` monomials and `U_eff - U = O(|x|^6)` in
   Section 4; the explicit test function in Theorem 5.1; the Schur-complement justification of
   `1/w_e = O(s^{d-1})` and the fibre-uniformity sentence in Theorem 7.1; the test functions not
   vanishing at index `0` in Theorem 8.2; convergence of the descending trajectory in Appendix B.

### Minor comments

1. Abstract, "converges in finite-dimensional distributions": name the object (the valley-index
   process of the stationary diffusion); see Major comment 1.
2. Abstract, "A general local theorem": the theorem has global conclusions (Gibbs concentration,
   capacities); "local hypotheses" is meant.
3. Section 1, sentence on `n = 10, 26, 50, ...`: this is a necessary condition for a binary top
   eigenvector; say so, and note that it is not sufficient for the graph regime (`n = 26`).
4. Section 1: split the paragraph; give the reference for "does not fall under the theorem" at
   the point where the signed/unsigned distinction is made.
5. After `eq:model`: "flat metric inherited from the horizontal subspace" — state that the quotient is
   a flat torus of dimension `n-1` and that the diffusion is the projection of independent phase
   noise.
6. Section 2: "`S_6` permutes the rows of `B` up to sign" — add the reason (a permutation of the
   labels maps balanced partitions to balanced partitions).
7. Section 2: the symbol `s` is the list of six vectors and, later, arclength and a generic sign
   vector.
8. Theorem 3.1: define "switch by `s`"; replace the imperative "Remove one zero for common
   rotation" by a statement about the quotient Hessian; note that `|S| = |T|` is not assumed.
9. Before `eq:weight`: "Its determinant" — of the normal Hessian.
10. `eq:weight` and Figure 2: say explicitly that `w` is the transverse volume at unit temperature and
    that the mass per unit length at noise `eps` is `eps^4 w(tau) e^{-V}`.
11. Section 4, "the quartic core carries zero resistance at leading order": unexplained at this
    point; either defer to Section 5 or add that `int_0^delta ds/w(s) = O(delta^4)`.
12. Lemma 4.1: the parenthesis "(at any zero of the nonnegative quartic, its gradient vanishes)"
    belongs before "Homogeneity"; constants `c, C` collide with the matrix `C`.
13. `eq:K`--`eq:Kpolar`: mention that there are ten null directions on `S^3`, two per line (it is said
    only in passing).
14. Theorem 4.2: "any fixed sufficiently small neighborhood" — the product law is in sheared
    coordinates; say the neighbourhood is fixed first.
15. Remark after Theorem 4.2 (normalised mass of order `eps^{1/2}` on subarcs): give the constant,
    `eps^{1/2} int w e^{-V} / (K sum e^{-V(s_i)})`, since it is available.
16. `eq:variational`: specify `H^1(T^10/S^1)`; quantify "sufficiently small" by a named `delta_0`.
17. Theorem 5.1, lower bound: the `eta -> 0` step is superfluous (Section 3 above).
18. Section 6: the paragraph containing `eq:gapupper` should be a proposition; the long parenthesis
    "(whereas local mixing ...)" is hard to parse.
19. Section 6, numerics: I reproduce `K = 122.88` independently. Consider giving a certified
    enclosure; the integral `eq:Kpolar` is three-dimensional with explicit singular behaviour.
20. Theorem 7.1: "The zero-noise Gibbs measure `mu_{eps,V}` concentrates" — "as `eps -> 0`".
    `H_{f,i}` uses `f` as a label and a dimension.
21. Theorem 7.1(b): "(which for smooth `U` implies ...)" — move to the proof.
22. Remark after Theorem 7.1: "`130` binary `+5` eigenstates" — say whether `s` and `-s` are
    counted separately, and give the dimension of the strata found.
23. Section 8, first paragraph: "hence the unbounded limit measure has zero spectral gap" is a
    heuristic as written (infinite Muckenhoupt constant of a radial marginal); either prove it by
    a test function or call it a heuristic.
24. Section 8, definition of the cylinder: state the conditions on `delta_f` (uniform convexity
    in `Y`; pairwise disjointness; each cylinder meets `M` only in its own star).
25. Theorem 8.1: the constant `c` appears only in the "Equivalently" sentence; state the gap for
    the generator `L_{eps,V}` with Neumann condition explicitly.
26. `eq:chain`: the sum "over `e = ij`" should read "over arcs `e` incident to `i`, with `j` the other
    endpoint of `e`"; with doubled edges the present notation is ambiguous.
27. Proof of Theorem 8.2: `Lambda_D` is used in `eq:val-var` before it is named; the definition of the
    slice average is repeated from `eq:s8-slice`; three kinds of `a` (`a`, `a^{(delta)}`, `a^{eps,delta}`)
    and two alphabets for test vectors (`v`, `upsilon`).
28. After Theorem 8.2: "valley-indicator spectral measures converge to `(1/6) delta_0 + (5/6) ...`"
    — these are the normalised spectral measures.
29. Section 9: the gap `eq:sixgap` is stated only for `lambda_1`; the full list of small eigenvalues
    is available from the quoted characteristic polynomial and would make the comparison with
    Section 6 sharper.
30. Section 9: "(about `0.5%` of `|E_min|` ...)" — the relevant comparison for the Arrhenius regime
    is `Delta E/eps`; the parenthesis can be shortened.
31. Appendix A, standing conventions: "of this section" should be "of Section 8"; state that
    `kappa` may depend on `R_0` in Lemmas A.5--A.6, where `R_0` is still free.
32. Lemma A.1: rename the manifold (`N^m` collides with `N`).
33. Lemma A.3: part (i) holds without `beta >= 1`.
34. Lemma A.4: list all conditions defining `eps_1` in the statement.
35. Lemma A.6: say that `bar u_k(r_0)` is the trace on the inner boundary of the horn.
36. Lemma A.8(ii): the Holley--Stroock ratio is `kappa_1^2`, not `kappa_1` (harmless).
37. Lemma A.10, Step 1: `theta_e <= |xi|/s` uses `tan theta_e = |xi|/s`; Step 2 uses `r <= 1`.
38. Appendix B, paragraph beginning "Under the signed automorphism group `G`": the sentence is
    ungrammatical ("`(|H| = 60)` preserving `+-C_6`"); define `G` and `H` in a displayed sentence.
39. Appendix B, quartic points: "placing all four roots in the open torus" — for the two non-real
    energies the points lie in the complexified torus `z_j w_j = 1`, not on `|z_j| = 1`; and
    "two are complex conjugate" — the non-real roots of `t^4 - 26 t^2 - 343` are purely imaginary.
40. Appendix B, isolation argument: break the long sentence; note that `F` is quadratic in the
    affine chart, so `l^T F(p + t v) = c t^2` is exact.
41. Bibliography: [strogatz] lacks volume/article number and the key is misleading for a
    six-author paper; [lms] lacks the volume year; entries are in neither alphabetical nor
    citation order; the companion [rudd] is a preprint on which the "optical" terminology depends
    — one sentence making Section 3 self-contained already exists and is welcome.
42. The source carries per-theorem formalisation annotations that do not render in the PDF. If a
    machine-checked development exists, a sentence in "Computational verification" stating its
    coverage would be valuable to readers; if not intended for readers, no action is needed.

## 6. Recommendation

**Minor revision** (with the revised version returned to the referee).

Justification. The results are, as far as I can check, correct: I verified the explicit algebra
independently, read every proof, and traced the constants of Appendix A, which is the technically
demanding part and is carefully written. The work is original in its combination of an exactly
solvable frustrated landscape, a singular Laplace law, and a rigorous barrierless Markov reduction,
and it is candid about what it does not prove. The requested changes do not require new
mathematics: the principal theorem should be restated in its stronger fixed-`delta` form (Major 1),
the capacity theorem should be formulated for the sets on which the Markov theorem actually uses
it (Major 2), the general-`d` Markov claim should be either proved or demoted (Major 3), and the
scope, robustness and literature context should be made explicit (Major 4--5). The compressed
proofs of Sections 2--7 need the small completions listed in Major 6, and the notation needs a
pass. I would regard the paper as acceptable once these are done; if the authors choose to carry
the general-`d` Markov theorem through, the paper would be materially stronger.
