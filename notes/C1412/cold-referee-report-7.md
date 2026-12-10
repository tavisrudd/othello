# Referee report 7 (cold read): conference-noise-metastability

Manuscript: *Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators*
(`papers/conference-noise-metastability/`, `main.tex` + `body.tex`, rendered `main.pdf`).
Venue level assumed: PTRF / AHP / CMP. Line numbers refer to `body.tex` unless stated.

What I read: the full source, the rendered figures, `README.md`, `verification/README.md`,
the head of `lean/README.md`, and `papers/style-guide.md`. I ran
`python3 verification/verify.py --check` (passes). I checked the order-six proposition against
the text of Michel's paper (arXiv:1702.01837). I did not read earlier reviews, plans or git
history. I could not check the other cited theorem numbers (Lee–Seo, Landim–Lee–Seo, Hsu,
Wang–Zhu, Kuwae–Shioya, Avelin–Julin–Viitasaari, Post–Simmer) against their sources.

## 1. Summary and contribution

The paper studies the reversible diffusion `L = ε∆ − ∇(U+εV)·∇` on `T^10/S^1`, where `U` is the
Kuramoto energy of ten identical oscillators with Paley(9) conference couplings, shifted to have
minimum zero. The claims are:

1. `thm:graph`: the zero set of `U` is a connected graph, thirty geodesic arcs joining six binary
   states in the pattern of a doubled `K_6`.
2. `thm:bridge`: along an arc the Hessian spectrum is `ℓ(1 ± sqrt(1 − h_j sin²2τ))`, with `h_j` the
   squared singular values of a cut block of the coupling matrix; at order ten `h_j = 8/9` thrice,
   so three transverse stiffnesses vanish quadratically at each endpoint.
3. `lem:comparison`, `thm:mass`: at a binary state the effective potential is an explicit
   nonnegative quartic `q` vanishing on five lines; `Z_ε ~ K ε^{7/2} Σ e^{−V(s_i)}`, the Gibbs
   measure concentrates on the six states, and `U/ε → Gamma(7/2,1)`.
4. `thm:cap`, `thm:time`: `ε^{−5}` times the capacity converges to an electrical-network energy
   with arc conductance `g = √30 π⁴/96` at `V=0`; the mean hitting time from the capacitary
   law is `~ ε^{−3/2} K e^{−V(s_i)} / Σ g_{e,δ,V}`; a one-sided bound `λ_j ≲ 12g/K · ε^{3/2}`.
5. `thm:general`, `prop:three-torus`: the same statements for any potential on a flat torus
   whose zero set is a graph of geodesic arcs meeting at nondegenerate quartic junctions with a
   common number `d>2` of soft directions; an explicit `d=3` example on `T^3`.
6. `thm:poincare`: a local Poincaré inequality on a junction cylinder of radius `δ` with
   constant `Cδ²` (gap `≳ ε/δ²`) for `ε ≤ c_0 δ⁴`.
7. `thm:markov`, `thm:general-markov`, `cor:conditioned-start`: `L²(μ_ε)` resolvent and semigroup
   convergence, hence convergence of finite-dimensional distributions of the valley index on the
   timescale `ε^{−(d+2)/4}` to the reversible chain with rates `g_{e,V}/m̃_i`, for the stationary
   process and for starts with uniformly integrable density relative to the conditioned
   stationary law.
8. `thm:six-census`, `prop:six-arrhenius`: for six oscillators the landscape is Morse with twenty
   minima and thirty index-one saddles forming the dodecahedral graph, and the low spectrum is
   `ϰ μ_k e^{−ΔE/ε}(1+O(ε))` with `μ_k` the dodecahedron Laplacian eigenvalues.

The new mathematical content for the primary audience is items 3–7: a metastability theorem in
which wells and "saddles" lie at the same energy, the wells being quartic singular points of a
connected minimum set and the bottlenecks being the regular one-dimensional strata. The mass
law is a singular Laplace integral; the capacity is a tube computation; the genuinely new
analytic step is the local Poincaré inequality on a region whose rescaled limit has no spectral
gap, and the matching of horn slice averages to the one-dimensional arc limits.

## 2. Significance and scope

The mechanism (volume-driven selection and polynomial switching times with no barrier) is of
real interest to the metastability community, and the paper gives a complete, explicit example
with closed-form constants, which is rare. The general theorem shows that the example is not
an accident of symmetry. The explicit link to Moessner–Chalker mode counting and the `d>2` /
`d=2` dichotomy will interest the order-by-disorder audience.

Limits on significance that an editor will weigh:

1. The class covered by `thm:general` is narrow: flat torus, straight arcs through each vertex
   along whole lines, the same `d` at every vertex. Only two instances are exhibited, the order-ten
   network and a product-type toy potential on `T^3`. The paper itself records that the
   next Paley order leaves the regime (line 378).
2. The dynamical result is convergence of finite-dimensional distributions for stationary or
   near-stationary starts. There is no tightness, no pointwise start, no convergence of the
   order process, and the hitting-time law holds only for the capacitary start. The manuscript
   says this plainly (lines 36, 478, 562–567). Compared with the resolvent literature it cites
   (uniform over starting points in a well), this is a weaker mode of convergence, obtained in a
   harder geometry.
3. At order ten the absence of higher-energy local minima is not proved, so the spectral bound
   is one-sided and "switching" is established for the stationary process only. The title and
   the abstract's "Switching is thus polynomially slow" read more strongly than this.
4. The order-six part is a different kind of mathematics (a Bézout count with computer algebra
   plus an application of Michel's theorem). It is a pleasant contrast, not a result the
   primary audience needs for the main theorem.

On balance the contribution is suitable for the stated venue level if the exposition and the
structural points below are repaired; the scope limits in items 2–3 are acceptable provided the
front matter states them as precisely as the Scope paragraph does.

## 3. Correctness

I found no mathematical error. The gaps below are of two kinds: constants whose order of choice
is not pinned down, and proofs by reference to an argument written for a special case.

### 3.1 Items recomputed independently

| Item                                   | Location          | Result                                             |
|----------------------------------------|-------------------|----------------------------------------------------|
| Cell-matrix spectrum, Gram `12I−2J`    | 58–65             | agrees                                             |
| Two-projection block algebra, `λ_j^±`  | 111               | agrees, including the multiplicity `n/2−k`         |
| `sqrt(det H_⊥) = 96√2 sin³2τ`          | 120–123           | agrees                                             |
| Arc speed `√(48/5)`, length `2√15π/5`  | 119               | agrees                                             |
| `Q(u) = (13p₂² − 20p₄)/8`              | 132–139           | agrees (`‖P_−b‖²` via `(3I+J)^{−1}`)               |
| Horn stiffness `5s²/9` two ways        | 142               | agrees                                             |
| `K` polar form, Jacobian 9             | 163–171           | agrees                                             |
| `g^{−1} = 16√30/(5π⁴)`, `g ≈ 5.5576`   | 252–257           | agrees                                             |
| `K/(10g) ≈ 2.21`, `12g/K ≈ 0.543`      | 304               | agrees given `K ≈ 122.88`                          |
| Simulation constants `τ₀`, `c ≈ 2.37`  | 490–494           | agrees (`∫csc³` in closed form)                    |
| `T^3`: `m_i = Γ(1/4)³/2`               | 370–374           | agrees                                             |
| `T^3`: `Z ~ 4Γ(1/4)³ ε^{3/4}`          | 362               | agrees                                             |
| `T^3`: `H_⊥ = 2sin²s·I`, `g_e = 2`     | 368, 374          | agrees                                             |
| `T^3`: hitting limit `Γ(1/4)³/24`      | 363, 374          | agrees (six arcs of conductance 2)                 |
| `T^3`: `Q = 8Γ(1/4)^{−3}∆`, spectrum   | 364, 374          | agrees (`4/m_i`; cube eigenvalues 2, 4, 6)         |
| Exponent identities                    | 1111–1114         | agree                                              |
| Witten conjugation, `ϰ` from `Υ`       | 527, 531–540      | agrees with the classical Eyring–Kramers prefactor |
| Order six: restricted energy, strip    | 1252–1256         | agrees; `ΔE = 2(1−a)² + (1−2b)²`                   |
| Bézout count, Euler characteristic     | 1242–1250         | agrees                                             |

### 3.2 Quartic junction mass law and comparison lemma (`lem:comparison`, `thm:mass`)

Correct. The comparison `|R(x)| ≤ C|x|⁴ dist(x,L)²` (line 159) uses that the nearest point
`x_0` on the union of lines satisfies `|x_0 + t(x−x_0)| ≤ |x|`; this holds because `x_0` is an
orthogonal projection onto a line through the origin, and one clause saying so would help. The
dominated-convergence step of `thm:mass` (line 184) is complete given `eq:compare`. The Gamma
law by Laplace transform is correct. The heat-capacity paragraph (line 187) is correct because
exponential moments converge.

Gap, small: `thm:mass` asserts the local scaled law "conditionally on any fixed sufficiently
small neighbourhood" (line 181), while the proof treats the neighbourhood in sheared
coordinates. For an arbitrary neighbourhood one needs the statement that the difference of two
neighbourhoods carries mass `O(ε⁴)`; this is the arc estimate two sentences later and should be
invoked there.

### 3.3 Capacity theorem (`thm:cap`)

Correct for ten oscillators. Upper bound: the test function is admissible and the patching
region lies where `U` is bounded below. Lower bound: clipping gives the `L²` bound needed for
weak `H¹` compactness on each rescaled cylinder; (P2) with `η/2` places the collars in the
plateau sets; lower semicontinuity and Cauchy–Schwarz give the sum over arcs.

Gap, structural (see Major comment 2): the general-dimension capacity limit, which
`thm:general`(2), `lem:general-cyl`(iii), `lem:profile`(ii) and therefore `thm:general-markov`
all use, is never proved as a statement. It is asserted three times by reference to the
ten-oscillator proof (lines 250, 345, 904: "the argument then applies word for word"), and the
paragraph at line 250 cites `lem:tube-limit` and `lem:profile` for it, while `lem:profile`(ii)
cites `lem:general-cyl`(iii) back. The dependence is not circular (only the first assertion of
`lem:profile`(ii) is needed for the upper bound), but the reader has to establish that. In the
general setting two facts used silently should be stated: distinct arcs are disjoint away from
vertices (it follows from `H_⊥>0` on open arcs, and is first asserted at line 1083), and the
lower bound is for the sum over arcs, which `eq:junction-Fe-energy` (one arc at a time) does not
give.

### 3.4 First-passage law (`thm:time`) and the spectral bound

Correct. Testing `−Lu = 1` against the equilibrium potential gives
`∫u de_{A,B} = ∫ h e^{−U/ε−V}`, and `thm:mass` and `thm:cap` give the two asymptotics. The
min–max bound `eq:gapupper` is correct and correctly labelled one-sided.

### 3.5 General principle (`thm:general`) and `prop:three-torus`

Steps 1–5 are correct. All four constants the editor asked about are right:
`m_i = Γ(1/4)³/2` (so the partition function constant is `4Γ(1/4)³`), arc conductance `2`,
hitting-time limit `Γ(1/4)³/24`, generator `8Γ(1/4)^{−3}∆` with eigenvalues `16, 32, 48` times
`Γ(1/4)^{−3}`.

Gaps:

1. Line 333 introduces a radius called `δ_0` and line 337 requires `δ ≤ 1/(2C')`; the statement
   (line 318, 325) says only "small" and "fixed sufficiently small `δ`". These are not tied to the
   `δ_0` of the appendix (see 3.7).
2. Step 2 (line 337) splits off the shell `δ/2 ≤ |x| ≤ δ` because the ambient ball truncates the
   fast variables. The bound given is right, but the uniform Laplace statement for `|x| ≤ δ/2`
   is asserted without the domination that makes the `1+o(1)` uniform; one line citing the lower
   bound on the fast Hessian suffices.
3. The statement assumes a common `d` but the proof never says where. It is used so that all
   vertices share the mass scale `ε^{f/2+d/4}` (weights `m_i e^{−V(i)}`, the Gamma law, and a
   single timescale). The closing paragraph (line 349) lists where each hypothesis is used and
   omits this one.
4. `prop:three-torus` verifies (a), the zero set of `q`, the spherical Hessian, `H_⊥>0` and
   distinct endpoints. It does not say that (b) holds with remainder `O(|x|⁶)`, though the
   displayed expansion gives it, nor that `ker D²U = R³` so `d=3`, `f=0`. Both are immediate.

### 3.6 Local Poincaré inequality (`thm:poincare`, Appendix A)

I checked every lemma. `lem:neumann` (sign of the boundary term), `lem:cap-geometry` (i)–(v),
`lem:cap-measure`, `lem:fibre` (including the covariance formula and `|∇_xΦ| ≤ κ|Y|²`),
`lem:core`, `lem:horn` (Muckenhoupt constant `≤ κδ²/(d(d−2))`), `lem:exterior` (both
differential inequalities, the tail bounds `eq:junction-tails`, the averaging constant
`2^{d−2}/(c_3R_0^4)`) and the gluing in Steps 1–3 are correct. The three uses of
`ε ≤ c_0δ⁴` are correctly identified at line 860.

Gaps, all minor:

1. `lem:horn` bounds `∫_{Ω_k}|u − m_k|²` by `∫|u − ū_k(r_0)|²` without saying so (line 763–767);
   the phrase "law of total variance" hides the replacement of the mean by the anchor value.
2. `eq:junction-Z` (line 864) decreases `δ_0` again "after" the standing conventions declared the
   final value (line 579).
3. `lem:exterior` applies `lem:cap-geometry`(iv) on `[r_0, δ]`, which needs `δ ≤ δ_0`; stated.
   The lemma does not shrink `δ_0`, although line 579 says it does.

### 3.7 Markov-chain limit (`thm:markov`, `thm:general-markov`, `cor:conditioned-start`) and the `δ_0` convention

The proof in Appendix A is correct. I checked: the a priori bounds (Step 1), the weak form
against the capacity minimizer (Step 3), the four-term decomposition of
`|F_e(δ) − a_i^{(δ)}|` (Step 4), the linear-algebra estimate with `λ m̲` (Step 5), the nested
cylinder argument that makes `Θ(δ)` independent of `δ` (Step 6), the Weierstrass passage to
semigroups (Step 7) and the induction for finite-dimensional distributions (Step 8).
`lem:slice`, `lem:tube-limit`, `lem:trace` and `lem:profile` are correct. The corollary is
correct, including the uniform-integrability extension.

Stating `thm:markov` first and deducing it at line 480 from `thm:general-markov` is logically
sound: the verification of the hypotheses at line 481 (`N=9`, `d=4`, `f=5`, `H_f = 6I_5`,
`m_i = K`) is right.

The `δ_0` convention is where the manuscript is weakest, though nothing is false:

1. Three radii are in play: `δ_1` (line 197, ten oscillators, ambient balls), an unnamed "small"
   radius in `thm:general`, and `δ_0` (appendix). `thm:markov` takes `δ ≤ δ_0`, `thm:cap` and
   `thm:time` take `δ ≤ δ_1`, and line 486 compares the two theorems "at fixed `δ`" without
   saying `δ ≤ min(δ_0, δ_1)`.
2. The standing conventions (line 579) take `δ_0 ≤ ¼ min_e L_e`. This does not make the
   cylinders at different vertices disjoint: on a general flat torus the endpoints of a geodesic
   arc can be much closer in the ambient metric than `L_e`, and non-adjacent vertices are not
   controlled at all. `lem:general-cyl` (line 877) then asks `δ_f` to be "so small that the
   cylinders `Ã_i^{δ_0}` are pairwise disjoint", which no choice of `δ_f` achieves if two
   vertices are within `2δ_0`. The fix is one more condition on `δ_0`: less than half the least
   ambient distance between vertices, and less than the injectivity scale of the vertex charts.
3. `δ_f` is part of the junction data on which `ε_1`, hence `c_0`, hence the range
   `ε ≤ c_0δ⁴` depends (lines 575, 683, 822), but `δ_f` is shrunk later, in `lem:general-cyl`
   (line 877) and implicitly at line 387. The order of choice should be: `δ_0`, then `δ_f`, then
   `c_1`, `ε_1`, `R_0`, `c_0`.
4. `thm:general-markov` says "let `c_0` be the constant of Theorem `thm:poincare`, and let
   `δ_0` be the constant of that theorem" (line 426); `thm:poincare` asserts existence of
   `δ_0, c_0` only for the Poincaré inequality, while the Markov proof needs the further
   properties listed at lines 579 and 866. The intended reading (one `δ_0` satisfying everything)
   is stated at line 579 but contradicted by the later reduction at line 864.

A single displayed "choice of constants" at the head of Appendix A, listing every smallness
condition on `δ_0` and the order of the remaining choices, would close all four points.

### 3.8 Order six (`prop:six-arrhenius`, `thm:six-census`)

`prop:six-arrhenius`. I compared the proof with Michel's text. The citations match: separating
saddle points (Definition 2.1), type II (Definition 2.3: `φ(m̂(m)) = φ(m)`), the equivalence
relation (Definition 2.5), `p(α)` (2.16), `m_1(s), m_2(s)` (Lemma 3.3), the weights (4.7), the
matrix `Υ^α` on `Û_α^{(0)} × V_α^{(1)}` (5.20)–(5.22), Theorems 5.8, 7.1 and 2.8. The root
convention is applied correctly: the root is alone in its class, the remaining minima form one
type II class with `p(α)=1`, `m_2(s)` always lies in the augmented set (Michel's remark after
(5.22)), so the root column belongs to `Υ^α` and `Υ^{α*}Υ^α = ϰ∆_G` is the full Laplacian.
Theorem 7.1 gives exactly `#U_α^{(0)}` singular values with leading terms the nonzero singular
values of `Υ^α`, which is the count the manuscript checks. Michel's Theorem 1.1 states this
graph-Laplacian picture directly for one saddle level and one minimum level under a Hessian
normalization; citing it beside Theorem 7.1 would orient the reader.

Gaps:

1. "Every set `Ĥ_α(m)` is `{m}`" (line 531) is asserted. It needs Michel's (3.12) and the fact
   that each component of `{φ<σ_2}` contains one minimum; cite and say so.
2. The error `1+O(ε)` for a multiple `μ_k` deserves a clause: it follows from the classical
   expansions of `ζ_{α,k}` in Theorem 7.1 (or from Lipschitz dependence of singular values on the
   matrix).
3. Michel's framework is quoted as requiring a Morse function on a compact manifold without
   boundary; that matches his Section 2. No further hypothesis is needed.

`thm:six-census`. The degree argument is correct in outline. The boundary classification by
supports is complete (I rechecked the exclusion of the unbalanced splits). The isolation and
multiplicity argument at line 1242 is a Lyapunov–Schmidt reduction written in one sentence; it
would be cleaner to state the lemma: if `rank dF(p) = n−1` with kernel `v` and cokernel `w`
and `w^T D²F(p)[v,v] ≠ 0`, then `p` is an isolated zero of multiplicity two. That lemma gives
"exactly two" directly, and the count then confirms it.

The trust statement for this theorem is incomplete (Major comment 4): the completeness of the
census rests on the boundary ranks and on the distinctness of the quartic orbit points, and the
Morse indices rest on the Hessian characteristic polynomials; by line 1261 and the README table
these are covered by the SymPy bundle only, not by the independent replay.

## 4. Exposition and organization

Strong passages: the Key idea and Strategy paragraphs (lines 38–40); the opening of Section 8
(line 381) explaining why the limit measure has no gap; the paragraph at line 446 on the
mouth-matching difficulty and the two-radius trick; the remark at line 860 locating each use of
`ε ≤ c_0δ⁴`; the explanation of the root column at line 545; the Scope paragraph, which states
the limits of the result without hedging.

Points of friction:

1. The paper carries six threads (ten oscillators, the optical identity, the general theorem,
   the `T^3` example, the order-six census, the Arrhenius law) plus a simulation and two
   evidence layers. The main line for the primary audience is Sections 4–8 and Appendix A.
2. There is no single main theorem. The list (A)–(F) is a table of contents with pointers; the
   precise dynamical statement first appears at line 412, after the general section.
3. The introduction's model paragraph (line 21) and Related work (lines 42–46) are very long
   single paragraphs carrying several jobs each.
4. Section 8 interleaves statements, a description of appendix steps using symbols not yet
   defined (line 452: `m̲`, `ḡ`, `n_M`, `κ`), a corollary with proof, and only then the "Proof of
   Theorem `thm:markov`" (line 480).
5. Notation is overloaded (Minor comments 1–3).
6. The Poincaré decomposition (core, horns, collars, exterior, fibre) and the slice/tube
   matching have no figure; one schematic would replace a good deal of prose.

## 5. Major comments

1. **State one main theorem for ten oscillators in the introduction, at its true strength.**
   Define `K`, `g_{e,V}` and `Q` there and state (B)–(D) as a theorem: selection, capacity limit,
   and finite-dimensional convergence for the stationary and valley-conditioned starts. Bring the
   front matter in line with the Scope paragraph: the abstract's "Switching is thus polynomially
   slow" and the title's "Switching" are proved for stationary-type starts and for the
   capacitary hitting time; say so in the abstract in a clause.

2. **Prove the capacity limit once, in the generality used.** State the capacity theorem under
   the hypotheses of `thm:general` (dimension `N`, arbitrary plateau sets) with a complete proof,
   and make `thm:cap` its order-ten corollary. Remove the three proofs by reference (lines 250,
   345, 904) and the mutual citations between the proof of `thm:cap`, `lem:tube-limit`,
   `lem:profile` and `lem:general-cyl`. `lem:tube-limit` should carry the summed lower bound.

3. **Fix the constants once (Section 3.7).** Add the missing smallness condition on `δ_0`
   (ambient separation of vertices; chart injectivity), give the order of choice of
   `δ_0, δ_f, c_1, ε_1, R_0, c_0`, fold the reduction at line 864 into the standing conventions,
   name the radius in `thm:general` and relate it to `δ_0` and to `δ_1`, and correct the
   attribution of a reduction to `lem:exterior` at line 579.

4. **Classify the order-six evidence by trust level.** Appendix B says four inputs are "exact
   symbolic computations, certified by the order-six bundle". By the manuscript's own account
   (line 1261) the independent replay covers the rational and combinatorial subset only. State
   in the Division of labour paragraph which of the four inputs are independently replayed and
   which are single-implementation SymPy executions, in particular the boundary Jacobian ranks
   and quadratic obstructions, the distinctness of the quartic orbit points, and the Hessian
   characteristic polynomials. These carry the completeness of the census and the Morse indices
   that `prop:six-arrhenius` uses. Either add a replay for them or call them trusted executions.

5. **Decide what the order-six material is for, and size it accordingly.** For the primary
   audience it is a contrast, not a step in the main theorem. Either compress Section 9 and
   Appendix B to a statement plus a pointer to a separate note, or keep them and say at the
   start of Section 9 that nothing in Sections 2–8 depends on them. The same applies, more
   mildly, to the "optical" vocabulary of Section 3: the probability reader needs `eq:rates` and
   `eq:weight`, not the transmission interpretation.

6. **Say what would be needed for a process-level statement, or prove a first step.** The
   paper stops at finite-dimensional distributions and explains why (line 478). At this venue a
   referee will ask whether the local Poincaré inequality together with the stationary
   excursion bound gives convergence in a topology that ignores short excursions (for instance
   the soft topology used in the resolvent literature). If the tightness estimate is out of
   reach, state the precise missing estimate as a displayed open problem instead of prose.

7. **Scope of the general theorem.** State, as remarks with one-line reasons: why the common
   `d` is assumed and what happens otherwise (only the vertices of largest `d` carry mass);
   whether straightness of the arcs at the vertex and flatness of the torus are used beyond the
   isometric tube charts and `eq:junction-charts`; and that the other conference matrices of
   order 26 are not covered by the Paley(25) computation.

8. **Related-work citations at theorem level.** The introduction cites many results by
   theorem number, two of them preprints (Hsu; Wang–Zhu). I verified only Michel. Each
   numbered citation used to position the result (lines 36, 46, 187, 488) should be rechecked
   against the source, and the comparison with Wang–Zhu, the closest neighbour, deserves two
   precise sentences on hypotheses (isolated singular components joined by a Morse saddle
   there, a connected zero set with no saddle here).

## 6. Minor comments

1. Notation clashes. `B`: the `10×6` matrix (64), a diagonal block (101), the target set (269),
   the incidence matrix (541). `G`: the dodecahedral graph (507), the symmetry group (1244),
   and `G(10,2)`. `H`: the coset (1244) beside `H_m`, `H_s`, `H_⊥`. `h`: cut eigenvalues (101),
   equilibrium potential (269), semiclassical parameter (527), densities `h_ε` (459), `h_φ`.
   `m`: overlaps `m_j` (91), vertex masses `m_i` (320), means `m_0, m_k` (836), minima (529).
   `N`: torus dimension and the manifold `N^m` (593). `λ`: eigenvalues, resolvent parameter, and
   the cap marginal `λ_r` (921). `α`: cap radius (627), Michel's class (529), the saddle angle
   (1256). `w`: weights `w_e`, coordinates `w_j` (1225), vectors `w_r` (1195), the left null
   vector (1242). `u`: junction coordinates (129), hitting time (287), test functions.
2. Line 572 says the appendix `κ` "is unrelated to the edge rate `κ` of Section 9"; Section 9
   writes `ϰ`. The README writes `κ` for the prefactor.
3. Lines 26 and throughout: binary state, vertex, junction, valley, well, cylinder, ball,
   plateau set, overlap set. The first three name one object; pick one after line 26.
4. Lines 866, 945, 975 cite `eq:general-exponents`, which is displayed only at line 1113 inside
   a later proof. Move the identities to the standing conventions.
5. Line 142: "the quartic core carries zero resistance at leading order" is a heuristic stated
   as a conclusion; point to `lem:slice`(iii), which quantifies it as `O(δ^d)`.
6. Line 159: say that the nearest point is an orthogonal projection onto a line through `0`.
7. Line 197: `δ_1` is defined through "the least distance between distinct binary states";
   give the value or say in which metric.
8. Line 273: the equilibrium measure is defined by a weak formula; state that `∂A` is a sphere
   so the potential is regular, or cite the standard reference for the definition.
9. Line 298: "uniform on the unit sphere by polarization" needs the six basis extensions to
   be asymptotically orthogonal; say that cross terms vanish because the supports of the
   plateau values carry all the mass.
10. Line 349: add where the common `d` is used.
11. Line 353: "every vertex has even degree" is a consequence worth stating in the theorem.
12. Line 387: "Taking `δ_f` small enough that the six cylinders are pairwise disjoint" has the
    same issue as Section 3.7 item 2 for the general case.
13. Line 399: the strategy paragraph says the fibre step "uses `ε ≤ δ²`"; add "and
    `ε ≤ ε_1`", as line 721 does.
14. Line 452: this paragraph describes Steps 5–6 of an appendix proof with undefined symbols;
    move it to the appendix or define the symbols.
15. Line 486 compares `thm:time` and `thm:markov` "at fixed `δ`"; the two theorems use
    different neighbourhoods (balls and cylinders) and different radii bounds.
16. Line 488: "the proof above" refers to a proof that is below, in Appendix A.
17. Line 494: the observed ratio to `ε^{1/2}` stays between 2.21 and 2.29 against the
    prediction 2.37; say whether the gap closes as `ε` decreases or is a discretization bias.
18. Line 505: "the Arrhenius regime sets in only for `ε ≪ 0.03`" is the one place where the
    two regimes could be compared quantitatively; a sentence on the crossover at order six
    would help the physics reader.
19. Line 521: `λ_1 = λ_2 = λ_3` "to leading order"; if the symmetry group acts irreducibly on
    this eigenspace the equality is exact, which is worth saying.
20. Line 531: cite Michel's (5.20)–(5.22) for `Υ^α`; Theorem 7.1 restates it.
21. Line 868: "every null direction of `q_i` is the initial direction of exactly one arc" uses
    that edges join distinct vertices (no arc returns along the opposite ray); say so.
22. Line 1242: the sentence beginning "For each of the thirty boundary points" carries the
    rank, the obstruction, the elimination, isolation and the length bound; split it and state
    the multiplicity-two lemma.
23. Line 1248: the irreducibility of `f` over `Q(i)` is argued inside a parenthesis in a
    bullet; make it a sentence of the proof.
24. Line 1256: state that the unstable direction is tangent to the invariant torus before
    using the restricted flow (the restricted second derivative `−4(1−a)` over `|∂_ψ|² = 2`
    reproduces the eigenvalue `2a−2`; one clause).
25. Figure 1 is cited in the introduction and placed inside Section 2 in the PDF (page 6).
    Its right panel distinguishes the two arcs of the highlighted circle by colour only.
26. Figure 3(b): the four series are shades of one colour; the markers differ but are small at
    print size.
27. Bibliography: several entries lack page ranges (Holmes-Cerfon et al., Jimbo–Morita, Lin,
    Leimkuhler–Matthews).
28. Supporting material: `verification/README.md` line 39 says the Michel import for
    `eq:sixgap` "sits outside a theorem environment"; in the manuscript it is now inside
    `prop:six-arrhenius`. `lean/README.md` line 20 says "all ten labelled theorem-like
    environments" beside a snapshot that counts more claims.
29. The two `\boxed` displays (lines 134, 223) are the only boxed formulas; the box adds
    emphasis the text does not need.

## 7. Style-guide conformance

By section of `papers/style-guide.md`. The wording of the "AI assistance disclosure" block is
excluded from this review and is not assessed.

1. **Stylistic model.** Partly conforms. The central idea is visible early (Key idea, line 38)
   and the tone is calm; no self-advertisement found. The "severe skeleton" fails on two
   counts: no precisely stated main theorem early, and secondary branches (order six, optical
   vocabulary, simulation) compete with the main line.
2. **Governing principles.** Principle 1 conforms. Principle 2 partly: lines 250, 345, 904
   repeat one claim; lines 448–452 and 486 repeat the truncated/full conductance distinction.
   Principle 3 partly: the audit-level paragraph at line 452 and the census detail of Appendix B
   get the same weight as the main results. Principle 4 conforms in the body; the abstract's
   "Switching is thus polynomially slow" is stronger than the Scope paragraph.
3. **Layered exposition.** Mostly conforms. Glosses at first use are present for conference
   matrix (abstract, line 8), capacity (line 30), local Poincaré inequality (line 40), horns
   (line 40), switching (line 91). Conventions are stated where fields differ (volume
   normalization, coupling normalization, line 13 and 21). Missing: a gloss for "plateau set"
   before (P1)–(P2), for "equilibrium potential" for the non-probabilist, and for "real log
   canonical threshold" (line 187). A concrete example precedes the general theorem, as asked.
4. **Two-track architecture.** Partly conforms. The four levels are separated in the
   introduction. Missing: a first-pass instruction before Appendix A saying which outputs to
   retain; a results-and-mechanisms table for the repeated pattern (general `d`, order ten,
   `T^3`: mass exponent, capacity exponent, timescale, constants); a conceptual diagram of the
   junction decomposition. Line 452 duplicates a proof summary.
5. **Introductions and abstracts.** Partly conforms. The abstract answers the four diagnostic
   questions and says "We prove". Violations: it is long and its last sentence lists the general
   hypotheses in full, which reads as a table of contents; the mechanism takes more than the
   one sentence allowed. The README lede matches the abstract in substance. The item-by-item
   check "recorded in its card" is outside what I may read.
6. **Default opening sequence.** Partly conforms: object, results list, key idea, strategy,
   literature, in that order. The "principal theorem stated precisely" step is replaced by the
   list (A)–(F).
7. **Programme papers.** Conforms. No banner or ordinal; the companion is named by title at
   first mention (line 96) and cited thereafter.
8. **README math.** Conforms on inspection: no `\operatorname`, superscripts single-token or
   braced.
9. **README DOI and citation hygiene.** Conforms: one concept-DOI badge with the original
   publication line; the Citation section uses the concept DOI; no pre-deposit disclaimer.
10. **Theorem and proof architecture.** Partly conforms. Semantic labels throughout; no
    `\tag`; displays cited by `\eqref`. Violations: `thm:cap` and `thm:general` mix scales (the
    order-ten proof carries the general claim); classical inputs are identified before the
    appendix proofs but not before `thm:time` (the Green identity is cited mid-proof);
    "word for word" at line 904 is an omitted bridge of the kind a referee tests.
    Proofs are free of filenames and hashes.
11. **Computational and formal evidence.** Partly conforms. The five categories are
    distinguishable; the Lean scope, toolchain, axioms and the correspondence conventions are
    stated (lines 1261–1263); the formalization is mentioned once in the introduction. Violations:
    Appendix B calls all four symbolic inputs "certified" although part is a single SymPy
    execution (Major comment 4); resource requirements and expected outputs of the bundles are
    not given in the paper; the search domain and symmetry reduction of the order-26 computation
    are given, its termination criterion only implicitly.
12. **AI assistance disclosure.** Present as an unnumbered section immediately before the
    bibliography, and as an "AI assistance" section immediately before Citation in the README.
    Wording not assessed.
13. **No process details.** Violations: line 1263 "its reviewer entry point" (a listed process
    word; also `lean/README.md` line 6); line 1266, second sentence of the Acknowledgments
    ("was not among the questions posed at the outset") narrates how the work arose; the README
    Acknowledgments narrate the origin of the project at greater length; lines 36 and 565
    ("exploratory numerics", "In an exploratory search") are acceptable as stated criteria and
    outcomes.
14. **Literature, novelty, and tone.** Mostly conforms: neighbours are described at their
    strongest and the priority boundary is stated once. Not verifiable from the manuscript:
    whether each theorem-level citation was checked against its source (Major comment 8).
    Lines 42–46 describe several neighbouring results at more length than "one sentence".
15. **Terminology and notation.** Does not conform: one notation for one role fails widely
    (Minor comment 1); near-synonyms for the junctions (Minor comment 3). Title case and the
    date form conform.
16. **Figures, tables, and exact data.** Mostly conforms: each figure has a job and a
    self-contained caption. Violations: Figures 1 and 3(b) lean on colour; Figure 1 floats two
    pages past its citation; no table is used where one would serve (item 4).
17. **Sentence and paragraph discipline.** Partly conforms. No banned phrase, no chatbot
    vocabulary clusters, "Moreover" appears sparingly. Violations: paragraphs with several
    jobs (lines 21, 46, 187, 1261); sentences carrying claim, qualification and citation at once
    (lines 36, 46, 1242); a parenthesis containing an argument (line 1248); the abstract's
    final sentence.
18. **Conclusions and open problems.** Conforms in content: the conclusion restates the
    bridge and gives three concrete problems. The last pages the reader sees are the
    verification appendix and the Lean paragraph, which the guide asks to avoid as a final
    impression; ending the appendices with Appendix A or B, or moving verification before
    them, would meet it.
19. **Revision and review protocol.** Not assessable from the manuscript, apart from step 4:
    the build log shows no overfull boxes or undefined references.

## 8. Recommendation

**Moderate revision.**

The mathematics I checked is correct, including every constant the editor singled out, the
local Poincaré inequality, the Markov-limit proof and the application of Michel's theorem. The
core result is new in kind and the proof of the local equilibration and mouth-matching steps
is careful. I do not recommend major revision because no new mathematics is required. I do not
recommend minor revision because the required changes are structural: a main theorem stated
early at its true strength; the capacity limit proved once in the generality used; a single
ordered choice of constants with the missing separation condition on `δ_0`; an accurate trust
classification for the order-six computations; and a decision on how much of the order-six and
optical material belongs in this paper. With those, and the notation and process-detail
repairs of Sections 6–7, the paper would be a sound submission at the stated level, with the
scope limits (finite-dimensional distributions, stationary-type starts, one-sided spectral
bound) clearly on the page.
