# Referee report: "Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators"

Manuscript: `papers/conference-noise-metastability` (`main.tex`, `body.tex`; rendered `main.pdf` consulted for layout and Figure 1 only).

Basis of this report. I read only the manuscript. I did not open the `verification/` directory, the Lean
development, or any other file, so every statement the paper delegates to those bundles is assessed here
only as far as I could re-derive or re-compute it myself. I used no web access; statements about what cited
papers contain (the Moessner--Chalker equation, the Holmes-Cerfon equations, the Hsu theorem, Michel's
Theorem 7.1, Kuwae--Shioya Theorem 2.4) are therefore unverified by me, and literature suggestions below
are given from memory and should be checked by the author. I wrote three short independent numerical
scripts (NumPy/SciPy) as referee sanity checks; what they confirmed is stated in Section 3.

---

## 1. Summary and claimed contribution

The paper studies the overdamped Langevin dynamics `dX = -grad E dt + sqrt(2 eps) dW` of identical Kuramoto
phase oscillators whose coupling matrix is a symmetric conference matrix `C` (`C^2 = (n-1) I`), modulo
common rotation, in the small-noise limit.

For `n = 10` (Paley(9) matrix) the claims are:

1. (thm:graph) The set of global minimizers is exactly a union of fifteen closed geodesic circles through
   six binary states; as a graph it is the doubled `K_6` (thirty open arcs, six vertices).
2. (thm:bridge) Along the arc joining two binary eigenvectors of a conference matrix of any order, the
   Hessian spectrum is given in closed form by the singular values of the off-diagonal block of the
   associated cut; for `n = 10` the normal Gaussian volume is `w(tau) = (2 pi)^4 / (96 sqrt2 sin^3 2tau)`,
   which is non-integrable at the vertices.
3. (lem:comparison, thm:mass) At a vertex the Hessian kernel is four-dimensional and the effective
   potential is an explicit nonnegative quartic `Q(u) = (13 p_2^2 - 20 p_4)/8` vanishing exactly on the
   five ground-state lines. A singular Laplace argument gives `Z ~ K eps^{7/2} sum_i e^{-V(s_i)}`, so the
   Gibbs measure concentrates on the six vertices, not on the arcs (which carry `O(eps^4)`).
4. (thm:cap, thm:time) The capacity between vertex neighbourhoods is `eps^5` times the energy of a
   resistor network on the doubled `K_6` with conductance `g = sqrt(30) pi^4 / 96` per arc, and the mean
   hitting time from the capacitary boundary law is `~ eps^{-3/2} K / (10 g)`.
5. (thm:general) The same mass, capacity and hitting-time asymptotics for any smooth potential on a flat
   torus whose zero set is a geodesic graph with nondegenerate quartic junctions of soft dimension `d > 2`;
   timescale `eps^{-(d+2)/4}`.
6. (thm:poincare, thm:markov) A local Poincare inequality on a junction neighbourhood with constant
   `C delta^2 / eps`, uniform for `eps <= c_0 delta^4`, and from it `L^2(mu_eps)` resolvent convergence and
   convergence of finite-dimensional distributions of the stationary, valley-coarse-grained process on the
   time scale `eps^{-3/2}` to the reversible six-state chain with rates `g_{e,V} / (K e^{-V(s_i)})`.
7. (thm:six-census, Section 9) For `n = 6` an exact algebraic census of critical points (degree 252 = 60
   boundary + 192 interior; 132 real, all Morse), twenty global minima joined by thirty index-one saddles
   in the dodecahedral graph, and hence, via Michel's theorem, Eyring--Kramers asymptotics for the twenty
   small eigenvalues.

The headline is the contrast: order six is classical Arrhenius metastability, order ten is barrierless,
entropically driven, polynomially slow switching with explicit constants.

## 2. Significance and scope; positioning against the literature

**Significance.** The order-ten example is, in my view, a very nice one. It is a completely explicit,
low-dimensional, analytic gradient system in which (i) the ground state is a connected graph, (ii) the
harmonic (Hwang-type) weight on the ground-state set is non-integrable, (iii) the selected states, the
mass constant, the conductance and the time scale are all computed, and (iv) a Markov-chain limit is
proved, not merely a hitting-time estimate. The local Poincare inequality at a quartic junction, with the
`d > 2` Hardy/Muckenhoupt threshold appearing for the same reason as the Laplace integrability threshold,
is the technically most interesting part and is likely to be reusable. The order-six census is a
satisfying exact companion. The scope is narrow (one matrix of order ten, one of order six, plus an
abstract local theorem whose only verified instance is order ten; the paper itself records that Paley(25)
leaves the hypotheses), and the paper says so. For a mathematical-physics journal this is an acceptable
scope provided the proofs are brought up to the standard of the claims (see Sections 3 and 5).

**Positioning: what is done well.** The paper is unusually careful about what it does *not* prove: no
path-space convergence, no pointwise starts, no exponential holding times, a one-sided spectral bound,
the possible existence of higher-energy traps, the non-certified status of the numerical value of `K`.
The attribution of the `d > 2` / `d = 2` dichotomy to Moessner--Chalker mode counting is generous (it
would have been easy to present the threshold as new). The comparison with sticky-sphere landscapes and
with Hsu's narrow-tube theorem identifies the right neighbours and states the difference accurately in
kind (geometry prescribed versus emergent from one smooth potential). The closing paragraph of Section 8
correctly explains why a Post--Simmer-type argument would need more than is available.

**Positioning: what is missing.** Several directly relevant bodies of work are not cited. None of them
pre-empts the results as far as I can tell, but the paper currently reads as if the techniques were
assembled from scratch.

- *Resolvent approach to metastability.* Theorem thm:markov is, in substance, the verification of a
  resolvent-equation criterion for convergence of finite-dimensional distributions. Landim, Marcondes and
  Seo ("A resolvent approach to metastability") formulate exactly such a criterion and prove its
  equivalence with metastable convergence of the order process; the Beltran--Landim martingale/trace-process
  framework is the natural home of open problem 1. The paper should say how its statement relates to
  theirs (it may be that part of the proof of thm:markov can be replaced by a citation, or that their
  theorem upgrades the conclusion).
- *Degenerate critical points in Eyring--Kramers theory.* Berglund and Gentz ("The Eyring--Kramers law for
  potentials with nonquadratic saddles") treat quartic and more singular wells and saddles by the same
  capacity method, with `eps`-power prefactors arising from non-Gaussian Laplace integrals. The present
  setting (a zero-energy bottleneck, degenerate wells) is different, but this is the closest prior use of
  quartic normal forms in the potential-theoretic approach and must be compared.
- *Gibbs measures on degenerate minimum sets.* Hwang's "Laplace's method revisited" gives the classical
  limit (weight `det H_perp^{-1/2}` on a minimum manifold). The paper's phrase "the formal harmonic measure
  on the graph is non-integrable" is precisely the failure of Hwang's hypothesis and should be framed so.
- *Diffusions forced onto a manifold / onto a graph.* Katzenberger; Fatkullin--Kovacic--Vanden-Eijnden
  (reduced dynamics of stochastically perturbed gradient flows, where the drift `eps grad log w` along the
  minimum manifold appears); Freidlin--Wentzell diffusion on graphs; and the entropic-barrier /
  Fick--Jacobs literature. The one-dimensional operator `w^{-1} (w f')'` implicit in thm:cap is exactly
  the reduced generator of that literature; the new feature here is the vertex condition.
- The weighted Poincare tools are attributed to Bakry--Emery; the statements actually used (strongly
  log-concave measure on a convex Euclidean domain; on a geodesically convex spherical cap with Neumann
  boundary) are closer to Brascamp--Lieb and to the Bakry--Emery criterion on manifolds with convex
  boundary; a precise reference should be given.

**Self-citation and vocabulary.** The words "optical", "transmission eigenvalues", "optical exchange
spectra" (title of Section 3, thm:bridge, eq:opticalresistance) are never defined in this paper; they
refer to the author's Zenodo preprint. As written, Section 3's title promises an identification
("Transmission eigenvalues are relaxation eigenvalues") of which only one side is defined. Either define
the optical object in two sentences or rename the section in terms of the cut spectrum.

**Minor overstatement.** The introduction says the six/ten dichotomy "has an elementary arithmetic cause".
The arithmetic (`n ell` integer) explains only why binary states cannot saturate the spectral bound at
order six; that the order-six landscape is Morse with isolated minima is the content of the appendix, not
of the arithmetic.

## 3. Correctness

Overall finding: I found **no error in any stated exponent or constant**, and no step that I believe to
be false. The algebraic and Laplace-type parts (Sections 2--6) are complete or nearly so. The proofs of
thm:general, thm:poincare and thm:markov are correct in outline as far as I can reconstruct them, but
they are written as dense sketches and several steps need to be supplied before the theorems can be
regarded as proved on the page. Details follow.

### thm:graph (ground-state graph)

Verified by hand: the spectrum of `2 A_rook - J + I` and of the bordered matrix; the description
eq:additive of the positive eigenspace; `B^T B = 12 I - 2 J`, `P_+ = B B^T / 12`,
`C = B B^T / 2 - 3 I` (also numerically); the identity
`(u+v+w)(1/u+1/v+1/w) - 1 = (u+v)(v+w)(w+u)/(uvw)`; the mixed second-difference argument, the
two-values-per-list conclusion, the centred rectangle, and the reduction of the apex constraint to a
quadrature combination of one row sign and one column sign; pairwise intersections of circles from
independence of any five columns of `B`. The proof is terse but complete. Two small points: (i) the case
"array depends on only one direction" silently includes the constant array, which is excluded because
`3u = 1` is not unimodular; say so. (ii) The fact, used repeatedly later, that each circle is a *closed
geodesic* (phases are `+tau` on the agreement set and `-tau` on the disagreement set for all `tau`) is
only mentioned in passing in Section 4; it belongs in the statement or proof here.

### thm:bridge (Hessian along an arc)

Verified by hand: the row-sum identities `A 1 = ell 1`, `R 1 = 0`, etc.; the form `ell I - W` of the
switched Hessian; `A^2 + R R^T = ell^2 I`, `A R = -R B`; the `2 x 2` blocks and eq:rates; the
multiplicity count via `tr W = 0`; eq:wgeneral; for `n = 10` the block `J_4 - I_4`, `h_j = 8/9`, `k = 3`,
`sqrt(det H_perp) = 96 sqrt2 sin^3 2tau`, the speed `v = sqrt(48/5)` and length `L = 2 sqrt15 pi / 5`.
Verified numerically: the full Hessian spectrum and `sqrt det` at two values of `tau`. No gap. The
citation of Halmos is decorative; the proof is self-contained.

### lem:comparison and the quartic eq:quartic

Verified by hand: `M^T M = 3 I + J`; `(3I+J)^{-1} = (I - J/8)/3`; `U_eff = (3/4) |P_- x^{o2}|^2 + O(|x|^6)`
(the cubic imaginary part is removed by `y(x) = P_- x^{o3}/6 + ...`, so the sextic remainder is right);
`3 |P_- b|^2 = (13 p_2^2 - 20 p_4)/8`; the zero set (five lines through permutations of `(4,-1,-1,-1,-1)`)
and its identification with the ground-state lines; the normal Hessian `100 I`; the cross-check
`(5/9) s^2` against the small-angle limit of `lambda^-`. Verified numerically: `U_eff / Q -> 1` with
relative deviation `O(|x|^2)`. The Taylor argument for `|R| <= C |x|^4 dist^2` (using that `R` and
`grad R` vanish on the lines, and that the nearest point on a line through the origin is no longer than
`x`) is correct, and eq:compare follows.

### thm:mass (noise-induced selection) -- exponents and constant

Verified: the scaling `x = eps^{1/4} X`, `Y = eps^{1/2} Z` gives exponent `4/4 + 5/2 = 7/2`; the Gaussian
factor `(pi/3)^{5/2}` from the fast Hessian `6 I`; the Jacobian `9`; the polar form eq:Kpolar (radial
integral `1/(4Q)`); finiteness of `K` (integrand `theta^{-2}` against `theta^2 d theta` on `S^3`);
domination by `e^{-c'(q(X) + |Z|^2)}` via homogeneity; arc tubes `O(eps^4)`; the Gamma(7/2) law from
`Z_{eps/(1+t)} / Z_eps`. Numerically: my own Monte Carlo of eq:Kpolar with the ten caps handled
analytically gives `K = 122.87 +- 0.02`, consistent with the quoted range. No gap. Minor: the sentence
after the theorem about the longitudinal conditional density on a subarc omits the factor `e^{-V}` (it is
correct only at `V = 0`, which the preceding sentence is about, but the claim is phrased generally).

### thm:cap (capacity) -- exponent and constant

Verified: Dirichlet exponent `1 + 8/2 = 5`; the upper bound by a longitudinal profile; the lower bound by
rescaling, weak `H^1` compactness on bounded cylinders, lower semicontinuity and `R -> infinity`;
`int_0^{pi/2} sin^3 2tau = 2/3`; `1/g = 16 sqrt30 / (5 pi^4)`, hence `g = sqrt30 pi^4 / 96 = 5.5576...`;
eq:opticalresistance. The two-sided argument is sound. Points to tighten:

- Upper bound: the existence of a global admissible function that equals `a_i` on the closed ball, equals
  the profile on each tube, and is modified only where `U >= c > 0`, needs one sentence on why the balls
  and truncated tubes cover a neighbourhood of the ground-state set and are mutually consistent on
  overlaps (they are, because arcs are straight through the vertex and the profile is constant near
  `s = delta`).
- Lower bound: the limit `F_e` is in fact equal to `a_i` for all `s < delta`, so the enlargement by `eta`
  is unnecessary; harmless.
- "the normal weight integrated on the `sqrt(eps)` scale converges to `w_e(s) e^{-V}`" should carry the
  prefactor `eps^4` and a statement of uniformity in `s` on the truncated arc.

### thm:time (first-passage law)

Verified: the identity `int u de_{A,B} = D(h,u) = int h e^{-U/eps - V}`; the limit
`K e^{-V(s_i)} / sum_{e ni i} g_{e,delta,V}`; `K/(10 g) = 2.21`; the heuristic decomposition
`eps^{-1} x eps^{-1/2}`. The statement is carefully hedged (capacitary start, `delta` fixed then
`delta -> 0`). The spectral bound eq:gapupper follows from min--max as described; `12` is the correct
Laplacian eigenvalue of the doubled `K_6`. No gap.

### thm:general (quartic junction graph principle)

Verified: all exponent arithmetic (`f/2 + d/4`; `(N-1)/2 - f/2 - d/4 = (d-2)/4`; `(N+1)/2`;
`(d+2)/4`); the angular integrability criterion `d > 2`; the relative error `O(|x|)` under hypothesis (b);
consistency with order ten (`N = 9`, `d = 4`, `f = 5`). The `d = 2` remark is consistent.

Gap (expository, not mathematical): the proof is one paragraph that says "the proof of ... applies". For
a theorem advertised in the abstract, the following should be written out or stated as hypotheses:

- that the graph is embedded with arcs meeting only at vertices, and that near each vertex the zero set of
  `U` is exactly the union of the line germs (this is implied by (b) but is used before (b) is invoked);
- the analogue of eq:compare, which needs uniform positivity of `D^2_{yy} U` near the vertex and the
  two-sided bound `q_i ~ |x|^2 dist(x, L_i)^2` (from the spherical-Hessian hypothesis);
- that the incident arcs lie in the slice `y = 0` so that `y_i = 0` and `U_eff = 0` on `L_i` (true because
  a zero-energy geodesic through the vertex is tangent to the kernel, but it should be said);
- why "edges join distinct vertices" is assumed (loops contribute nothing to capacity, so the conclusion
  would survive; if the hypothesis is only for convenience, say so).

Hypotheses versus use: I found no hypothesis that the proof uses but the statement omits, apart from the
embeddedness point above. "Common dimension `d`" is used only to make all vertices compete at the same
order; the statement could note that otherwise only the vertices of maximal `d` carry mass.

### thm:poincare (local Poincare inequality) -- uniformity in (eps, delta)

I checked every displayed inequality.

- Step 1. Fibrewise strong log-concavity `c_1/(2 eps)`; the bound `|grad_x Phi| <= C |Y|^2` for
  `Phi = U(x + y(x) + Y) - U_eff(x)` (correct: `Phi` and `grad_Y Phi` vanish identically at `Y = 0`);
  variance of `grad_x log mu_x` is `O(1)`; the derivative bound for `bar f`; comparability of the
  `x`-marginal with `e^{-U_eff/eps} dx` with constants independent of `(eps, delta)`. Correct. The
  reduction "it suffices to prove eq:poincare-eff" silently uses `eps <= C delta^2` to absorb the fibre
  term `(2 eps / c_1) int |grad_Y f|^2` into `C delta^2 int |grad f|^2`; this holds in the stated range but
  should be said.
- Core. Correct (`eps^{1/2}` from rescaling).
- Horns. The spherical Bakry--Emery bound, the estimate `d_r U_eff = O(r^3 theta^2)` (I checked the Euler
  derivative argument: `S = x . grad R` and `grad S` vanish on the line and `D^2 S = O(|x|^3)`), the
  variance bound `C / r^2`, eq:horn-deriv, the marginal `rho_k ~ eps^{(d-1)/2} r^{-(d-1)}`, and the Hardy
  constant `r^2 / (d(d-2)) <= delta^2 / (d(d-2))` are all correct, and this is where `d > 2` enters. The
  constant is uniform in `delta` because the weight is decreasing and anchored at `r_0`.
- Exterior rays. Both differential inequalities check (they need `U'/eps >= 2(d+2)/r`, which is what
  `R_0` is chosen for), giving the product bound `4 eps^2 / (c'^2 r^6) <= C eps^{1/2}`.
- Gluing. The overlap lemma is correct as stated (I re-derived the constant `1 + 2/gamma`). Core, horn
  and collar masses are all of order `eps^{d/4}` with constants depending only on `R_0`, uniformly in
  `delta`, so the induction over the finitely many horns is legitimate.

So the theorem, including its uniformity for `delta <= delta_0`, `eps <= c_0 delta^4`, appears correct.
What is missing on the page:

1. The lower bound `Hess_{S^{d-1}} U_eff(r .) >= c_2 r^4` on the caps is introduced as part of the
   *definition* of the caps. It needs a line: the quartic contributes `r^4 Hess q|_S >= 2 c_2 r^4` near
   `omega_k`, and the remainder contributes `O(r^5)` by hypothesis (b).
2. `Var(d_r log mu_{r,k}) <= C/r^2` needs the moment bound `E theta^4 <= C (eps/r^4)^2` under `mu_{r,k}`,
   which follows from the two-sided quadratic bound on the cap and `r^4/eps >= R_0^4`, but is not stated.
3. The Poincare inequality for a `rho`-convex potential on a convex Euclidean ball and on a geodesically
   convex spherical cap *with Neumann boundary* is not literally in the cited Bakry--Emery paper; give a
   reference that covers convex domains.
4. The exterior-ray "anchoring" is a three-line argument compressed into one sentence (Hardy from a
   collar point, average the anchor over the collar, integrate over directions). Write it.
5. The domain `H^1(tilde A)` and the role of the shear (the gradient in sheared coordinates is comparable
   to the true gradient) should be stated once, since Step 1 differentiates in sheared coordinates.

### thm:markov (resolvent and finite-dimensional convergence) -- limit points and order of limits

Checked: the a priori bounds (`|f|_infty <= |g|_infty / lambda`; `eps^{-5} D(f) <= C` uniformly in
`(eps, delta)`); eq:val-var; the limit-point formulation (bounded sequence in `R^6`, identify every limit
point up to `O(delta^2)`, conclude for the whole family, then `delta -> 0`); the Dirichlet-principle
identity `D(phi_eps - tilde phi_eta) = D(tilde phi_eta) - D(phi_eps)`; the passage to the weak limit in
the tube with a uniform transverse tail; the horn estimate
`|bar f_e(delta) - bar f_e(r_0)|^2 <= (int_{r_0}^delta dr / rho_e)(int |bar f_e'|^2 rho_e) <= C delta^4`
(this is exactly the statement that the horn has resistance `O(delta^4)`, and I confirm the general-`d`
version `delta^{d/2}`); the collar estimate `O(eps)`; the matrix inversion with
`lambda M + G_delta >= lambda min m_i`; iteration to polynomials in the resolvent; the Stone--Weierstrass
step (the function `v -> exp(-t(1/v - 1))` is continuous on `[0,1]`); the induction for
finite-dimensional distributions using `u_delta v_delta = (uv)_delta`.

The order of limits is handled correctly and stated accurately: everything is `lim_{delta -> 0}
limsup_{eps -> 0}`; for fixed `delta` the proof identifies the limit only up to `O(delta^2)`, and the
theorem does not claim more. I also confirm the autocorrelation formula `1/6 + (5/6) e^{-12 g t / K}` and
the general-`d` substitutions listed after the theorem.

Gaps to close:

1. *Choice of `tilde phi_eta`.* Two things are needed of it and neither is stated: (a) its longitudinal
   profile must be the one-dimensional minimizer on `[delta + eta, L - delta - eta]` (up to a vanishing
   smoothing error), otherwise `eps^{-5}(D(tilde phi_eta) - D(phi_eps))` does not tend to `0` as
   `eta -> 0`; (b) the displayed limit
   `sum_e g_{e,delta,V} (b_j - b_i)(F_e(L - delta) - F_e(delta))` is obtained precisely because, for that
   profile, `w_e e^{-V} tilde phi_eta'` is the constant `(b_j - b_i) g_{e,delta+eta,V}`. As written the
   reader has to discover this. (Smoothness is unnecessary; the Lipschitz minimizer is admissible.)
2. *The identification `lim_eps bar f_e(delta) = F_e(delta)`.* This is the most delicate step in the
   paper and is given in one sentence. It compares an average over the curved slice `{|x| = delta}`
   (which is part of the boundary of `tilde A`) with respect to iterated conditional measures defined in
   sheared polar coordinates, with a trace on the flat slice `{s = delta}` of the tube chart with Gaussian
   weight. The three ingredients named (FTC in `s`, compact trace, Gaussian tail) are the right ones, but
   one also needs that the conditional weights on the slice, after rescaling by `sqrt(eps)`, converge to
   the normalized Gaussian uniformly on bounded sets, and that the change of chart is smooth with
   controlled Jacobian. This deserves a lemma with a proof.
3. *Which measure defines `bar f_e`.* Theorem thm:poincare works with the model measure
   `e^{-U_eff/eps} dx`, whereas here `bar f_e` is "the iterated conditional expectation" and `rho_e` is
   given only up to comparability. The step `|m_{e,0} - a_i|^2 <= C Var_{mu_i}(f)` is true either way (by
   Jensen and comparability of densities), but the text should fix one definition and say which property
   is used.
4. *Uniformity in `delta`.* The constants in the horn and collar estimates must be independent of
   `delta` for the final `O(delta^2)`; this is true (same reason as in thm:poincare) but is not asserted.
5. *Statement.* The theorem defines convergence of finite-dimensional distributions of
   `pi_delta(X)`, a process with values in `{0, 1, ..., 6}`; it would be cleaner to state explicitly that
   the probability of observing the value `0` at any of the finitely many times tends to zero, which is
   what the proof shows.

A remark that could strengthen the paper at no cost: the semigroup convergence implies that the spectral
measures of the six valley indicators concentrate at `0` and at `12 g / K` (as the paper notes). Since the
limiting Gram matrix of the projected indicators has rank five, this yields *existence* of at least five
eigenvalues (with multiplicity) of `-L_{eps,0}` in every window `eps^{3/2}(12 g/K - eta, 12 g/K + eta)`
for small `eps`. Combined with eq:gapupper, open problem 2 is then exactly the exclusion of *additional*
smaller eigenvalues. This is a sharper formulation than "the bound is one-sided".

### thm:six-census and Section 9

Verified by hand: `C_6^2 = 5 I` (row checks); the boundary analysis (supports disjoint; no singletons;
exclusion of `(2,3)`, `(2,4)` by the two-plus/two-minus ratio pattern; invertibility of the `(3,3)`
off-block from `R R^T = 5 I - A^2`; exactly two admissible `T` for each pair `S`, hence thirty boundary
points); the ampleness argument for zero-dimensionality; the Bezout number `252`; the energy of the
representative minimum; `a^2 + b^2 = 1`; `f(a) = 0`; the roots of `t^4 - 26 t^2 - 343`; the Euler
characteristic check; the sum-of-squares formula on the invariant 2-torus and the trapping argument for
the descending branches; the dodecahedral Laplacian spectrum; the Witten-Laplacian conjugation and the
normalization of `kappa`.

Verified numerically (independent of the paper's bundles): the slice formula and invariance of the
2-torus; the saddle (gradient zero, energy, eigenvalue `2a - 2`, determinant factorization `13.0466...`);
`det H_m = 9`; `min_phi E(0, phi) = E_s`; `kappa = 0.03088`; a multi-start Newton search (forty thousand
starts) finds exactly 132 real critical points modulo rotation with precisely the stated energies,
multiplicities and Morse indices, all nondegenerate; steepest descent from the thirty saddles produces a
cubic graph on twenty minima with thirty edges and the dodecahedral Laplacian spectrum. This is evidence,
not proof, but it agrees with every number in the theorem.

Not verified by me (delegated by the paper to its symbolic bundle): rank nine and the nonzero quadratic
obstruction at each of the thirty boundary points; that the 192 listed interior points are pairwise
distinct; `|G| = |H| = 60`; the isomorphism with `G(10,2)`.

Comments on the argument:

- The logical structure is sound and more robust than the text suggests. Once zero-dimensionality is
  known, one needs only: boundary multiplicity *at least* two at thirty points, and 192 *distinct*
  interior solutions. Then `60 + 192 = 252` forces boundary multiplicity exactly two, every interior
  point reduced, and no further solutions. Reducedness of the interior points, and hence the Morse
  property of the 132 real ones, then comes for free and need not be certified separately. I recommend
  restructuring the proof this way; it shrinks the computational trust base to (i) isolatedness and
  multiplicity `>= 2` at the boundary and (ii) distinctness.
- "irreducible over `Q(i)`, so all thirty orbit points per root are distinct" is a non sequitur as
  written. Irreducibility transports statements between the four roots by Galois conjugation; it does not
  by itself give an orbit of size thirty. State the stabilizer (order two) for one root and then invoke
  conjugacy.
- The multiplicity argument (Lyapunov--Schmidt with `ell^T dF(p) = 0`) is correct in form; say explicitly
  that the nine remaining equations have invertible Jacobian in the nine remaining variables, which is
  what rank nine plus the choice of `v` gives.
- Michel's theorem: I could not check the theorem number or hypotheses. The paragraph invoking it is a
  single ungrammatical sentence ("Because all 20 minima ..., there are no higher-energy local minima, and
  ... (verifying ...), conjugating ... gives ..."). Split it, state Michel's hypotheses, and verify each.

## 4. Exposition and organization

**Strengths.** The architecture is clear and well motivated: geometry, Hessian along arcs, junction normal
form, mass, capacity, time, abstraction, mixing, contrast case. The introduction states the result and
its limits without inflation. Several passages are excellent: the three-line derivation of `Q` via
`x^{o2} = M(u^{o2}) + 2b`; the remark that `13/20` is forced by `S_5` symmetry and the five null lines;
the cross-check of the horn Hessian against the small-angle Hessian of thm:bridge; the heuristic reading
of the exponent `3/2` after thm:time; the opening paragraph of Section 8 explaining why the untruncated
limit measure has no gap and why truncation at `delta` restores one; the explicit disclaimers attached to
thm:time, thm:markov, eq:gapupper and the numerical value of `K`.

**Friction.**

1. *Compression.* Nine theorems, including a full metastability programme and an algebraic census, in
   twenty pages. Sections 2--6 survive this; Sections 7--8 and parts of the appendix do not. The proofs
   of thm:poincare and thm:markov are each a single very long paragraph per step, with constants,
   definitions and limits interleaved. They need to be broken into numbered lemmas (fibre reduction; horn
   radial inequality; exterior rays; gluing; horn-to-tube trace matching; limit equation).
2. *Notation overload.* The following symbols carry several unrelated meanings, sometimes within one
   proof: `g` (arc conductance; test function in thm:poincare; resolvent datum in thm:markov; the round
   metric `g_{S^{d-1}}`); `R` (cut block; remainder `U_eff - q`; cylinder radius; `R_0` both the core
   radius and the chain resolvent `(1-Q)^{-1}` in the same proof; `R_e` resistance; `R_eps` resolvent);
   `M` (incidence matrix; `diag(m_i)`; Moessner--Chalker mode count; calligraphic `M` the ground-state
   set); `C` (coupling matrix; generic constant; caps `C_k`; capacity); `Q` (quartic, calligraphic;
   chain generator); `h` (equilibrium potential; cut eigenvalues `h_j`; test vectors `h^{(r)}`; the
   semiclassical parameter); `A`, `B` (cut blocks; sets; the matrix of binary states; `A(x)`; `B_H`);
   `L` (arc length; generator; calligraphic `L` the null lines); `s` (binary vectors; arclength; the
   six-tuple `s = (r_1, ...)`); `tau` (arc parameter; hitting time); `pi` (the number; the stationary
   law; the valley index `pi_delta`); `delta` versus `delta_f`; `K` versus `K_5`, `K_6`. This is the
   single largest obstacle to checking Section 8.
3. *Undefined "optical" vocabulary* (see Section 2 above).
4. *Abstract.* "with explicit rates" can be read as convergence rates, which are not proved; "the same
   ... timescale" for the general theorem is `eps^{-(d+2)/4}`, not `eps^{-3/2}`; the Markov-chain sentence
   omits that the statement concerns the stationary process coarse-grained to junction neighbourhoods in
   an iterated limit. The abstract is otherwise accurate.
5. *Computational evidence.* The section "Computational verification" is a list of file names. For a
   journal, the scripts need a permanent archived identifier, and the text should say for each theorem
   exactly which sub-claims rest on computation (at present this is clear for the appendix, less so for
   Sections 2--4, where everything I checked is in fact provable by hand in a few lines and the paper
   mostly does so).
6. *Tone.* The final sentence of Section 10 and the acknowledgment citing a social-media post are a
   matter for the editor; in a research article I would drop the aphorism.

## 5. Comments

### Major comments

1. **Write out the proofs of thm:poincare and thm:markov as a sequence of lemmas.** Specifically supply:
   the spherical-Hessian lower bound on the caps including the remainder; the fourth-moment bound behind
   `Var(d_r log mu_{r,k}) <= C/r^2`; a correct reference for the Neumann Poincare inequality on convex
   Euclidean and spherical domains; the exterior-ray anchoring argument; the explicit use of
   `eps <= C delta^2` in Step 1; and uniformity in `delta` of every constant used later in thm:markov.
   I believe all of these are true; none is currently on the page.

2. **Close the horn-to-tube matching in thm:markov** (`lim_eps bar f_e(delta) = F_e(delta)`). State and
   prove it as a lemma, fixing which conditional measures define `bar f_e`, and handling the curved slice,
   the change of chart and the convergence of the rescaled conditional weights.

3. **Specify the test function `tilde phi_eta` in thm:markov** as the one-dimensional harmonic profile and
   show where its optimality is used (both in the Dirichlet-principle step and in evaluating the limit of
   the pairing).

4. **Expand the proof of thm:general** to a self-contained argument or restrict its claim. State
   embeddedness, the local structure of the zero set, the analogue of eq:compare, and the role of each
   hypothesis. Since the abstract advertises this theorem and the Markov-chain extension to general `d` is
   asserted only in a remark after thm:markov, decide whether the general Markov-chain statement is a
   theorem (then state and prove it) or a remark (then say "we expect" or give the substitutions as a
   proof sketch explicitly labelled as such).

5. **Literature.** Add and discuss the resolvent approach to metastability (Landim--Marcondes--Seo) and
   the Beltran--Landim framework; Berglund--Gentz on non-quadratic critical points; Hwang on Gibbs
   measures on degenerate minimum sets; and the reduced-dynamics / diffusion-on-graphs literature
   (Katzenberger; Fatkullin--Kovacic--Vanden-Eijnden; Freidlin--Wentzell). State precisely what is new
   relative to each. In particular, check whether the Landim--Marcondes--Seo equivalence upgrades
   thm:markov to convergence of the order process in their sense, which bears on open problem 1.

6. **Notation.** Remove the overloads listed in Section 4, item 2, at least for `g`, `R`, `R_0`, `M`, `Q`,
   `h` and `C`.

7. **Appendix.** Restructure the census proof around the counting argument (zero-dimensional;
   multiplicity at least two at thirty boundary points; 192 distinct interior points; hence equality and
   reducedness everywhere). Repair the "irreducible, so distinct" inference. State Michel's hypotheses and
   verify them in separate sentences. Give the supplementary computations a citable archive.

### Minor comments

1. Abstract: "with explicit rates" -- say "with explicit jump rates". "the same selection, conductances
   and timescale" -- say "the analogous".
2. Section 1, after eq:generator: say once that `L_{eps,V}` corresponds to
   `dX = -grad(U + eps V) dt + sqrt(2 eps) dW`, so that time units are unambiguous for `K/(10 g)`.
3. Section 1: "does not fall under unsigned expander synchronization" -- one clause on what that result
   says would help non-specialists.
4. Section 1: "elementary arithmetic cause" -- soften (see Section 2 of this report).
5. Section 2, before thm:graph: "Orient the six vectors as `s = (r_1, r_2, r_3, -c_1, -c_2, -c_3)`" uses
   `s` for a six-tuple of vectors and then `s_alpha` for its entries and `s, t` for a pair in thm:bridge.
6. thm:graph, proof: mention explicitly that the constant array is excluded; state that each circle is a
   closed geodesic in the flat quotient.
7. thm:graph, statement: "The energy is `-15` throughout" -- add "and nowhere else", since that is what
   is proved and used.
8. thm:bridge: the statement should say `sin 2tau != 0` also for the multiplicity count when some
   `h_j = 1` (then `lambda_j^-` vanishes at `tau = 0` only, consistent, but worth a word). Define
   "transverse Gaussian volume per unit arc length" by a formula, including the `eps^{(n-2)/2}` it
   multiplies.
9. After thm:bridge: "at a binary endpoint three additional eigenvalues vanish quadratically" -- in
   arclength; say so.
10. Section 4, first paragraph: "by orienting each partition to contain the distinguished label" is hard
    to parse; say that each of the ten coordinates is a balanced partition, whose block containing the
    distinguished label is that label together with a pair `ab`.
11. Section 4: "the quartic core carries zero resistance at leading order" is asserted before capacity is
    defined. The precise statement, used later, is `int_0^delta ds / w_e = O(delta^4)`; put it in
    Section 5.
12. eq:K: the symbol `q(x)` is used before lem:comparison defines it in the reading order of some
    readers (it is defined in the lemma just above; fine), but `ker D^2 U(s_i)` should be `ker` in the
    quotient, as the text then clarifies.
13. thm:mass, proof: "vertex mass `K eps^{5/2 + 4/4}`" -- write `eps^{7/2}`.
14. After thm:mass: add `e^{-V}` to the longitudinal conditional density for general `V`.
15. eq:variational: say that `H^1` means `H^1` of the quotient torus and that the infimum is attained.
16. thm:cap, statement: "the sequential limit as `delta -> 0`" -- note the rate
    `g_{e,delta,V} - g_{e,V} = O(delta^4)`, which is used implicitly in thm:markov.
17. thm:time: define `H^1`-regularity and existence of `e_{A,B}` as a measure (it is a nonnegative
    distribution supported on `partial A`); a reference suffices.
18. Paragraph on the low spectrum: "Both convergences are uniform on the unit sphere in `R^6` by
    polarization" -- the norm convergence also uses that harmonic extensions are bounded by `max |a_i|`.
19. Numerical paragraph: give the estimate as a value with an uncertainty instead of a range, and say
    how the caps are treated; my independent estimate agrees.
20. thm:general, hypothesis (b): "spherical Hessian is positive normal to every zero direction" --
    "positive definite on the tangent space of `S^{d-1}` at each zero direction".
21. thm:general, statement: "disjoint small ambient vertex balls within the local geodesic-distance
    regime" is undefined; say "of radius `delta` less than the injectivity scale at which arcs through
    the vertex are straight segments".
22. After thm:general: the Paley(25) remark rests entirely on the supplementary search; mark it as a
    computational observation.
23. Section 8, first paragraph: "hence the unbounded limit measure has zero spectral gap" -- add the
    one-line test-function argument (radial functions supported far out along a horn).
24. Definition of `tilde A_i^delta`: note that `delta_f` stays fixed while `delta -> 0`, so the set is a
    thin cylinder in `x` and thick in `y`; a reader expects a ball.
25. "Theorems thm:mass--thm:general hold verbatim with `tilde A` in place of `A`" -- for the lower bound
    of thm:cap one must also check the collars lie in `tilde A`; one sentence.
26. thm:poincare, statement: `c` (the Neumann gap constant) and `C` are related by `c = 1/C`; no need
    for both.
27. thm:poincare, horn step: "`Ric = (d-2) g > 0` for `d > 2`" -- only `Ric >= 0` is used here; the place
    where `d > 2` is essential is the Hardy constant. Avoid suggesting otherwise.
28. thm:markov, statement: `g = (g_1, ..., g_6)` clashes with the conductance `g` appearing in the same
    theorem's corollary.
29. thm:markov, proof: "`R_0 = (1 - Q)^{-1}`" reuses the core radius `R_0` from a few lines earlier.
30. After thm:markov: "the valley-indicator spectral measures converge" -- specify the rescaling of the
    spectral variable by `eps^{-3/2}` and the iterated limit.
31. Kuwae--Shioya paragraph: their framework requires a specified notion of convergence of Hilbert
    spaces; say which identification maps are meant, or weaken "fits the framework" to "is analogous to".
32. Section 9: "the generalized Petersen graph `G(10,2)`" -- fine; add "(the dodecahedron graph)" at
    first use in the abstract's language, which says "dodecahedral pattern".
33. Section 9: "(about `0.5%` of the depth ...)" -- depth relative to what reference level?
34. Appendix, eq:six-field: say why the `i = 0` equation is redundant (the sum over `i` of the left-hand
    sides vanishes identically by symmetry of `C_6`).
35. Appendix: "anti-automorphism coset `H` modulo `{+-I}` (`|H| = 60`)" -- define (signed permutations
    conjugating `C_6` to `-C_6`).
36. Bibliography: the entry keyed `strogatz` (Abdalla et al.) lacks volume and pages; the Hsu preprint
    and the author's own Zenodo preprint are unrefereed and are relied on only for context, which is
    acceptable; Halmos is not needed for the proof and could be cited as "cf.".
37. Section 10: delete or move the closing aphorism.

## 6. Recommendation

**Major revision.**

Justification. The results are interesting, sharply stated and, as far as I can determine, correct: I
re-derived every exponent and constant in thm:graph, thm:bridge, lem:comparison, thm:mass, thm:cap,
thm:time and thm:general, reproduced `K`, `g`, `kappa` and the complete order-six census numerically, and
checked each displayed inequality in thm:poincare and each limit in thm:markov without finding a false
step. The paper is also commendably precise about the boundaries of its claims.

However, the two theorems that carry the main dynamical statement (thm:poincare and thm:markov), and the
general theorem advertised in the abstract (thm:general), are presently proved at the level of a detailed
sketch. A referee can reconstruct the missing steps, but a reader should not have to, and at least one
step (the horn-to-tube trace matching in thm:markov) is delicate enough that it must be written out before
the theorem can be called proved. The positioning also omits the most closely related methodological
literature (the resolvent approach to metastability; Eyring--Kramers theory at non-quadratic critical
points; classical results on Gibbs measures on degenerate minimum sets and on reduced dynamics along
minimum manifolds). Finally, the notation needs a systematic clean-up.

None of this requires new mathematics as far as I can see; it requires roughly doubling the length of
Sections 7--8, restructuring the appendix proof, and a fuller literature discussion. I would expect to
recommend acceptance of a revision that does this, and I would be glad to see it again.
