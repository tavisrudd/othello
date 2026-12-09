# Cold referee report 4: conference-noise-metastability

Manuscript: "Noise Chooses Six States: Barrierless Switching of Ten Kuramoto
Oscillators" (`papers/conference-noise-metastability/main.tex`, `body.tex`;
rendered `main.pdf`, 39 pages).

Material read: `main.tex`, `body.tex`, the rendered PDF (text layer and the
page carrying Figure 1), and `papers/style-guide.md`. Nothing else in the
repository was read. No web access was used; every statement about a cited
source below is therefore marked as unverified against the source.
Line numbers refer to `body.tex`.

Independent checks run for this report (a throwaway numerical script, not part
of the paper's evidence): the order-ten matrix built from the apex-and-grid
description, `C^2 = 9I`, the simplex relations (eq:simplex), the Hessian
spectrum (eq:rates) and determinant (eq:weight) at several points of three
arcs, a Monte Carlo estimate of `K`, and for order six the matrix identity,
the minimum, the saddle, its Hessian spectrum and determinant factorization,
the edge rate, the invariant two-torus and its restricted energy, and the
binary census with Morse indices. All agreed with the manuscript. Everything
else was checked by hand as described in Section 3.

---

## 1. Summary and claimed contribution

The paper studies the overdamped Langevin dynamics of the Kuramoto phase
energy `E = -(1/2) z* C z` when the coupling matrix `C` is a symmetric
conference matrix, on the quotient of the phase torus by common rotation, at
noise strength `epsilon`.

For ten oscillators (the Paley(9) matrix, `C^2 = 9I`) the eigenvalue bound on
the energy is attained, and the paper shows that the minimizers form a
connected one-dimensional set: fifteen great circles through pairs of six
"binary" states (all phases 0 or pi), i.e. thirty flat arcs arranged as a
doubled `K_6`. Along the interior of each arc the energy is Morse-Bott with
an explicitly computed transverse Hessian (governed by the singular values of
an off-diagonal block of `C`), but at each binary state three more Hessian
eigenvalues vanish and the energy is quartic in a four-dimensional soft space,
with an explicit `S_5`-invariant quartic normal form vanishing exactly on the
five lines tangent to the circles.

The main claims follow from this local structure.

- The Gibbs measure concentrates on the six binary states (vertex mass
  `~ K eps^{7/2}` against arc mass `O(eps^4)`), with weights `e^{-V(s_i)}`
  under a perturbation `eps V`, and `U/eps` converges to a Gamma(7/2) law.
- Capacities between vertex neighbourhoods are asymptotically those of a
  resistor network on the doubled `K_6`, at scale `eps^5`, with arc
  conductance `sqrt(30) pi^4 / 96` at `V = 0`.
- The mean hitting time from the capacitary law is of order `eps^{-3/2}`
  with an explicit constant.
- On the `eps^{-3/2}` timescale the stationary process, observed through the
  index of the junction neighbourhood, converges in finite-dimensional
  distributions to an explicit reversible six-state Markov chain. The proof is
  by resolvent convergence and needs a local Poincare inequality at the
  quartic junction, proved by a core/horn/exterior decomposition and a
  weighted Hardy inequality.
- All of this is proved for a general class of potentials on flat tori whose
  zero set is a graph of geodesic arcs meeting at nondegenerate quartic
  vertices with `d > 2` soft directions; `d = 2` is the marginal case.
- For six oscillators (`C^2 = 5I`) the landscape is instead Morse: an exact
  census of 132 critical points, 20 minima joined by 30 index-one saddles in
  the dodecahedral pattern, hence Arrhenius switching.

The contribution as I read it: a fully worked, exactly solvable example of
entropic (order-by-disorder) selection with barrierless polynomial-time
switching arising from one fixed smooth potential, with rigorous sharp
constants and a Markov-chain limit; a general local theorem isolating the
mechanism; and a contrasting classical example.

## 2. Significance and scope

**Significance.** The order-ten example is attractive. Order-by-disorder is
usually treated at the level of harmonic mode counting; here the singular
Laplace asymptotics at the degenerate points, the sharp capacity asymptotics,
and a dynamical limit are all proved, with closed-form constants except for
one four-dimensional integral `K`. The observation that the transverse
Hessian along an arc and hence the arc resistance are functions of the cut
singular values (thm:bridge) gives the example some structure beyond a
one-off computation. The local Poincare inequality at a quartic junction
(thm:poincare) and the trick of comparing two neighbourhood radii to remove a
non-vanishing `delta^{d/2}` error (Step 6 of thm:general-markov) are the
technical core and are of independent interest for metastability without
energy barriers.

**Scope limits, mostly stated by the paper itself.**

- The general theorem has one known instance (line 289 says so). The
  hypotheses (flat torus, geodesic arcs, whole line germs at vertices, a
  common kernel dimension) are tailored to that instance. This is acceptable
  but it makes the "general principle" framing in the abstract and in (E)
  heavier than the evidence. A second instance, even a synthetic low-dimensional
  one with `d = 3`, would show the hypotheses are not rigid.
- The dynamical results are for the stationary process, in finite-dimensional
  distributions, and for the capacitary starting law. No pathwise or
  pointwise-start statement is claimed, and the spectral statement is an upper
  bound only. The manuscript is explicit about all of this (lines 278, 284,
  388, 506, 539-544), which I count as a strength. The one place where the
  framing runs ahead of the theorems is the abstract's "Switching is thus
  polynomially slow", which lines 284 and 542 concede is not established for
  arbitrary starts.
- The order-six Arrhenius gap (eq:sixgap) is a consequence of an imported
  theorem and of computed constants; it is not a theorem of the paper (see
  major comment 1).

**Positioning against the cited literature.** The related-work paragraphs
(lines 34-38) are generous in the main: the mode-counting dichotomy is credited
to Moessner and Chalker, barrierless volume-driven hopping on a graph to
Holmes-Cerfon et al. and to Hsu, the resolvent method to Landim, Marcondes and
Seo, the eigenvalue bound to Luttinger-Tisza and Schmidt-Luban. The paper
describes its increment relative to each in one or two sentences without
weakening the neighbour. I could not verify the specific pointers
(Moessner-Chalker Eq. (4.3), Holmes-Cerfon Eqs. (28)-(29), Hsu Thm. 1.2 and
the "uniquely smallest vertex" hypothesis attributed to Hsu, Kuwae-Shioya
Thm. 2.4, Michel Thm. 7.1) because I did not consult the sources; the authors
should recheck each pointer, since two of the comparisons (Hsu, Michel) carry
weight.

Three gaps in the positioning:

1. The mass law `Z ~ K eps^{7/2}` and the Gamma(7/2) limit are an instance of
   singular Laplace asymptotics: the exponent is the real log canonical
   threshold of `U` at the junction (here with multiplicity one, hence no
   logarithm; the marginal `d = 2` case is the multiplicity-two case with its
   `log(1/eps)`). The literature on asymptotics of such integrals
   (Arnold-Gusein-Zade-Varchenko; Watanabe's singular learning theory, where
   exactly this Gamma-type law of the scaled energy appears) should be cited
   next to Hwang. It also explains at once why the Gamma law holds, which
   the paper proves by the same Laplace-transform argument.
2. The resolvent approach has already been carried from Markov chains to
   diffusions with energy barriers (to my recollection: Rezakhanlou and Seo;
   Landim, Lee and Seo). The sentence "for Markov chains, through the
   resolvent equation; Section 8 follows the resolvent route for a diffusion"
   reads as if the passage to diffusions were new here. Cite the diffusion
   papers and say what differs (no barrier, degenerate wells).
3. Entropic barriers and narrow-channel diffusion (Zwanzig's Fick-Jacobs
   reduction and its descendants) are the physics antecedent of "arcs act as
   resistors with conductance set by the transverse width". One sentence
   would suffice.

Within the paragraph at line 38, Landim-Marcondes-Seo and Hsu are each
discussed twice; merge.

## 3. Correctness

Overall: I found no error in any theorem or lemma. The gaps below are
expository (a step left to the reader, a pointer that does not resolve, a
statement whose hypotheses are imported) and none threatens a result.

### thm:graph (ground-state graph), lines 60-83

Verified by hand: the spectrum of the cell matrix and of `C`; the positive
eigenspace (eq:additive); membership of the six sign vectors; (eq:simplex);
the identity `(u+v+w)(1/u+1/v+1/w) - 1 = (u+v)(v+w)(w+u)/(uvw)`; the mixed
second difference; the rectangle argument and the apex constraint; the
intersection statement from independence of any five columns; the Betti
number. Verified numerically: `C^2 = 9I`, (eq:simplex), `E = -15` on arcs.

Friction: the proof is very compressed for the paper's first theorem.
(i) "Each list has at most two values, since a line meets a circle in at most
two points" needs the sentence that for fixed `j` the points `a_i + b_j` lie
on a line and on the unit circle. (ii) "centered at zero" needs "a rectangle
inscribed in a circle is centred at its centre". (iii) The letters
`alpha, beta` index the circles in the statement and are complex coefficients
in the proof (line 74).

### thm:bridge (Hessian along an arc), lines 88-103

Verified by hand: the row-sum identities and the diagonal `ell I`; the block
identities from `C^2 = ell^2 I`; the `2x2` reduction and its eigenvalues; the
multiplicity count via `tr W = 0`; the identification of the two zero modes as
`1_S` and `1_T`, so that the normal space in the quotient is the orthogonal
complement of both and is Hessian-invariant (this is needed for "normal
Gaussian" to mean the product of the nonzero eigenvalues and is not said);
(eq:wgeneral); the order-ten specialization `k = 3`, `h = 8/9`; the speed
`v`, the length `L` and (eq:weight). Verified numerically at nine points.

No gap. The Halmos citation is context, not an input; the proof is
self-contained.

### Section 4 normal form and lem:comparison, lines 119-149

Verified by hand: the `K_5` incidence model and `M^T M = 3I + J`; the
splitting dimensions; `y(x) = O(|x|^3)` from evenness; the degree-four term
`(3/4)|P_- x^{o2}|^2`; the evaluation `3|P_- b|^2 = Q(u)`; the zero set (five
lines) via mixed differences; `max p_4/p_2^2 = 13/20`; the normal Hessian
`100 I`; the consistency check `5 s^2 / 9` against `lambda^-`; the two-sided
comparison; `|R(x)| <= C|x|^4 d^2`; (eq:compare).

Small gaps. (i) Line 130 asserts that `Q` is "the unique nonnegative
`S_5`-invariant quartic vanishing on these five lines up to positive scale";
true, but it also needs that the invariant quartics on the hyperplane are
spanned by `p_2^2` and `p_4`, which is stated, and that the maximum of
`p_4/p_2^2` is attained only on that orbit, which is asserted without proof.
It is not used later, so either prove it in a line or cut it. (ii) The last
sentence of that paragraph, "the quartic core carries zero resistance at
leading order", is not established there; it is the content of the
integrability of `1/w_e` at the endpoints and of lem:slice(iii). Point
forward or drop.

### thm:mass, lines 162-174

Verified: Jacobian of the shear; pointwise limit; the dominating function
from (eq:compare) and its integrability (`K < infinity`, checked via
(eq:Kpolar)); the constant `(pi/3)^{5/2}` and the Jacobian `9`; the
`O(eps^4)` arc contribution; the Laplace-transform identity
`E[e^{-tU/eps}] = Z_{eps/(1+t)}/Z_eps` giving Gamma(7/2, 1). My Monte Carlo
value of `K` is 122.5 with a heavy-tailed estimator, consistent with the
quoted 122.87-122.89 at the precision I can claim (about half a percent).

No gap. The Laplace-transform proof of the Gamma law is a strong passage.

### thm:cap and the plateau conditions (P1)-(P2), lines 179-242

Verified: that closed ambient balls satisfy (P1) and (P2), including for
vertices not incident to the arc (this case is not mentioned at line 184 but
follows from the choice of `delta_1`); the upper bound construction (the
closed neighbourhoods `N_i` exist by (P1), closedness and compactness); the
lower bound (clipping, rescaling, weak `H^1` compactness, `Y`-independence of
the limit, traces from the collars, lower semicontinuity, monotone limit in
`R`); the scale `eps * eps^{8/2}`; the evaluation of `g`.

Observations on (P1)-(P2).

1. The second clause of (P2) (tube points over `[delta+eta, L-delta-eta]` lie
   in no `P_j`) is a consequence of (P1), closedness of the `P_j` and
   compactness of the arc segment. The manuscript itself derives it that way
   in lem:general-cyl(i) (line 870). It is also not used in the proof of
   thm:cap: the upper bound uses (P1) only and the lower bound uses the first
   clause only. Either drop the clause or say it is recorded for convenience.
2. (P2) refers to "the tubular chart `(s, y)`" before the chart is introduced
   (it appears in the proof of thm:cap), and `y` already denotes the fast
   junction variable of Section 4. The appendix later writes `y_perp`; use
   that from the start.
3. The first clause is demanded for all `s <= delta - eta`, but only a collar
   near `s = delta` is used. Harmless.
4. The proof of thm:cap ends by citing lem:tube-limit and lem:profile for the
   general case, while lem:profile(ii) cites lem:general-cyl(iii), which cites
   the proof of thm:cap "word for word". There is no logical circle, since the
   proof of thm:cap is self-contained, but the pointers form one. Keep one
   direction.

### thm:time, lines 257-276

Verified: the identity `integral u de_{A,B} = D(h,u) = integral h dmu`; the
asymptotics of numerator and denominator; the value `K/(10g)`; the exponent
bookkeeping in the following paragraph; the min-max bound (eq:gapupper) and
the Laplacian eigenvalue `12g` of the doubled `K_6`.

Not a gap but a point that will confuse readers: see major comment 2 on the
`delta`-dependence of this limit versus thm:markov.

(eq:gapupper) is a result with a proof sketch in running text. It is cited
later as "the spectral upper bound" and belongs in a numbered proposition.

### thm:general, lines 291-332

Verified: that (b) gives `D^2(U_eff - q) = O(|x|^3)`; Step 1 (comparison and
local structure of the zero set); Step 2 (shell estimate, domination by
`e^{-q/2}`, the `d > 2` integrability criterion, the Gamma law by
independence and homogeneity); Step 3 (exponent gap `(d-2)/4`); Step 4 (Schur
complement, `1/w_e = O(s^{d-1})`, `g_{e,delta} - g_e = O(delta^d)`); Step 5;
the exponent identities; that the order-ten model satisfies the hypotheses
with `N = 9, d = 4, f = 5` and `m_i = K`.

Small gaps. (i) The Gamma claim in conclusion (1) is under the full measure;
the proof gives it conditionally near a vertex and leaves the (immediate)
passage to the reader. The Laplace-transform argument of thm:mass proves it in
one line from the asymptotics of `Z` and would be cleaner here too. (ii) The
phrase "of order `eps^{(d-1)/2}`, as in Step 3" at line 318 points forward.
(iii) That `T^10/S^1` with the stated metric is a flat nine-torus is asserted
at line 509 and never argued; one sentence (the lattice is the projection of
`(2 pi Z)^10` to the hyperplane) is enough. (iv) It is worth saying in the
order-ten verification that the two arcs of one circle leave a vertex in
opposite directions, which is why hypothesis (a) holds and why the graph is a
doubled one.

### thm:poincare and its lemmas (lem:neumann, lem:cap-geometry, lem:cap-measure, lem:fibre, lem:core, lem:horn, lem:exterior), lines 345-355 and 566-841

I checked every displayed inequality.

- lem:neumann: the Bochner integration, the sign of the boundary term, the
  conclusion `lambda_1 >= rho`. Correct.
- (eq:junction-hs), (eq:junction-hardy): correct as stated; the Hardy
  constant `4 B_H` is the standard one.
- lem:cap-geometry: the spherical Hessian formula; (i)-(v) including the
  Euler-derivative argument for (iii). Correct.
- lem:cap-measure: (i)-(iv), including the lower bound using `beta >= 1`.
  Correct.
- lem:fibre: (i)-(iv); the covariance formula for the gradient of the fibre
  average; the law of total variance; the final constant in
  (eq:junction-reduction). Correct. (J2)'s factor `3` in
  (eq:junction-shear) is right.
- lem:core: correct (constant depends on `R_0`, which is allowed).
- lem:horn: the derivative formula, the bound on the covariance, the Hardy
  constant `r^2/(d(d-2))`. Correct.
- lem:exterior: the two differential inequalities, (eq:junction-tails), the
  product bound, the averaging over the anchor, the quotient
  `2^{d-3}/(c_3 R_0^4)`. Correct.
- Proof of thm:poincare: the cover of the ball, collar masses, the gluing,
  Step 3. Correct.

No gap. This appendix is the best-written part of the paper: the three
classical inputs are named before use, each lemma has one job, and the
remarks at lines 698 and 837 say exactly where the relation between `eps`
and `delta` is used.

### thm:general-markov and lem:general-cyl, lem:slice, lem:tube-limit, lem:trace, lem:profile, lines 368-491 and 843-1085

Verified: Step 1 (energy bound, the exponent arithmetic, the variance bound);
Step 3 (the tested resolvent identity and the three limits); Step 4 (the
four-term chain and each bound); Step 5 (the error functional, coercivity
`lambda * min m`, the bound on `a^{(delta)} - a^delta`, the decomposition of
the `L^2` norm); Step 6 (nestedness, the resolvent contraction, hence
`Theta(delta) = Theta(delta')`); Step 7 (polynomial approximation on the
resolvent); Step 8 (induction on time points; the events with index 0).
Lemmas: the chart relation (eq:junction-charts); lem:general-cyl (i)-(iv);
the coarea identity; lem:slice (i)-(iv); lem:tube-limit; lem:trace Steps 1-4
(the slab estimate, the Gaussian tail outside the tube, the limits, removal of
the interval by equicontinuity); lem:profile (i)-(iv).

No gap found. Step 6 is a neat argument and the paragraph at line 391
explaining why a `delta^{d/2}` error survives the `eps` limit is exactly the
orientation a reader needs.

Minor: the theorem statement defines `delta_0` as "the constant of that
theorem after the reduction made before lem:general-cyl" (line 371), a forward
reference to an adjustment in an appendix. State instead "there is
`delta_0 > 0` such that for every `delta` in `(0, delta_0]`".

### thm:markov, lines 499-513

Verified: it is thm:general-markov with the order-ten data; `m_i = K`; the
autocorrelation `1/6 + (5/6) e^{-12gt/K}`. The spectral-measure sentence at
line 513 is correct only for the normalized spectral measure of a valley
indicator (the unnormalized one has total mass 1/6); say "normalized".

### thm:six-census and Section 9, lines 517-536 and 1087-1134

Verified by hand: the derivation of the bihomogeneous system and the
redundancy of the omitted equation; the boundary classification (no singleton
supports, exclusion of (2,3), (2,4) and (3,3) splits, the count 15 x 2); the
isolation argument from rank nine plus a nonzero quadratic obstruction (which
in fact gives local length exactly two, not only at least two); the ampleness
argument; the Bezout number 252; the arithmetic 60 + 192 = 252 and
192 - 60 = 132; the Euler characteristic and the Morse inequalities for the
five-torus (the third strong inequality is an equality); the relation
`x^2 + b^2 = 1` at the real root; the energy resultant roots; the restricted
energy identity; the trapping argument; the two limiting minima.
Verified numerically: `C_6^2 = 5I`; the minimum and `det H_m = 9`; the saddle,
its energy, its unique negative eigenvalue `2a - 2`, the determinant
factorization; `kappa = 0.0308782`; invariance of the two-torus; the binary
census with indices; that the minimum of `E(0, phi)` is `E_s`.

Not verified (trusted as computation, as the proof says): the Jacobian rank
and obstruction at the thirty boundary points; the orbit sizes; the Hessian
characteristic polynomials at all orbits; the graph isomorphism.

Gaps.

1. Line 1114 says the computations are "certified by the evidence bundle named
   at the end of the proof". In the rendered PDF nothing is named at the end
   of the proof (the annotation macro prints nothing); the bundle is named
   only in the later "Computational verification" section. Fix the pointer.
2. "On `psi = 0` we have `E(0, phi) >= E_s`" (line 1132) is asserted. It is
   true (I checked numerically) but needs a line: the critical points of the
   one-variable function, or a reference to the census.
3. Section 9, line 524: "Because all 20 minima lie at the same global minimum
   energy with equal Hessian determinant, there are no higher-energy local
   minima" is a non sequitur; absence of other minima is a conclusion of the
   census, not of the equal depths.
4. The asymptotic (eq:sixgap) rests on Michel's Theorem 7.1. The paragraph
   checks hypotheses in Michel's vocabulary ("single height", "type II",
   "`p(alpha) = 1`") that the reader cannot follow without the source, and I
   did not verify them against the source. See major comment 1.

### Remark on order 26, line 334

The claim about 130 binary eigenstates and higher-dimensional strata is a
computational statement supported only by the verification section. It is a
remark and nothing depends on it; the phrase "By contrast" does not connect
to the preceding sentence about `d = 2`.

### Main-results list (A)-(F) against the theorems

- (A) matches thm:graph. "Zero energy" means `U = 0`, i.e. `E = -15`; the
  theorem and Figure 1 say `-15`. Say "minimum-energy" or "zero of `U`".
- (B) matches thm:mass exactly.
- (C) does not match thm:cap exactly. The theorem gives, at fixed plateau
  radius `delta`, the network energy with truncated conductances
  `g_{e,delta,V}`; the full conductance and the value `g` appear only in the
  sequential limit `delta -> 0`. (C) states the limit with the full
  conductance. Add "for neighbourhoods of fixed radius `delta`, and then
  `delta -> 0`".
- (D) matches thm:markov (full conductances at every fixed `delta`, which is
  correct there). It also cites thm:time without saying what thm:time proves
  (mean hitting time from the capacitary law, with truncated conductances).
- (E) matches thm:general and thm:general-markov in content. "Any finite
  graph of geodesic ground-state arcs" omits the standing hypotheses (flat
  torus, edges joining distinct vertices, common `d`, whole line germs). Add
  "under the hypotheses of thm:general".
- (F) matches thm:six-census for the census and the dodecahedral pattern.
  "Switching is Arrhenius, with exponentially small spectral gap" is
  (eq:sixgap), which is not a numbered statement and is derived from an
  imported theorem; (F) cites "Section 9" for it. See major comment 1.

## 4. Exposition and organization

**Structure.** The opening follows a clear sequence: model, main results,
key idea, strategy, related work. The key-idea paragraph (line 30) is the
best paragraph in the paper; a reader who stops there knows the mechanism and
the exponents. The split between the order-ten sections, the general theorem,
and the appendix carrying the hard analysis is sound, and the "Strategy of
proof" paragraph after thm:poincare makes the appendix skippable on a first
pass.

**Where the organization strains.**

- Section 4's second paragraph (lines 121-130) does five jobs: normal form,
  zero set, uniqueness-by-symmetry, a consistency check against Section 3, and
  a claim about resistance. Split it; move the uniqueness aside to a remark or
  cut it.
- Results live in running text that are later cited as results:
  (eq:gapupper), (eq:sixgap), (eq:opticalresistance), the arc mass statement
  at line 176, the order-26 remark. The first two deserve numbered
  propositions.
- thm:general-markov restates all hypotheses of thm:general in its first
  sentence; cite them.
- Appendix A opens by saying it proves "the lemmas used in the proof of
  thm:markov" (line 549); the lemmas are used in thm:general-markov.
- Line 244 refers to "a graph satisfying the local hypotheses above"; the
  hypotheses are those of thm:general, which comes later.

**Notation consistency.** This is the paper's weakest side. None of the
following causes an error, but together they slow a careful reader.

- `f` is the fast dimension and, in the statement of thm:poincare and
  elsewhere, a test function ("every `f` in `H^1`" next to exponents
  `f/2 + d/4`).
- `y` is the fast junction variable (Section 4, Section 8) and the transverse
  tube coordinate (Section 5); line 343 uses both meanings in one sentence.
- `kappa` is a generic constant (Section 8 proof and Appendix A) and the
  Eyring-Kramers prefactor (Section 9). The appendix flags this; renaming one
  is simpler.
- `alpha, beta`: circle indices and complex coefficients in thm:graph; `alpha`
  is also the cap radius and the saddle angle.
- `tau`: arc parameter, hitting time, time lag (Step 8), and `tau_delta(R)`.
- `h`: transmission eigenvalues, equilibrium potential, Witten parameter.
- `L`: arc length, generator; `N`: torus dimension and the manifold `N^m` of
  lem:neumann; `R`: block, remainder, radius, resistance; `k`: number of
  transmission eigenvalues, cap index, number of time points; `Q`: Markov
  generator next to the quartic `\mathcal Q` and `q`; `A`, `B`: blocks,
  the matrix of binary states, and the sets of Section 6.
- Two radius thresholds: `delta_1` (Section 5) and `delta_0` (Section 8 and
  appendix, itself decreased several times). One name, fixed once, would do.
- Near-synonyms for one object: binary state, vertex, junction; junction
  neighbourhood, vertex neighbourhood, valley, basin, plateau set, cylinder,
  ball. The introduction announces "junction" and "valley"; the rest should
  be reduced. "Horn" is used at line 130 and defined only in Section 8.
- "Optical": Section 3 opens by restricting the word to the transmission
  eigenvalues `h_j`, then line 130 calls the Hessian eigenvalue `lambda^-` an
  "optical eigenvalue".
- Spelling alternates between "neighbourhood" and "neighborhood",
  "parametrize" and "parameterize".

**Strong passages.** Line 30 (key idea); the consistency check `5s^2/9` at
line 130; the Laplace-transform proof of the Gamma law; the sentence after
thm:time saying what the capacitary identity does not give; line 391; Step 6;
the remarks at lines 698, 837 and 958; the "Division of labour" opening of the
census proof; the candour of lines 284 and 513 about higher-energy minima.

## 5. Comments

### Major

1. **The order-six Arrhenius law is a main result without a statement.**
   (F) and the abstract claim Arrhenius switching with an exponentially small
   gap. In the body this is (eq:sixgap), derived in prose from Michel's
   Theorem 7.1 with hypotheses checked in that paper's private vocabulary.
   State a proposition: hypotheses of the imported theorem in self-contained
   terms, the conclusion for all twenty small eigenvalues, and a proof that
   says which census facts verify which hypothesis (Morse; one level of
   minima; one level of index-one saddles; each saddle joining two distinct
   minima; one saddle per edge). Recheck the theorem number and hypotheses
   against the published version. Fix the non sequitur at line 524 and the
   dangling "evidence bundle named at the end of the proof" at line 1114.

2. **Reconcile the fixed-radius statements.** thm:time gives, at fixed
   `delta`, the limit `K e^{-V(s_i)} / sum g_{e,delta,V}`, which depends on
   `delta`; thm:markov gives, at the same fixed `delta`, a chain whose exit
   rate is `sum g_{e,V} / (K e^{-V(s_i)})`, which does not. Both are correct:
   reaching the mouth of a neighbouring junction is not arriving, because the
   part of the arc inside the junction still carries resistance of order
   `delta^d` and the process returns with corresponding probability, while
   time spent in the mouth is negligible. The paper never says this, and the
   paragraph after thm:general-markov (line 497) only half says it. Add a
   short remark after thm:markov, and make (C), (D) and the abstract's
   "exact conductance" sentence precise about fixed `delta` versus the limit
   `delta -> 0`.

3. **Notation and pointer hygiene.** The overloads listed in Section 4
   (especially `f`, `y`, `kappa`, `alpha/beta` in thm:graph, and
   `delta_1`/`delta_0`), the forward-defined `delta_0` in the statement of
   thm:general-markov, "horn" before its definition, the circular pointers
   between thm:cap and the appendix lemmas, and the wrong theorem named at
   line 549 should be cleaned in one pass. A table of notation for Section 8
   and Appendix A would help.

4. **Trust boundary of the computational and formal inputs.** The
   "Computational verification" section names scripts but does not give, for
   each load-bearing computation, the search domain and termination argument
   in mathematical terms, the expected output, or resources (the order-26
   search over all sign vectors in particular). For the Lean companion the
   paper says which results are covered "completely" or by "fragments" and
   defers the scope of each fragment to a README; it does not report axioms or
   admitted declarations, nor the correspondence between the formal
   definitions and the paper's. Since the body's proofs of thm:graph,
   thm:bridge, lem:comparison, thm:time and thm:markov are complete on paper,
   the simplest repair is to say so explicitly (the formalization is a
   cross-check, not an input) and to list in two or three sentences what each
   fragment states. The census proof, by contrast, does depend on four
   computations, and for those the paper should state the acceptance criterion
   beside the claim.

5. **Positioning.** Add the singular-Laplace/real-log-canonical-threshold
   literature, the diffusion versions of the resolvent approach, and one
   sentence on entropic barriers (Section 2 above). Recheck the attributed
   hypothesis of Hsu's theorem.

6. **Scope of the general theorem.** Either give a second instance of
   thm:general or soften "a general principle" in the Section 7 title and in
   the abstract's last sentence to say that the theorem isolates the local
   hypotheses under which the order-ten argument runs.

### Minor (with locations)

1. Abstract and line 22, 45: "zero-energy arcs" while `E = -15` there. Use
   "minimum-energy".
2. Abstract: "Switching is thus polynomially slow" is unqualified; the
   theorems concern the stationary process and the capacitary law.
3. Line 20: "we call them junctions when the local geometry at them matters"
   then three names persist throughout.
4. Line 58: the Petersen remark is correct but tangential in a paragraph that
   is setting up the proof; consider a footnote-length aside after the
   theorem.
5. Lines 70-80: expand the two steps noted under thm:graph; rename the
   coefficients.
6. Line 91: say that `S, T` are nonempty because `s, t` are nonproportional,
   and that `h_j <= 1` because `A^2 = ell^2 I - R R^T >= 0`.
7. Line 101: say the zero modes are `1_S` and `1_T` and that the normal space
   in the quotient is their common orthogonal complement.
8. Line 109: "Its determinant" has no antecedent.
9. Line 130: the parenthesis beginning "`S_5`-invariant quartics" holds a
   second argument; "Notice that ... canonically forced" is metacommentary.
10. Line 141: "(with both sides zero on `L`)" is redundant given the
    multiplicative form.
11. Line 160: "ten null directions" could be tied to "five lines, two
    directions each".
12. Line 176: the arc-mass statement is used later (lem:general-cyl, Step 3 of
    thm:general) and should be a numbered remark or part of thm:mass.
13. Line 179: `delta_1` is introduced and never related to `delta_0`.
14. Line 184: "(P2) with `rho^2 = eta delta`": add that for vertices not
    incident to the arc the choice of `delta_1` gives the second clause.
15. Line 232: remove or redirect the appendix pointers (circularity).
16. Line 244: "the local hypotheses above" should cite thm:general.
17. Line 251: the letters `A, B, h` are reused; `h` especially, two pages
    after `h_j`.
18. Line 278: "Notice the geometric meaning of the exponent" is a good remark
    with a throat-clearing opening.
19. Line 284: the parenthesis beginning "whereas local mixing" is a second
    argument; make it a sentence. "Supported only by exploratory numerics" is
    repeated at line 542; say it once.
20. Line 286: "QMC" is used in the verification section without being defined;
    here the method is spelled out. State the seed policy or drop the
    method detail from the body.
21. Line 289: the translation of Moessner-Chalker's `D, S, M` is helpful;
    `M` clashes with the incidence matrix and `D` with the Dirichlet form.
22. Line 297: hypothesis (b) carries a parenthetical consequence; move it to
    the proof.
23. Line 318: "as in Step 3" points forward.
24. Line 330: the hypothesis-usage paragraph is useful; it belongs before the
    proof as orientation.
25. Line 334: "By contrast" is the wrong connective; start a new remark for
    order 26.
26. Line 337: "hence the unbounded limit measure has zero spectral gap" needs
    one clause (a test function along a horn).
27. Line 343: both meanings of `y` in one sentence.
28. Line 348: `f` as function and as dimension in one statement.
29. Line 371: forward-defined `delta_0`; restated hypotheses.
30. Line 460: (eq:general-theta) mixes `|.|` and `|.|_infinity`.
31. Line 485: `tau` reused for the time lag.
32. Line 513: "spectral measures" should be "normalized spectral measures";
    "Notice that".
33. Line 515: the Kuwae-Shioya paragraph is optional background; mark it as a
    remark.
34. Line 518: "physical critical points" is used before "physical" is
    defined (Appendix B).
35. Line 524: non sequitur; and the conjugation statement should give the
    explicit operator once.
36. Line 530: say that `12ab` is the product of two eigenvalues (the Hessian
    on the quotient is `5 x 5`, the display has four factors).
37. Line 549: wrong theorem named.
38. Line 570: `N^m` clashes with `N`.
39. Line 843: "We halve `delta_0`": state the final `delta_0` once.
40. Line 1114: dangling pointer to the evidence bundle.
41. Line 1116: "two `+1` and two `-1` ratios" needs "among the four indices
    other than the two rows", and the remark that the diagonal zeros kill the
    other two terms.
42. Line 1118: the argument gives length exactly two; say so and the final
    "equality holds throughout" becomes a confirmation, not the source.
43. Line 1120: the sentence defining `G` and `H` is garbled ("modulo ...
    (`|H| = 60`) preserving `+-C_6`").
44. Line 1124: the bullet on quartic points has nested parentheses carrying
    the irreducibility argument; make it sentences.
45. Line 1132: justify `E(0, phi) >= E_s`.
46. Line 1137: "not load-bearing" is an architectural metaphor; "byte-
    reproducible manuscript build" is not evidence for any claim.
47. Figure 1: the in-figure labels are small at the rendered size; the right
    panel prints `E = -15` while the caption says "zero-energy". Check that
    the highlighted circle is distinguishable without colour.
48. Bibliography: `strogatz` (Abdalla et al.) lacks volume and pages;
    `moessner` lacks the page range and DOI; `lms` lacks the volume year;
    `holmescerfon` lacks pages; `halmos` lacks a DOI; `bovier`, `halmos`,
    `muckenhoupt`, `bakryemery`, `hwang` are cited without theorem or page.
49. Spelling: unify "neighbourhood/neighborhood" and
    "parametrize/parameterize".
50. First mention of the companion paper (line 86) is "as in [1]"; name it by
    title.

## 6. Recommendation

**Minor revision.**

Justification. I checked every theorem and lemma listed in the brief and
found no mathematical error. The order-ten results (thm:graph, thm:bridge,
lem:comparison, thm:mass, thm:cap, thm:time) are correct and verifiable by
hand; my independent numerics agree. The analytic core (thm:poincare,
thm:general-markov and the twelve lemmas of Appendix A) is correct as far as a
line-by-line reading can establish, and is carefully written. The order-six
census is a sound degree-saturation argument whose computational inputs are
clearly delimited.

What keeps this from "accept" is not correctness but finish: one main result
(the Arrhenius law at order six) has no formal statement and leans on an
imported theorem whose hypotheses are not laid out; the fixed-radius
statements of thm:time and thm:markov need a reconciling remark and the
main-results list needs to match thm:cap; the notation is overloaded to a
degree unusual for a paper of this care; several pointers do not resolve in
the rendered PDF; and the literature paragraph omits three neighbouring
bodies of work. None requires new mathematics. I would not need to see the
paper again if items 1-3 and 5 of the major comments are addressed; item 4
is for the editor's policy on computer-assisted work; item 6 is a judgement
call for the author.

## 7. Style-guide conformance

Checked against each section of `papers/style-guide.md`. README items were
not assessed because the README was outside the material I was permitted to
read. The wording of the "AI assistance disclosure" and of the
Acknowledgments is not assessed.

### Stylistic model

- Central idea visible early: **conforms** (line 30).
- Severe skeleton, main theorem early: **partly**. The (A)-(F) list is early
  and nearly precise, but (C) and (E) are looser than the theorems (Section 3
  above), and five results live in running text. Fix: tighten (C), (E);
  promote (eq:gapupper) and (eq:sixgap) to propositions.
- Calm tone: **conforms**. No self-advertisement found. "canonically forced"
  (line 130) is the only inflated phrase.
- Expand where understanding is won: **conforms** for Appendix A;
  **partly** for thm:graph, whose proof is compressed at two tested steps.
- Trust boundary marked: **partly** (major comment 4).

### Governing principles

1. Lead with object, question, result: **conforms**.
2. Every word tells: **partly**. Repetitions: the higher-energy-minima caveat
   (lines 284, 513, 515, 542); Landim-Marcondes-Seo and Hsu twice each in
   line 38; hypotheses of thm:general restated at line 371.
3. Hierarchy: **partly**. Section 4's second paragraph gives a side remark
   (uniqueness of the quartic) the same weight as the normal form.
4. Natural strength with hypotheses visible: **partly**. Abstract "Switching
   is thus polynomially slow"; (C) with full conductance; (E) "any finite
   graph".

### Layered exposition

- One-clause gloss at first use: **partly**. Conference matrix is glossed in
  the abstract; "horn" (line 130), "plateau", "physical" (line 518),
  "capacitary", "two-graph", "switching" are not glossed at first use.
- Translate at interfaces: **conforms** (optics vocabulary restricted at
  line 86; Moessner-Chalker's counting translated at line 289), except the
  slip at line 130.
- Conventions stated: **conforms** (volume normalization, couplings not
  divided by `n`, time unit, quotient metric at lines 7-15).
- Roadmap before multi-stage arguments: **conforms** (lines 355, 391, 843).
- Optional background in remarks: **partly** (lines 58, 515 are optional
  background in the main line).
- Concrete example first: **conforms** (order ten precedes the general
  theorem).

### Two-track architecture

- Four rhetorical levels distinguished: **conforms** in the introduction.
- Conceptual overview before literature: **conforms**.
- Model case named with its scope: **conforms** (lines 289, 549).
- Unconditional versus computational layers separated: **partly**. Done well
  in the census proof; not done for (F), which mixes a census, a computed
  graph and an imported spectral theorem.
- One job per navigational device: **conforms**.
- First-pass guidance before dense proofs: **conforms** for Section 8;
  absent for the census proof beyond "Division of labour".
- Results-and-mechanisms table: **does not** (none). A three-row table
  (order ten, general `d`, order six) with mass scale, capacity scale,
  timescale and mechanism would replace prose at lines 26, 278, 328 and 396.
- Conceptual diagram: **partly**. Figure 1 contrasts the landscapes; there is
  no diagram of the core/horn/exterior decomposition, the one place where a
  picture would replace a page of description.
- Density preserved: **partly** (duplications listed above).

### Introductions and abstracts

- Abstract answers object, theorem, mechanism, consequences: **conforms**.
  Mechanism is one sentence. "We prove" is used.
- Abstract not a table of contents: **partly**. Ten sentences covering six
  results; the last three sentences (order six, cut eigenvalues, general
  theorem) read as a list. Suggest merging the cut-eigenvalue sentence into
  the conductance sentence.
- Exact counts only when distinguishing: **conforms**.
- Introduction bullets (notation as needed; theorem on page 1-2; key-idea
  paragraph; structural contrast; novelty account; conceptual versus finite
  verification; roadmap): **conforms**, with the roadmap folded into line 40.
  The conceptual/finite distinction is one clause at the end of line 32;
  adequate.
- No repeated novelty disclaimers: **conforms**.

### Default opening sequence

**Conforms** (object, results, key idea, strategy, literature, in that
order).

### Programme papers

- Front matter free of programme banners and ordinals: **conforms**.
- Companion named by title at first mention: **does not** (line 86 cites
  [1] without its title). Fix: name the title once.
- Coda: none present; nothing to assess.

### README math; README DOI and citation hygiene

Not assessed (README not read). In the paper body, the concept DOI is cited
(line 1137) and no version DOI of the paper itself appears: **conforms** to
the body-prose part of the rule.

### Theorem and proof architecture

- Lead with the form carrying the contribution: **conforms**.
- One theorem, one scale: **partly**. thm:general combines mass, capacity and
  hitting time; thm:six-census combines a scheme-theoretic count, a real
  census and a flow-connection graph. Both are readable but the second would
  split naturally.
- Stable semantic identifiers: **conforms** for theorem-like statements and
  displays (`thm:general-markov`, `eq:junction-horn-poincare`, and so on).
- No hard-coded numbers or `\tag`: **conforms**. External numbers (Michel's
  Theorem 7.1, Hsu's Thm. 1.2) are correctly typed as literals.
- Classical inputs and finite steps identified before the proof:
  **partly**. Exemplary in Appendix A and the census; for thm:time the
  Bovier et al. identity is cited only after the proof (line 278); for
  thm:bridge Halmos is cited at the end.
- Strategy paragraph with the bottleneck named: **conforms** (lines 32, 355,
  391).
- Conceptual reduction separated from finite exclusion: **conforms** in the
  census proof.
- Orientation before subtle steps: **conforms** in Appendix A.
- "clearly/obviously/it follows": **conforms** (none at a tested step).
- No checker filenames in proofs: **conforms** in the rendered text. But the
  phrase "the evidence bundle named at the end of the proof" (line 1114)
  points at something that does not render. Fix: "named in the section
  Computational verification".

### Computational and formal evidence

- Five categories distinguished: **partly**. Text proofs, imported results
  and certificate-style computations are distinguishable; the status of the
  Lean fragments relative to the text proofs is not stated (cross-check or
  input?).
- Search domain, completeness, symmetry reduction, exact arithmetic,
  acceptance criterion for each essential computation: **partly**. Given for
  the census in outline (orbits in named number fields; rank and obstruction
  at boundary points); not given for the order-26 search beyond "exact
  complete search over all sign vectors".
- Artifact, entry point, toolchain version, inputs, seed policy, expected
  output, resources, archival version: **partly**. Entry point, Python and
  SymPy versions, Lean version, manifest and concept DOI are given; seed
  policy for the quasi-Monte Carlo estimate, expected outputs and resource
  requirements are not.
- Certificate-checked, reproduced or trusted: **partly**. "Independently
  written replay" is stated; for order six the replay covers only "the
  rational and combinatorial subset", so the algebraic Hessian and Jacobian
  identities are trusted SymPy executions. Say so in those words.
- Formal result: theorem names, axioms, admitted declarations,
  correspondence: **does not**. Only the Lean version and a per-theorem
  "completely/fragment" label are given; scope is deferred to a README.
  Fix: two or three sentences listing what each fragment states and the
  axiom/admitted status.
- Formalization mentioned once in abstract or introduction: **does not**
  (it first appears at line 1137). Fix: one matter-of-fact sentence at the
  end of the strategy paragraph.
- No rhetorical use of the artifact: **conforms**.

### AI assistance disclosure (mandatory)

Presence and placement: **conforms** (unnumbered section immediately before
the bibliography). Wording not assessed. README copy not assessed.

### No process details

**Conforms** in the main. I searched for reviewer, referee, red team,
forecast, registered, fixed before, draft: only "drafting" inside the
disclosure. Borderline items that describe how work was done instead of what
is certified: "In an exploratory numerical check, 1000 independent L-BFGS-B
runs ..." (line 542) is acceptable as a stated evidence boundary; "the
manuscript build is byte-reproducible under a pinned Nix TeX toolchain"
(line 1137) is build process and certifies no claim. Fix: drop the latter.

### Literature, novelty, and tone

- Source cited at theorem or page level: **partly** (minor comment 48).
- Citations used in proofs verified against the source: cannot be assessed
  from the manuscript; I did not verify them. Michel's theorem is the one
  that matters.
- Known object / classification / data / new consequence distinguished:
  **conforms** (line 34 is careful about what Schmidt-Luban and Schmidt
  already give).
- Generous and scrupulous related work: **partly** (three omissions, major
  comment 5).
- Priority boundaries stated once: **partly** (Hsu and
  Landim-Marcondes-Seo twice in line 38).
- No long description of neighbours merely to distinguish: **conforms**.
- No venue-directed or review-dialogue prose: **conforms**.
- Novelty claims proportionate: **conforms**; "at present the only known
  instance" (line 289) is properly hedged.

### Terminology and notation

- One notation, one role: **does not** (Section 4 above). Fixes: rename the
  test function in thm:poincare; use `y_perp` for the tube coordinate from
  Section 5; rename the Eyring-Kramers prefactor; rename the coefficients in
  the proof of thm:graph; one radius threshold.
- No near-synonyms: **partly** (vertex/junction/binary state; valley and five
  other names for the neighbourhood).
- Two established terms given once: **conforms** (transmission eigenvalues
  versus squared singular values, line 86).
- Ambiguity warned once: **conforms** (line 86; line 549 for `kappa`).
- Acronyms defined: **partly** ("QMC" at line 1137; "L-BFGS-B" is standard).
- Semantic over implementation notation: **conforms**.
- Title case: **conforms**.
- Front-matter date is month and year, current: **conforms** ("December
  2026").
- Domains, quantifiers, conventions stated before use: **partly**. Good at
  lines 7-15; (P2) uses a chart before it is introduced; `delta_0` in
  thm:general-markov is defined by forward reference; "flat torus" for the
  quotient is asserted late.
- Statements, examples, tables, computations synchronized: **partly**
  ((C) versus thm:cap; "zero-energy" versus `E = -15` in Figure 1).

### Figures, tables, and exact data

- Each figure has a job: **conforms** (Figure 1 the contrast, Figure 2 the
  complementary roles of the cut spectrum).
- Legible at publication size and without colour: **partly**. Figure 1's
  in-figure labels are small in the rendered page I inspected; the
  highlighted circle relies on colour. I did not inspect Figure 2 at
  resolution.
- Captions define encodings and state the point: **conforms**; Figure 2's
  caveat ("regular-arc limiting expressions, not finite-temperature densities
  at the junctions") is a model caption sentence.
- Tables for repeated comparisons: **does not** (no table; see the
  results-and-mechanisms suggestion above).

### Sentence and paragraph discipline

- One job per paragraph: **partly** (lines 121-130; line 38; line 284;
  line 524).
- Topic sentence first: **conforms** mostly.
- Verbs over nominalizations, no metacommentary: **partly**. "Notice that"
  three times (lines 130, 278, 513).
- Overloaded sentences broken: **partly** (line 130; the quartic-points
  bullet at line 1124; line 1120).
- Filler phrases: **conforms** (none of the listed phrases found).
- Generic register and syntax: **conforms**; I found no clusters of the
  listed vocabulary.
- Canned rhetorical moves: **conforms**. The closing contrast at line 536 is
  content, not ornament.
- Architectural metaphors: **does not** at line 1137 ("not load-bearing").
  Fix: "no theorem depends on them".
- Parentheses clarify locally: **does not** at lines 130, 284, 334, 1124.
- Lists reveal parallel structure: **conforms** ((A)-(F), (P1)-(P2),
  (J1)-(J3)).

### Conclusions and open problems

- End mathematically: **partly**. The numbered text ends with open problems,
  which is right; but after the appendices the last substantive section
  before the fixed back matter is "Computational verification". Consider
  placing it before the appendices' end or as a lettered appendix preceding
  Appendix B, so that the reader's last mathematical impression is not an
  inventory of scripts.
- Conceptual bridge restated: **does not** (there is no concluding
  paragraph; the last sentence of Section 9 does part of this job).
  Optional under the guide.
- Proved boundaries separated from extensions: **conforms**.
- Few concrete open problems: **conforms** (three, each actionable; the
  third could name the expected crossover scale).

### Revision and review protocol

Items 1-2 (theorem statements and section openings tell a coherent story;
each paragraph has a job): **partly**, as detailed above. Item 4 (clean
build): the rendered PDF has no unresolved references in its text layer.
Item 8 (red-team each overview against the proof spine): the (A)-(F)
overview fails this in (C) and (E) as noted. The remaining items concern the
author's process and cannot be assessed from the manuscript.
