# Cold referee report 5: `conference-noise-metastability`

Manuscript: *Noise Chooses Six States: Barrierless Switching of Ten Kuramoto
Oscillators* (`main.tex` + `body.tex`, December 2026, 40 pages), with
`README.md`, `verification/README.md`, `verification/EVIDENCE.md` and the
evidence programs. Read cold, from the standpoint of the potential-theoretic
approach to metastability. Locations are labels or `body.tex` line numbers.

What I did: read `body.tex` in full, including both appendices; recomputed the
constants independently; read the simulation source, data and figure script;
ran `python3 verification/verify.py --check` (passes; no file changed); checked
the cited statements listed in Section 3.4 against the sources. I did not
rebuild the Lean companion and did not run `make verify-sources`.
`main_illustrated.tex` inputs the same `body.tex`; it differs only in page
style (coloured running head, abstract on a title page), has no extra figures,
and has the same page count.

## 1. Summary and contribution

The paper studies the overdamped Langevin dynamics `dX = -grad(U + eps V) dt +
sqrt(2 eps) dW` on the quotient torus `T^10/S^1`, where `U` is the Kuramoto
energy of the order-ten (Paley(9)) conference matrix shifted to have minimum
zero. The zero set of `U` is not a finite set of wells: it is a connected graph
of thirty geodesic arcs joining six binary configurations (doubled `K_6`,
Theorem `thm:graph`). There is no energy barrier. The claims are:

1. Selection (`thm:mass`). `Z ~ K eps^{7/2} sum_i e^{-V(s_i)}`, the Gibbs
   measure converges to the six vertices, and `U/eps` converges in law to
   Gamma(7/2, 1). The vertices win because three of the eight transverse
   Hessian eigenvalues vanish there and the effective potential is a quartic
   `q` that vanishes only on the five lines of incident arcs; vertex mass
   `eps^{7/2}` beats arc mass `eps^4`.
2. Capacities (`thm:cap`). `eps^{-5}` times the Dirichlet minimum with
   prescribed values on vertex neighbourhoods converges to the energy of a
   resistor network, with arc conductance the reciprocal of
   `int e^V / w ds`, `w` the transverse Gaussian volume; at `V = 0` the full
   conductance is `g = sqrt(30) pi^4 / 96`.
3. Times (`thm:time`). For the capacitary start, `eps^{3/2} E tau_B` converges
   to mass over capacity.
4. Local equilibration and the chain (`thm:poincare`, `thm:general-markov`,
   `thm:markov`). A Poincaré inequality on a junction neighbourhood of fixed
   radius `delta` with gap of order `eps/delta^2`, then `L^2(mu)` resolvent,
   semigroup and stationary finite-dimensional convergence of the valley index
   on the timescale `eps^{-3/2}` to the reversible chain with rates
   `g_e / m_i`.
5. A general version (`thm:general`) for graphs of geodesic zero-energy arcs on
   a flat torus meeting at quartic junctions with `d > 2` soft directions,
   with exponents `f/2 + d/4`, `(N+1)/2`, `(d+2)/4`.
6. A contrasting order-six model (`thm:six-census`, Section `sec:six`): exact
   census of 132 Morse critical points, twenty minima on the dodecahedral
   graph, and an Eyring–Kramers spectral gap through Michel's theorem.

The conceptual contribution is a fully worked instance of metastability without
an energy barrier in a smooth potential, where the "wells" are singular points
of a degenerate minimum set and the "saddles" are the regular parts of that
set. The technical contribution I value most is the local Poincaré inequality
at a quartic junction, obtained by a core / horn / exterior decomposition with
a weighted Hardy inequality along the horns, and the device in Steps 4–6 of the
proof of `thm:general-markov` that removes the mouth error `O(delta^{d/2})` by
comparing two radii.

## 2. Significance and scope

The regime is genuinely outside the Eyring–Kramers framework of
Bovier–Eckhoff–Gayrard–Klein and outside the narrow-tube setting with
prescribed geometry. Mass, capacity and the Markov generator are obtained with
sharp constants, and the dichotomy `d > 2` versus `d = 2` is identified with
the correct mechanism in two places (finiteness of the vertex mass, and the
local gap beating the hopping rate). That is a publishable result.

The scope is narrower than the title and the phrase "general principle"
suggest, in four respects that the paper mostly states itself.

1. Mode of convergence. Only the stationary process and its
   finite-dimensional distributions are treated, in `L^2(mu)`. No pointwise
   start, no exponential law of holding times, no path-space statement. The
   hitting-time theorem is for the capacitary start only.
2. Landscape. Local minima of `U` at positive energy are not excluded at order
   ten, so the spectral statement `eq:gapupper` is one-sided and "switching is
   polynomially slow" is a statement about the stationary process.
3. Examples. The general theorem has one instance in the paper. Its hypotheses
   (flat torus, geodesic arcs, whole line germs, quartic normal form) are
   strong.
4. Breadth. The paper combines a combinatorial model analysis, a general
   metastability theorem, an algebraic-geometric census for a second model, a
   Lean companion and a simulation. Each part is competent; together they make
   a long paper whose main theorem a probabilist has to dig for.

Items 1 and 3 can be improved cheaply (major comments M1 and M2).

## 3. Correctness

I found no error in any theorem. The details follow.

### 3.1 Algebra and constants (Sections `sec:geometry`–`sec:junction`)

Recomputed numerically from scratch (NumPy/SciPy):

1. `C^2 = 9I`, `B^T B = 12I - 2J`, `C = BB^T/2 - 3I`.
2. Hessian spectrum on an arc equals `{0, 0, 6, 6}` and three pairs
   `3(1 ± sqrt(1 - (8/9) sin^2 2tau))`; `sqrt(det H_perp) = 96 sqrt2 sin^3
   2tau` (`eq:weight`).
3. `M^T M = 3I + J`; `U_eff(Mu)/Q(u) -> 1` for small `u` (ratio 0.9995 at
   `|u| = 0.05`); the normal Hessian of `Q` at `(4,-1,-1,-1,-1)` is `100 I`;
   the match `(100/3)(s^2/60) = (5/9)s^2` with `lambda^-`.
4. `K = 122.876 ± 0.006` by my own Monte Carlo with singularity subtraction on
   `S^3`, in agreement with the quoted 122.87–122.89; `g = 5.55762`;
   `K/(10g) = 2.2109`; `12g/K = 0.54275`; chain agreement at `u = 1` equals
   0.6510.
5. Arc speed `sqrt(48/5)`, length `2 sqrt15 pi/5`, `int sin^3 = 2/3`, and
   `g^{-1} = 16 sqrt30/(5 pi^4)` by hand.

The proofs of `thm:graph`, `thm:bridge` and `lem:comparison` are correct as far
as I can check by hand. In `thm:bridge` the phrase "positive eigenvalues" needs
"counted with multiplicity". The derivation of `eq:quartic` is right:
`P_- z = -(1/2) P_- x^{o2} + O(|x|^3)`, the cross term of orders two and three
is imaginary, and `y(x) = O(|x|^3)` by evenness shifts `U_eff` only at order
six.

### 3.2 Mass, capacity, times, general theorem

1. `thm:mass`. Correct. The dominating function `e^{-c'(q(X)+|Z|^2)}` is
   integrable because `d = 4 > 2`; the Laplace-transform argument for the
   Gamma law is correct. In the language of singular Laplace integrals this
   theorem says that the real log canonical threshold of `U` is `7/2` with
   multiplicity one, attained only at the six junctions (the arcs give 4), and
   the marginal case `d = 2` is multiplicity two. The paper should say so and
   cite the standard sources (Arnold–Gusein-Zade–Varchenko, vol. II;
   Watanabe's *Algebraic Geometry and Statistical Learning Theory*), next to
   Hwang.
2. `thm:cap`. Correct. Upper bound by a transversally constant test function,
   lower bound by transverse rescaling and weak lower semicontinuity; (P1) and
   (P2) are what is needed, and I checked that metric balls satisfy (P2) with
   `rho^2 = eta delta`.
3. `thm:time`. Correct. The identity is equation (2.27) of
   Bovier–Eckhoff–Gayrard–Klein (verified in the JEMS PDF), stated there for a
   ball `B_rho(x)` but derived by the same Fubini argument for any regular
   set. The citation should give the equation number (minor comment m3).
4. Spectral bound `eq:gapupper`. Correct and correctly labelled one-sided.
5. `thm:general`. Correct. Steps 1–5 are consistent with the order-ten proofs.
   Hypothesis (a) forces every vertex to have even degree with arcs in
   opposite pairs; this should be said in words. The Gamma claim in Step 2 is
   right (level sets of a homogeneous quartic with finite unit volume).
6. The marginal remark at line 352 (`eps^{(f+1)/2} log(1/eps)` against
   `eps^{(f+1)/2}`) is correct.

### 3.3 Poincaré inequality and Markov limit (Section `sec:poincare`, Appendix `app:poincare`)

I checked every lemma of the appendix line by line.

1. `lem:neumann`. Standard Reilly/Bochner argument; the sign of the boundary
   term is right, and geodesic balls of radius below `pi/2` on the sphere are
   convex.
2. `lem:cap-geometry`, `lem:cap-measure`. Correct. The Euler-derivative
   argument for (iii) is the right way to get the factor `theta^2`.
3. `lem:fibre`. Correct, including the covariance formula and the constant in
   `eq:junction-reduction`.
4. `lem:core`, `lem:horn`. Correct. The Hardy constant is
   `sup_r r^2/(d(d-2)) <= delta^2/(d(d-2))`; this is the only place the gap
   scale `delta^2` enters.
5. `lem:exterior`. Correct; I rederived both differential inequalities and
   the product bound `4 eps^2 c_3^{-2} r^{-6}`, and the quotient
   `2^{d-3}/(c_3 R_0^4)`.
6. Proof of `thm:poincare`. Correct. The gluing through the collars uses
   `nu(Omega_k) <= kappa nu(K_k)`, which holds because the horn mass
   concentrates near the core when `d > 2`.
7. `lem:general-cyl`, `lem:slice`, `lem:tube-limit`, `lem:trace`,
   `lem:profile`. Correct. The trace lemma avoids a trace on the curved sphere
   by averaging over a short radial interval and using the equicontinuity
   `eq:junction-holder`; this is sound.
8. Proof of `thm:general-markov`. Steps 1–8 are correct. The exponent
   bookkeeping in `eq:general-val-var` is right
   (`(N+1)/2 - 1 - f/2 - d/4 = (d-2)/4`). Step 6 is valid because the
   resolvent is a contraction and the symmetric difference of nested cylinders
   has vanishing mass. Step 7 is the standard resolvent-to-semigroup argument
   by polynomial approximation of `sigma -> e^{-t(1/sigma - 1)}`.

Two remarks on statements rather than proofs.

a. Display in `thm:poincare` (line 371) has `|\nabla f|^2` where
   `|\nabla\psi|^2` is meant.
b. The sentence after `thm:markov` calls the result "analogous to" strong
   resolvent convergence in the sense of Kuwae–Shioya. It is exactly that:
   with `H = l^2(pi)`, the maps `a -> a_{iota_delta}` are asymptotically
   isometric, the resolvents are uniformly bounded, and the target is
   finite-dimensional, so convergence on lifts gives strong convergence.

### 3.4 Order six (Section `sec:six`, Appendix `app:six`)

1. Recomputed: `C_6^2 = 5I`; minimum `E = -6` with Hessian determinant 9;
   saddle at `E = -sqrt(13 + 16 sqrt2)`, one negative eigenvalue `2a - 2`,
   `|det H_s| = 13.0466` equal to the stated factorization, and
   `kappa = 0.0308782`. A multistart search finds exactly twenty minima modulo
   rotation.
2. The census is consistent with the Morse inequalities for the five-torus,
   and the alternating sum `c_2 - c_1 + c_0 = 6 = b_2 - b_1 + b_0` is tight.
3. The degree argument (isolated boundary points, ampleness of
   `{z_0 w_0 = 0}`, complete intersection of ten `(1,1)` divisors, degree 252,
   saturation `60 + 192`) is correct, given the exact computations it
   delegates to the bundle.
4. The saddle-connection argument on the invariant two-torus is correct; I
   verified the sum-of-squares identity, the invariance, and that the minimum
   of `E` on `psi = 0` is the saddle value.
5. Witten Laplacian. The conjugation `eps(-L) -> Delta_{phi,h}` with
   `phi = E/2`, `h = eps` is right, and the prefactor converts to
   `|lambda_-|/(2 pi) sqrt(det H_m / |det H_s|)`. Michel's Theorem 7.1 is
   stated for the singular values of the interaction matrix; the eigenvalue
   statement is his Theorem 2.8 (or 5.8) combined with 7.1. Cite both (minor
   comment m4).

### 3.5 Cited statements checked against sources

| Source                                   | Statement used                                            | Outcome                                                                                  |
|------------------------------------------|-----------------------------------------------------------|------------------------------------------------------------------------------------------|
| Bovier–Eckhoff–Gayrard–Klein (JEMS 2004) | capacitary identity for mean hitting times                | Confirmed: Eq. (2.27). The registry pinpoint "Theorem 1.2" does not exist in that paper. |
| Michel (arXiv:1702.01837)                | Theorem 7.1, type II, `p(alpha) = 1`, compact manifolds   | Confirmed; eigenvalues need Theorem 2.8/5.8 as well.                                     |
| Kuwae–Shioya (CAG 2003)                  | Theorem 2.4: Mosco, strong resolvent, strong semigroup    | Confirmed.                                                                               |
| Moessner–Chalker (cond-mat/9807384)      | Eq. (4.3), integrand `v^{D-S-M-1}`                        | Confirmed; with `D=1, S=0, M=d-1` it is `v^{1-d}`.                                       |
| Marvel–Strogatz–Kleinberg                | zero-energy jammed states on 6 and 10 nodes, Paley family | Confirmed.                                                                               |
| Leimkuhler–Matthews (arXiv:1203.5428)    | scheme with noise `(R_n + R_{n+1})/2`                     | Confirmed, Eq. (3); the simulation code implements it correctly.                         |
| Holmes-Cerfon–Gortler–Brenner            | Eqs. (28)–(29)                                            | Confirmed.                                                                               |
| Hsu (arXiv:2511.21548)                   | Theorem 1.2 needs a vertex of strictly smallest order     | Confirmed for Theorem 1.2; I did not read his Section 6.                                 |
| Landim–Marcondes–Seo                     | resolvent characterization for Markov chains              | Confirmed at the level of the abstract.                                                  |

Not obtained or not consulted: Abdalla et al. (journal version), Halmos,
Muckenhoupt, Bakry–Émery, Holley–Stroock, Hwang, Katzenberger,
Fatkullin–Kovačič–Vanden-Eijnden, Freidlin–Wentzell, Beltrán–Landim,
Berglund–Gentz, Post–Simmer, Schmidt–Luban, Schmidt, Marinari–Parisi–Ritort,
Parisi–Potters, Zwanzig, Reguera–Rubí, and the Kuramoto literature. The three
classical inequalities are used in their textbook forms, which I know to be
correct as stated.

## 4. Exposition and organization

Strong passages: the "Key idea" and "Strategy of proof" paragraphs; the
paragraph before the proof of `thm:general-markov`, which says where `d > 2`
enters twice and why the mouth error does not vanish with `eps`; the paragraph
after `thm:markov` explaining why the hitting time carries truncated
conductances and the chain carries full ones; the "Division of labour" opening
of the census proof; the "What this does not show" paragraph of the simulation
guide.

Friction:

1. The principal theorem is not stated in the introduction. Items (A)–(F) are
   pointers; (D) refers to a generator defined at line 381.
2. The capacity limit is asserted in general form in three places (end of the
   proof of `thm:cap`, Step 4 of `thm:general`, `lem:general-cyl`(iii)), each
   referring to the others. Order-ten statements are proved first and then
   re-proved "word for word". One general proof with the order-ten data
   substituted would be shorter and easier to audit.
3. The related-work paragraph (lines 42–46) discusses Hsu twice and
   Landim–Marcondes–Seo twice.
4. Line 140 is one paragraph carrying the null-line classification, a
   uniqueness argument in a long parenthesis, and a consistency check.

### The simulation paragraph and Figure `fig:switching`

Accuracy. Every number in the paragraph (line 300) agrees with
`summary.json` and the data files: outside fraction 0.224 to 0.040, conditioned
agreement 0.698 to 0.665, residence 2.515 to 2.303 with standard error 0.041,
step 0.005, twelve replicas, `u = 600`, threshold 0.95. The scheme in
`src/main.rs` is the Leimkuhler–Matthews scheme. `SHA256SUMS` verifies.

Scope. The paragraph says that no proof uses the simulation and that no theorem
concerns residence times. That is correct and necessary. Four points need
attention.

1. The cores `{m_alpha > 0.95}` are not the sheared cylinders of
   `thm:markov`. On an arc the threshold cuts at arc length 1.005 of 4.867, so
   the cores are plateau sets of radius about one. Say so, and say that the
   limit is the same because the difference has vanishing mass.
2. The only quantity in the paragraph that a theorem predicts with a constant
   is treated most loosely ("roughly as `eps^{1/2}`"). By the remark after
   `thm:mass`, the stationary mass outside the cores is asymptotically
   `c eps^{1/2}` with
   `c = 30 (2 pi)^4 v / (96 sqrt2 * 6K) * int_{tau_0}^{pi/2 - tau_0}
   sin^{-3}(2 tau) d tau`, `tau_0 = 0.3243`. I get `c = 2.37`. The normalized
   prediction `c eps^{1/2}/(1 + c eps^{1/2})` is 0.0402 at
   `eps = 3.125e-4`, against 0.0403 observed, and 0.0559 against 0.0570 at
   `6.25e-4`. This is a sharp test of a proved statement and should replace
   "roughly". (The value of `c` is my computation; the author should check it.)
3. The residence statistic depends on the sampling interval `Delta u = 0.02`,
   which the paper does not mention. An entry into a core at its mouth is
   followed, with probability about 2.9% (the share of the arc resistance
   inside one core), by a return to the previous valley without visiting the
   junction. Such excursions last `O(eps^{-1})`, that is `O(eps^{1/2})` in
   rescaled time, and are counted as two hops when resolved. They are
   invisible only when `eps^{1/2} << Delta u`; at the smallest `eps`,
   `eps^{1/2} = 0.018` is comparable to `Delta u`. The comparison with
   `K/(10g)` is therefore not yet in its asymptotic regime for a second reason
   besides the transit time. State `Delta u` in the text or caption and add
   one sentence on this.
4. Text gives `2.30 ± 0.04` (one standard error) while panel (c) shows two
   standard errors. No uncertainty is given for the conditioned agreement.

Usefulness. Panel (a) is useful. In panel (b) the four curves and the limit are
indistinguishable at print size; plotting `log(agreement - 1/6)` or the
difference from the limit would show the approach. Panel (c) is the least
defensible for the reason in point 3; a panel of outside fraction against the
predicted `c eps^{1/2}/(1 + c eps^{1/2})` would be a better use of the space.

Placement. The paragraph sits in Section `sec:times` and compares with
`thm:markov`, which is stated two sections later. Move it after `thm:markov`.

## 5. Comments

### Major

M1. State the conditioned-start corollary. Taking `t_1 = 0` and an indicator
vector in `thm:general-markov`(iii) and dividing by
`mu(A~_i^delta) -> pi_i > 0` gives finite-dimensional convergence for the
process started from `mu` conditioned on valley `i` to the chain started at
`i`. This is the form in which metastability is normally stated, costs one
line, and removes most of the force of the word "stationary" in the abstract
and in (D).

M2. The sentence at line 307, "The order-ten conference network is at present
the only known instance of the criterion", is false as written. For example
`U(x) = sum_{i<j} sin^2 x_i sin^2 x_j` on `(R/2 pi Z)^3` has zero set the
doubled cube graph of coordinate geodesics, `d = 3`, `f = 0`,
`q = sum_{i<j} x_i^2 x_j^2`, positive spherical Hessian at the axes, and
normal Hessian `2 sin^2 s I_2` on the open arcs. Restrict the sentence to
conference networks, and include one such elementary example: it exercises the
theorem at `d != 4` (timescale `eps^{-5/4}`) and separates the general
principle from the conference algebra. Say also whether `f = 0` is allowed.

M3. Literature. The paper presents the resolvent route "for a diffusion" with
only Landim–Marcondes–Seo cited. The diffusion predecessors should be cited:
Landim–Lee–Seo on metastability and time scales for parabolic equations with
drift, Rezakhanlou–Seo, and Lee–Seo. Add the Bovier–den Hollander monograph,
Helffer–Klein–Nier (and Bovier–Gayrard–Klein) for the nondegenerate spectral
asymptotics that Michel generalizes, Avelin–Julin–Viitasaari for capacities at
degenerate critical points, and the singular-Laplace references of comment
3.2(1). In the `d = 2` remark, note that the XY four-spin cluster of
Moessner–Chalker (weight `|sin theta|^{-1}`) is exactly the marginal case.

M4. Simulation paragraph: points 1–4 of Section 4 above.

M5. The scope disclaimers are repeated. "No path-space or holding-time
convergence is claimed" appears at lines 36, 290, 406, 524 and 557–559; the
caveat on higher-energy minima at lines 36, 296, 531, 533 and 560. State each
once in the Scope paragraph and once in the open problems.

M6. Trust-boundary records are out of step.
(a) `verification/imported-sources.json` pinpoints the capacitary identity to
"Section 2 and Theorem 1.2" of Bovier et al.; that paper has no Theorem 1.2.
The identity is Eq. (2.27).
(b) `README.md` reports "1 complete, 5 fragment, 4 absent (`thm:mass`,
`thm:cap`, `thm:general`, `thm:poincare`)", while `verification/README.md`
reports 23 claims with 17 absent; `thm:general-markov` and the appendix lemmas
are missing from the first list.
(c) `verification/README.md` says annotations cover "all 10 theorem-like
environments" and lists ten labels; the manuscript has more, and
`thm:general-markov` is not in the list.
(d) The simulation bundle is absent from the README verification table and
from the manuscript's "Computational verification" section, although line 300
sends the reader to it; `EVIDENCE.md` still opens with "three bundles and one
diagnostic script". The Rust toolchain version is not stated.

### Minor

m1. Line 42: missing space in "the phases move.The identity".
m2. Line 371: `|\nabla f|^2` should be `|\nabla\psi|^2`.
m3. Line 290 and proof of `thm:time`: cite Bovier et al. at Eq. (2.27).
m4. Line 542: cite Michel's Theorem 2.8 (or 5.8) together with 7.1.
m5. Line 290: the sentence "with depth between the junction scale ... is
`(3/4) eps ln(1/eps)`" is ungrammatical.
m6. Line 1138: "(`|H| = 60`) preserving `±C_6`" is garbled; `H` is a coset,
not a group, so "modulo `{±I}`" needs a word of explanation.
m7. `thm:bridge`: say "counted with multiplicity"; state that `|S|, |T|` are
arbitrary and that `k = n/2 - 2` is an assumption verified only at order ten.
m8. `thm:general`: say in words that hypothesis (a) makes arcs enter each
vertex in opposite pairs; `\uses{thm:time}` in the statement is odd for a
theorem that generalizes it.
m9. Line 296: the parenthesis "(whereas local mixing ... )" forward-references
Section `sec:poincare` inside a sentence about the spectrum; split.
m10. Line 187–188: "normalized mass of order `eps^{1/2}`" could give the
constant, since comment M4(2) uses it.
m11. Section title "The quartic junction and its exact mass": `K` is an
integral known numerically, not in closed form. "Exact" occurs about thirty
times in the body, often without content ("exact spectral-defect identity",
"an exact electrical network").
m12. Notation reused for different objects: `u` (coordinates on `K_5`, mean
hitting time, vectors in `R^I`, Sobolev functions, rescaled time); `tau`
(circle coordinate, hitting time, time increment in Step 8, `tau_delta(R)`);
`ell` (`sqrt(n-1)` and the left null vector at line 1136); `f` (fast
dimension, test function, the quartic polynomial, `f_{ij}`); `kappa` (edge
rate and generic constant, acknowledged at line 567); `a` (boundary values,
saddle coordinate, Holley–Stroock constant); `s` (binary vectors, arclength,
Laplace parameter at line 185); `g` (conductance and the sphere metric).
m13. Vertex terminology: binary states, binary vertices, binary eigenstates,
binary points, junctions, vertices, valleys, cores. Line 26 fixes three of
these; the rest drift.
m14. `fig:switching`(b): the limit curve and the smallest-`eps` curve are both
solid and separate only by colour.
m15. Bibliography: Landim–Marcondes–Seo lacks the volume year; Abdalla et al.
lacks volume and pages.
m16. `QMC` and `L-BFGS-B` appear unexpanded in the verification section.
m17. The Lean theorem names are carried only by invisible annotations; the
verification section should name at least the terminal for `thm:graph`.

## 6. Conformance with `papers/style-guide.md`

Excluded as instructed: the wording of the AI assistance disclosure, the README
AI assistance section, and the Acknowledgments, License and Citation blocks.

1. Stylistic model. Central idea early: conforms ("Key idea"). Severe
   skeleton: partly; the main theorem is not stated precisely in the
   introduction, and order-ten and general versions are both carried. Calm
   tone: conforms, apart from ornamental "exact" (m11). Expansion where
   understanding is won: conforms in Section `sec:poincare`.
2. Governing principles. (1) Object and result first: conforms. (2) Every word
   tells: fails on repeated disclaimers (M5) and duplicated related work.
   (3) Hierarchy: partly; the cut-spectrum identity `thm:bridge` and
   `eq:opticalresistance` get theorem-level weight for a computation used once.
   (4) Natural strength: conforms, except M2 and the phrase "general
   principle" with one example.
3. Layered exposition. Glosses at first use: conforms (conference matrix,
   capacity, Poincaré inequality, horns, switching). Conventions stated:
   conforms (volume, time unit, coupling normalization). Roadmaps before
   multi-stage arguments: conforms. Optional background in skippable units:
   partly; the order-parameter paragraph and the thermodynamic reading are
   inline but skippable.
4. Two-track architecture. Four rhetorical levels: conforms. Model case: the
   order-ten network is the model for `thm:general`, stated at line 307.
   Results-and-mechanisms table: absent; a three-row table of exponents (mass,
   capacity, time; order ten and general) would replace repeated prose.
   Conceptual diagram: `fig:landscapes` serves. Duplicated proof summaries:
   present (README method list, strategy paragraph, paragraph before the
   proof, remark after it).
5. Introductions and abstracts. The abstract answers the four diagnostic
   questions and gives the mechanism in one sentence. It is long and lists
   secondary items (cut eigenvalues, order six, general theorem), close to a
   table of contents. "We prove": conforms in abstract and README lede. README
   lede identical in substance to the abstract: conforms. Precise theorem on
   page 1 or 2: does not conform (friction item 1). Plain-language paragraph,
   strategy, novelty account, roadmap: conform. The card record of the
   item-by-item check: not verifiable by me.
6. Default opening sequence. Steps 1, 3, 4, 5 conform; step 2 is a pointer
   list.
7. Programme papers. Conforms: no banner or ordinal; the companion is named by
   title at first mention and cited thereafter.
8. README math. `$|G| = |H| = 60$` sits inside a table cell: the unescaped
   pipes split the row on GitHub. `\{E = -15\}` and `\|P_- z\|` should be
   checked on the rendered page. No `\operatorname` or custom macros;
   subscripts are braced.
9. README DOI and citation hygiene. Conforms: one concept-DOI badge with v1
   date and DOI on the same line, no version badge, no pre-deposit disclaimer;
   the body cites the concept DOI only.
10. Theorem and proof architecture. Stable semantic labels: conform. No
    `\tag`: conforms. The README, however, hard-codes rendered numbers
    ("Lemma 4.1", "Theorem 7.1", "Theorem 8.2", "Theorem 8.3", "§§5–7"), and
    "Theorem 7.1" there denotes both the paper's general theorem and Michel's.
    Classical inputs identified before proofs: conforms in the appendix and
    the census. Strategy paragraphs naming the bottleneck: conform. Filenames
    inside a proof: the census proof names `evidence/six_mode_dodecahedron.py`
    in its first paragraph; move the sentence before the proof.
11. Computational and formal evidence. The five categories are distinguished.
    Search domain, completeness and independent replay are recorded for the
    three exact bundles; toolchain versions given for Python, SymPy and Lean;
    axioms reported. Gaps: M6(a)–(d); formal theorem names not visible (m17);
    seeds and nondeterminism policy for the simulation are in its README but
    not in the manuscript.
12. AI assistance disclosure. Placement conforms in both manuscript (before
    the bibliography) and README (before Citation); the two texts are
    identical. Wording not reviewed.
13. No process details. Manuscript: conforms. `verification/README.md`:
    "98 reviewer terminals" contains a listed process word, and "annotations
    have been authored" narrates work. Simulation README and `EVIDENCE.md`:
    conform. The banned phrase does not occur in any file read.
14. Literature, novelty, tone. Pinpoint citations: mostly conform; fix m3, m4,
    M6(a). Generous account of neighbours: conforms for order by disorder and
    sticky spheres; incomplete for the resolvent approach to diffusions and
    for singular Laplace asymptotics (M3). Priority boundaries stated once:
    fails (M5). No venue-directed prose or review residue: conforms.
15. Terminology and notation. One notation per role: fails (m12, m13).
    Acronyms: m16. Title case: conforms. Date: conforms (`December 2026`, no
    qualifier). Domains and conventions before use: conform.
16. Figures, tables, exact data. Each figure has a job; captions define
    encodings. `fig:switching`(b) is not legible at publication size and (b)
    depends partly on colour (m14). No tables in the body.
17. Sentence and paragraph discipline. Mostly conforms. "Notice that" three
    times and "Moreover" twice; long parentheses carrying a second argument at
    lines 140, 296, 560 and in the third bullet at line 1142. No listed
    chatbot vocabulary. The README uses "bridge" as a metaphor for an
    identity.
18. Conclusions and open problems. Three concrete, actionable problems:
    conforms. No restatement of the conceptual bridge. The last numbered
    section is a list, and the reader's final pages are the verification
    section and acknowledgments, which the guide asks to avoid.
19. Revision and review protocol. Items 1–2: theorem statements and section
    openings read alone tell a coherent story. Item 4: the build log has no
    overfull boxes or undefined references. Items 3 and 5–9 are process steps
    I cannot audit from the paper.

## 7. Recommendation

Accept after revision. I found no gap in the proofs of the mass, capacity,
hitting-time, Poincaré, resolvent and Markov-chain theorems, no wrong constant,
and no misused citation; all constants reproduce independently. The order-six
census and the Eyring–Kramers gap are correct given the exact computations
delegated to the bundle, which pass their checks.

The revision should (i) add the conditioned-start corollary (M1); (ii) correct
the "only known instance" sentence and add an elementary second example (M2);
(iii) complete the literature (M3); (iv) repair the simulation paragraph, in
particular replace "roughly `eps^{1/2}`" by the comparison with the predicted
constant and state the sampling interval and its effect on residence times
(M4); (v) remove repeated disclaimers (M5); and (vi) bring the registry, README
and verification guide into agreement with the manuscript (M6). None of these
requires new mathematics beyond a one-line corollary. A restructuring that
proves the capacity and mass limits once, in the general setting, would shorten
the paper and is recommended but not required.

The three open problems are the right ones. Of them, the exclusion of
positive-energy local minima at order ten is the one whose absence a reader
will feel most, because it stands between the theorem and the plain statement
that the ten oscillators switch on the timescale `eps^{-3/2}` from every
initial condition.
