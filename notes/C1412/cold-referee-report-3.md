# Cold referee report 3: conference-noise-metastability

Manuscript: "Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators"
(`papers/conference-noise-metastability`, `main.tex` + `body.tex`, rendered `main.pdf`).

Scope of this read: `main.tex`, `body.tex`, the rendered PDF text, and (by later instruction)
`papers/style-guide.md`. No notes, ledgers, verification reports, or git history were read. No web
access was used; cited statements that I could not check from memory are listed as unverified in
Section 3. A few identities were spot-checked numerically with a throwaway script (not part of the
paper's evidence); these are marked "numerically spot-checked".

Labels below are the manuscript's own (`thm:…`, `lem:…`, `eq:…`).

---

## 1. Summary and claimed contribution

The paper studies the overdamped Langevin dynamics `eq:generator` of the Kuramoto phase energy
`eq:model` whose coupling matrix is a symmetric conference matrix `C` (`C² = (n-1)I`), at small noise
`ε`, on the flat quotient torus `T^n/S^1`.

For `n = 10` (Paley(9) conference matrix) the claims are:

1. `thm:graph`: the ground-state set is a graph `M`: six binary states (vertices) joined by thirty
   open geodesic arcs with the incidence of the doubled `K_6`.
2. `thm:bridge`: along an arc, the Hessian spectrum is an explicit function of the singular values
   of a cut block of `C` (`eq:rates`), giving the transverse Gaussian weight `eq:wgeneral`, which
   at order ten is `(2π)^4 / (96√2 sin³ 2τ)` (`eq:weight`). Three transverse eigenvalues vanish
   quadratically at each vertex, so the harmonic weight is non-integrable there.
3. `lem:comparison`, `thm:mass`: at a vertex the four soft directions carry an explicit nonnegative
   quartic `Q` (`eq:quartic`) vanishing exactly on the five tangent lines. A uniform comparison
   justifies a singular Laplace expansion: `Z ~ K ε^{7/2} Σ e^{-V(s_i)}`, the Gibbs measure
   concentrates on the six vertices, and `U/ε → Gamma(7/2, 1)`.
4. `thm:cap`: a two-sided capacity asymptotic at scale `ε^5` for arbitrary "plateau sets"
   satisfying (P1)-(P2), with the arcs acting as resistors with conductance
   `g = √30 π^4 / 96` at `V = 0` (`eq:g`).
5. `thm:time`: mean hitting time from the capacitary law at scale `ε^{-3/2}` with explicit
   constant `K/(10g)`; `eq:gapupper`: a one-sided spectral bound.
6. `thm:general`: the same mass/capacity/time statements for any smooth potential on a flat
   `N`-torus whose zero set is a geodesic graph with nondegenerate quartic junctions of soft
   dimension `d > 2`.
7. `thm:poincare` (Appendix A): a local Poincaré inequality on a sheared junction cylinder with
   constant `Cδ²` uniformly for `ε ≤ c_0 δ^4`.
8. `thm:general-markov` (and its specialization `thm:markov`): on the timescale
   `ε^{-(d+2)/4}`, `L²(μ_ε)` resolvent and semigroup convergence, and finite-dimensional
   convergence of the stationary valley-index process to the chain `eq:chain`, for every fixed
   cylinder radius `δ`, with no assumption on critical points off `M`.
9. Section 9 and `thm:six-census` (Appendix B): for `n = 6` an exact census of critical points
   (Bézout count 252 = 60 boundary + 192 interior), a Morse landscape with twenty minima and
   thirty index-one saddles forming the dodecahedral graph, and an Eyring-Kramers gap
   `eq:sixgap` via Michel's theorem.

In my own words: the paper exhibits a concrete, fully explicit example of *entropic, barrierless
metastability on a connected zero-energy set*, in which the metastable states are quartic
singular points of the minimum set, proves a sharp reduction to a finite Markov chain in the
stationary `L²` sense, and abstracts the mechanism to a dimension-parametric local theorem.

---

## 2. Significance and scope; positioning against the literature

**Significance.** The order-ten example is attractive: every constant is explicit (`Q`, `K` as a
spherical integral, `g` in closed form), the mechanism (junction volume `ε^{7/2}` versus tube
volume `ε^4`, so the timescale is `ε^{-1} · ε^{-1/2}`) is transparent, and the contrast with
order six (same family, Arrhenius law) is genuinely instructive. The analytic content that I
consider new and nontrivial is (a) the uniform-in-`δ` local Poincaré inequality across the
core/horn/exterior decomposition, (b) the horn-to-tube matching (`lem:slice`, `lem:trace`) with
an error `O(δ^{d/2})` that does not vanish with `ε`, and (c) the nested-cylinder argument
(Step 6 of `thm:general-markov`) that removes it at fixed `δ`. These are clean and, as far as I
can tell, correct.

**Scope limits, which the paper states accurately.** Convergence is for the stationary process
in finite-dimensional distributions only; no path-space, holding-time, or pointwise-start
statement; the spectral statement is an upper bound only; the general theorem has exactly one
known instance (said explicitly at the start of Section 7); perturbations are at scale `εV`
only (open problem 3). I found no place where the text claims more than it proves. The sentence
after `eq:gapupper` and the paragraph after `thm:markov` are good examples of scope stated at
the right strength.

**Positioning.** The introduction cites the right neighbours: Schmidt-Luban / Schmidt for the
eigenvalue bound and Gram description of ground states; Marinari-Parisi-Ritort and
Parisi-Potters for orthogonal couplings; Villain, Henley, Moessner-Chalker for order by
disorder; Holmes-Cerfon et al. and Hsu for barrierless graph dynamics driven by volume;
Hwang for Laplace on degenerate minima; Katzenberger, Fatkullin et al., Freidlin-Wentzell for
motion along minimum sets; Bovier et al., Beltrán-Landim, Landim-Marcondes-Seo for capacities and
the resolvent route; Berglund-Gentz for non-quadratic saddles; Kuwae-Shioya and Post-Simmer
for the varying-Hilbert-space framing.

- *Generous and accurate, as far as I can judge:* the Moessner-Chalker attribution is notably
  generous. The paper says their harmonic counting "already predicts which junctions win" and
  the `d > 2` / `d = 2` dichotomy, and presents `thm:general` as replacing the singular harmonic
  weight by the quartic normal form. The Holmes-Cerfon and Hsu sentences describe those results
  at their strong form (rates as reciprocal integrals summed over parallel paths; a vertex
  Markov chain at the first critical timescale) and then state one neutral difference
  (prescribed geometry versus geometry emerging from one fixed potential). The LMS resolvent
  method is credited as the route followed.
- *Needs tightening:* Hsu's result is the closest structural predecessor of
  `thm:general-markov` (vertex chain, vertex volume dominating tubes). One sentence is devoted
  to it. Since the proof strategy here (resolvent equation, capacity recovery, local mixing in
  the wells) is the LMS scheme applied in a setting analogous to Hsu's, the paper should say in
  one or two sentences which steps are adapted and which are new (my reading: the junction
  Poincaré inequality with singular horns and the mouth matching are new; the resolvent
  skeleton is LMS). I could not check `[Thm. 1.2]` of Hsu, `[Eq. (4.3)]` of Moessner-Chalker,
  `[Eqs. (28)-(29)]` of Holmes-Cerfon et al., or `[Thm. 2.4]` of Kuwae-Shioya against the
  sources.
- *Missing neighbours worth a sentence:* (i) the literature on entropic barriers / narrow
  escape and on metastability with degenerate (non-quadratic) minima and saddles beyond
  Berglund-Gentz, e.g. Eyring-Kramers laws with degenerate wells where prefactors become
  powers of `ε`; (ii) Bakry-Émery/Lyapunov-type local Poincaré decompositions for multi-scale
  measures (the two-scale approach of Grunewald-Otto-Villani-Westdickenberg and the
  Menz-Schlichting decomposition are the natural comparison for Appendix A's
  fibre-plus-marginal argument). Neither changes the novelty picture, but a specialist will
  look for them.
- The novelty sentence "We construct an explicit solvable conference network with …" is a list
  of five items in one sentence and reads as inventory. It should be replaced by a stated
  theorem (see Major comment 1).

---

## 3. Correctness

Summary: I found **no error that invalidates a stated theorem**. The dimension-parametric
appendix (Appendix A) is written at full rigor and I verified it line by line. The body proofs
of `thm:cap`, `thm:mass`, `thm:general` and `thm:time` are correct in substance but written at
sketch level in several places; the gaps are fillable and are listed with locations.

### 3.1 Exponent bookkeeping and the order-ten specialization

All verified by hand.

| Quantity                     | General                         | `d=4, f=5, N=9` | Where used                    |
|------------------------------|---------------------------------|-----------------|-------------------------------|
| vertex mass scale            | `ε^{f/2 + d/4}`                 | `ε^{7/2}`       | `eq:Z`, `thm:general`(1)      |
| tube mass scale              | `ε^{(N-1)/2}`                   | `ε^4`           | `thm:mass`, Step 3            |
| Dirichlet/capacity scale     | `ε^{(N+1)/2}`                   | `ε^5`           | `eq:cap`, `thm:general`(2)    |
| arc/vertex mass ratio        | `ε^{(d-2)/4}`                   | `ε^{1/2}`       | remark after `thm:mass`       |
| timescale                    | `ε^{-(d+2)/4}`                  | `ε^{-3/2}`      | `eq:time`, `thm:markov`       |
| Gamma shape                  | `f/2 + d/4`                     | `7/2`           | `thm:mass`, `thm:general`(1)  |
| `1/w_e(s)` near a vertex     | `O(s^{d-1})`                    | `∝ sin³(2τ)`    | `eq:weight`, Step 4           |
| mouth resistance             | `≍ δ^d`                         | `δ^4`           | `lem:general-cyl`(iv)         |
| mouth error                  | `O(δ^{d/2})`                    | `δ^2`           | `eq:general-mouth`            |
| cylinder variance            | `δ² ε^{(d-2)/4}`                | `δ² ε^{1/2}`    | `eq:general-val-var`          |
| core radius                  | `R_0 ε^{1/4}`                   | same            | `lem:core`                    |
| `m_i`                        | `(2π)^{f/2} det H_f^{-1/2} ∫e^{-q}` | `(π/3)^{5/2} ∫e^{-q} = K` | `eq:K`, proof of `thm:markov` |

The three relations `eq:general-exponents` are correct. The identification `m_i = K` in the
proof of `thm:markov` is correct (`H_f = 6 I_5`).

### 3.2 Order-ten algebra and geometry (Sections 2-4)

- **Section 2 preliminaries.** Verified: spectrum of the cell matrix `2A_rook - J + I` (`0, 3^4,
  (-3)^4`), the apex extension, `eq:additive`, `eq:simplex` (overlap counts `r_i·r_j = -2`,
  `r_i·(-c_j) = -2`), `P_+ = BB^T/12`, and the 3+3 partition description of the rows of `B`.
  `C² = 9I` numerically spot-checked.
- **`thm:graph`.** Verified. The one-direction case (the identity
  `(u+v+w)(1/u+1/v+1/w) - 1 = (u+v)(v+w)(w+u)/(uvw)`), the two-direction case (perpendicular
  difference lines, inscribed rectangle centred at the origin, apex constraint automatically
  satisfied), and the intersection statement (any five columns of `B` independent) are all
  sound. Minor: the degenerate constant array is not mentioned (it is excluded by the same
  identity, since `u=v=w` forces `|u| = 1/3`).
- **`thm:bridge`.** Verified in full: the switched Hessian is `ℓI - W`; the block relations
  `A² + RR^T = ℓ²I`, `AR = -RB`; the `2×2` blocks with eigenvalues `±ℓ√(1 - h_j sin² 2τ)`; the
  trace argument for equal multiplicity `n/2 - k` of `±ℓ` on `ker R^T ⊕ ker R`; and
  `eq:wgeneral` (determinant `(2ℓ)^2 ∏ ℓ² h_j sin² 2τ`). At order ten: `h = 8/9` threefold,
  `√det H_⊥ = 96√2 sin³ 2τ`, speed `v = √(48/5)`, length `L = 2√15 π/5`. All correct.
- **`eq:quartic`.** Verified: the degree-four term `¾‖P_- x^{∘2}‖²` (from `U = 3‖P_- z‖²` with
  the fast variable eliminated at `y ≈ P_- x^{∘3}/6`), the identities `x^{∘2} = M(u^{∘2}) + 2b`,
  `M^T b = -u^{∘2}`, `(3I+J)^{-1} = (I - J/8)/3`, and the resulting
  `Q = (13 p_2² - 20 p_4)/8`. Zero set: the mixed-difference argument is correct. Transverse
  Hessian `100 I` at `(4,-1,-1,-1,-1)`: verified. The consistency check
  `(100/3)(s²/60) = 5s²/9 = λ^-(τ)` to leading order: verified. This cross-check between the
  junction quartic and the arc spectrum is a strong passage.
- **`lem:comparison`.** Verified. `y(x) = O(|x|³)` uses oddness of `y` (from evenness of `U`)
  plus `Dy(0) = 0`; the text gives only the first half of this reason (see Minor 6). The Taylor
  step from the nearest point of `𝓛` is correct.
- **`eq:K`, `eq:Kpolar`.** Verified (Jacobian `9`, Gaussian factor `(π/3)^{5/2}`, radial
  integral `1/(4Q)`), and finiteness. `K ≈ 122.9` numerically spot-checked by crude Monte Carlo
  (`≈ 122.7`, heavy-tailed estimator); consistent.
- **`thm:mass`.** Verified. The Laplace-transform identity
  `E[e^{-tU/ε}] = Z_{ε/(1+t),V}/Z_{ε,V}` for the Gamma law is neat and correct.

### 3.3 `thm:cap` and the plateau-set formulation (P1)-(P2)

What I verified:

- The scaling `ε · ε^4` of the Dirichlet form on a tube, the one-dimensional reduction, the
  Cauchy-Schwarz minimization, and `eq:g` (`g^{-1} = 16√30/(5π^4)`, `∫_0^{π/2} sin³ 2τ dτ = 2/3`).
- That (P1)-(P2) are exactly what the proof uses about the sets: (P1) with compactness gives the
  neighbourhood `N_i` in the upper bound; (P2) gives both the collars inside `P_i^δ` for the
  trace in the lower bound and the exclusion of the profile tube from every `P_j^δ`.
- That the limit is independent of the plateau family: correct, and a useful formulation,
  because it is what allows the capacity for balls (`thm:time`) and for sheared cylinders
  (`lem:general-cyl`(iii)) to come from one statement.
- The sheared cylinders satisfy (P1)-(P2): verified in `lem:general-cyl`(i), including
  `(δ-η)² + η² ≤ δ²` and `|Y| ≤ |y| + |ξ| ≤ 2ρ`.

Gaps (all fillable; none changes the statement):

1. **Balls as plateau sets are asserted, not proved** (sentence after (P2)). (P1) for
   `A_i^δ` needs `M ∩ B(s_i, δ)` to be exactly the star, i.e. that no other part of `M` enters
   the ball and that ambient distance equals arc length on the incident segments. The
   definition of `δ_1` ("the arcs incident to each binary vertex are straight segments within
   distance `2δ_1`") does not say this, nor that the six balls are disjoint. It should read: the
   balls `B(s_i, 2δ_1)` are pairwise disjoint, lie in the vertex charts, and meet `M` only in the
   incident straight segments.
2. **Upper bound, general plateau sets.** The construction needs `N_i` to be disjoint from the
   tube region `{δ+η ≤ s ≤ L-δ-η, |y| ≤ ρ}` on which the profile varies. This follows from
   (P2) plus closedness (positive distance between disjoint compact sets), but is not said. The
   appendix version (`lem:profile`, "Construction of `φ̃_η`") does this carefully for cylinders;
   the body proof should either cite that construction or say the same.
3. **"Tubular Gaussian integration shows …"** in both bounds stands for a uniform Laplace
   estimate with a dominating Gaussian. The rigorous version is in `lem:tube-limit` (weight
   convergence `eq:s8-weight`) and `lem:profile`(ii) (dominated convergence with
   `U ≥ c_T |y_⊥|²`). The body proof predates these and duplicates them at lower rigor.
4. **Logical order.** `lem:general-cyl`(iii) invokes the proof of `thm:cap` "word for word" in
   dimension `N`; `lem:profile`(ii) then uses `lem:general-cyl`(iii). There is no circularity,
   but the general-dimension capacity theorem, which `thm:general-markov` depends on, is never
   written out: its proof is a reference to an order-ten proof that is itself a sketch. See
   Major comment 2.

### 3.4 `thm:time` and `eq:gapupper`

Verified: the Green identity `∫ u de_{A,B} = ∫ h e^{-U/ε - V}`, total mass of `e_{A,B}` equal to
the capacity, the sandwich `mass(A) ≤ ∫h ≤ mass(A) + O(ε^4)`, and the constant `K/(10g)`. The
min-max argument for `eq:gapupper` is correct (the Rayleigh quotient on the six-dimensional
space tends to `g_δ a^T 𝓛 a / (K|a|²)`, and the doubled `K_6` Laplacian has nonzero eigenvalue
`12`). The numerical values `g ≈ 5.55762`, `K/(10g) ≈ 2.21`, `12g/K ≈ 0.543` are consistent.

The definition of `e_{A,B}` by duality and "by the maximum principle `e_{A,B} ≥ 0`" is standard;
it relies on boundary regularity of `∂A` (fine for balls). Imported: the Bovier et al. identity.

### 3.5 `thm:general`

Hypotheses versus use, step by step:

- Step 1 uses (a), (b) and smoothness exactly as stated. The implication "`U_eff = q + O(|x|^5)`
  implies `D²(U_eff - q) = O(|x|³)`" is correct for smooth `U_eff`. The conclusion
  `|U_eff - q| ≤ C'|x| q` is correct.
- Step 2: finiteness criterion `∫_0 θ^{-d/2} θ^{d-2} dθ < ∞ ⟺ d > 2` is correct; the
  Gamma(`d/4`) law of `q(X)` under `e^{-q}` follows from homogeneity *and* finiteness of
  `vol{q ≤ 1}`, which again needs `d > 2` (not said, but true).
  - Gap: "The shell `δ/2 ≤ |x| ≤ δ` … carries mass `O(ε^{(N-1)/2})` by the tube estimate of
    Step 3". Step 3 is stated for `s ∈ [δ, L-δ]`; the shell is at `s ∈ [δ/2, δ]`. Trivial to
    repair (apply the tube estimate from `δ/2`), but as written Step 2 cites a later step for a
    region that step does not cover.
  - Gap: the dominated-convergence step needs a dominating function in the fast variable too;
    only the slow bound `U_eff/ε ≥ q(X)/2` is written. `lem:general-cyl`(ii) does this
    properly (integrand `≤ e^{sup|V|} e^{-q(X)/2 - c_1|Ẑ|²/2}`) for cylinders. `thm:general`(1)
    would be cleaner if it cited that computation and added only the ball-versus-cylinder
    comparison.
- Step 4: Schur-complement argument for `1/w_e(s) = O(s^{d-1})` and `g_{e,δ,V} - g_{e,V} =
  O(δ^d)`: verified.
- Step 5: exponent verified.
- Closing paragraph: "the requirement that edges join distinct vertices [is used] in Step 5,
  so that every arc connects two plateaus". I do not see it used in Step 5. It is used
  (i) in (P2), which presupposes the two ends of an arc belong to different plateau sets, and
  (ii) in the appendix sentence "every null direction of `q_i` is the initial direction of
  exactly one arc". A loop would only add a zero term to the capacity, so the hypothesis is a
  convenience; the paragraph should say where it actually enters.
- The statement of `thm:general` asks for "disjoint small ambient vertex balls … below the
  scale at which the arcs through each vertex are straight segments"; on a flat torus geodesic
  arcs are straight at every scale in a chart, so the operative condition is the one in gap 1
  of Section 3.3.
- Unstated but used: the arcs are pairwise disjoint away from vertices and each closed arc is
  embedded ("finite graph of embedded geodesic arcs" covers it); `U > 0` off `M` (definition of
  `M`); common `d` at all vertices (stated).

I regard `thm:general` as correct. Its proof is the least polished in the paper relative to
the weight it carries.

### 3.6 `thm:poincare` and Appendix A up to `eq:s8-Z`

Verified line by line:

- `lem:neumann`: the Reilly-type boundary computation
  `½ ∂_ν|∇φ|² = -II(∇φ,∇φ) ≤ 0`, the integration by parts with no boundary term, and
  `λ_1 ≥ ϱ`. The sign convention for `II` is consistent with the two applications (Euclidean
  ball, spherical cap of radius `α < π/2`).
- `eq:s8-hs` (two-line Holley-Stroock) and `eq:s8-hardy` (Muckenhoupt with constant `4B_H`):
  correct as stated.
- `lem:cap-geometry`: `eq:s8-sphess`; the `κ r^5` bound on the spherical Hessian of `Ξ(r·)`;
  (ii) by double integration along the minimizing geodesic in a convex cap; (iii) via the Euler
  derivative `e(x) = x·∇Ξ` (a nice device: `e` and `∇e` vanish on `𝓛` and
  `|D²e| ≤ κ|x|³`); (iv), (v). All correct.
- `lem:cap-measure`: (i)-(iv) correct, including the lower bound using `β ≥ 1` and the
  cancellation `r^6 ε^{-2} β^{-2} = r^{-2}`.
- `lem:fibre`: (i)-(iv) and `eq:s8-reduction` correct. `eq:s8-shear` checked
  (`|∇_x ψ̃|² + |∇_Y ψ̃|² ≤ 2|∇_x ψ|² + 3|∇_y ψ|²`). The covariance formula for `∇ψ̄` relies on
  the fibre ball being independent of `x`, which is exactly why the cylinder is sheared; the
  text says so. The lower bound in (ii) needs `ε ≤ δ_f²`, which should be listed as part of the
  definition of `ε_1`.
- `lem:core`: correct.
- `lem:horn`: `eq:s8-rho`, `eq:s8-horn-deriv`, and the Hardy constant
  `B_H ≤ κ δ²/(d(d-2))` are correct; `d > 2` enters exactly here.
- `lem:exterior`: the two differential inequalities, `eq:s8-tails`, the product bound
  `4 ε^{1/2} c_3^{-2} R_0^{-6}`, and the anchor-averaging constant `2^{d-2}/(c_3 R_0^4)` are
  correct.
- Proof of `thm:poincare`: Step 1 (`ε^{(d-1)/2} r_0^{2-d} = R_0^{2-d} ε^{d/4}`), the gluing in
  Step 2, and Step 3 are correct. The three uses of `ε ≤ c_0 δ^4` are accurately listed after
  the proof. The claimed uniformity of `κ` in `δ` holds.
- `eq:s8-Z`: correct.

This appendix is the strongest part of the manuscript: every constant is tracked, each use of
`d > 2` is flagged, and the proof is modular.

### 3.7 `lem:general-cyl`, `lem:slice`, `lem:tube-limit`, `lem:trace`, `lem:profile`

- **`lem:general-cyl`.** (i) verified (see 3.3). (ii) verified, with the correct dominating
  function. (iii) is a citation of the proof of `thm:cap`; see Major comment 2. (iv) verified.
  The preceding assertion "every null direction of `q_i` is the initial direction of exactly
  one arc" is correct but its justification ("By Step 1 of the proof of `thm:general`") is
  incomplete: Step 1 gives that each half-line is in `M`; "exactly one" needs that distinct
  arcs meet only at endpoints and that no arc passes through a vertex in its interior (which
  follows from positivity of `H_⊥` on open arcs and `d > 1`).
- **`eq:s8-charts`.** Verified, including `|y(sω_e + ξ)| ≤ |ξ|`.
- **`lem:slice`.** (i) verified. (ii) verified: the derivative formula with
  `S_r = ∂_r U_eff/ε - ∂_r log ζ_ε`, `Var_{λ_r}(S_r) ≤ κ r^{-2}`, and the chain through
  `eq:s8-fibre-grad` and `eq:s8-shear`. (iii) verified, including both special cases. (iv)
  verified: `∫_{r_0}^{2r_0} ρ_e ≥ κ^{-1} ε^{f/2+d/4}`. The closing remark that `d > 2` enters
  through `eq:s8-Z` is accurate.
- **`lem:tube-limit`.** Verified; standard dimension-reduction compactness, with
  `eq:s8-weight` uniform on bounded cylinders.
- **`lem:trace`.** Verified in full. Step 1: the symmetric difference of `H_J ∩ T_R^ε` and the
  straight piece `G_J` is contained in two slabs of thickness `εR²/δ`. Step 2: the bound
  `U ≥ c_δ(θ_e² + |Y|²)`, the distance estimate `≤ 3(θ_e² + |Y|²)`, and the `ε`-independent
  tail `τ_δ(R)`. Step 3: order of limits (`n → ∞`, then `R → ∞`) is correct. Step 4:
  equicontinuity from `eq:s8-holder`. Avoiding a trace on the curved sphere by comparing
  volume averages over a short radial interval is a good design choice and is explained in the
  first two sentences of the proof.
- **`lem:profile`.** Verified: construction of `φ̃_η` (the Lipschitz argument across pieces is
  correct; every point of `M` is interior to `𝖲`, including the mouth points `s = δ`, which are
  interior to the tube), (i) Euler-Lagrange, (ii), (iii) with the constant-flux identity, (iv).
  Existence of the minimizer `φ_ε` is used without comment (direct method; fine).

### 3.8 `thm:general-markov`, including the fixed-`δ` argument

Verified step by step.

- Step 1: `‖f‖_∞ ≤ ‖v‖_∞/λ`; the energy identity; `eq:general-energy` with a constant
  independent of `δ`; `eq:general-val-var`.
- Step 3: the tested resolvent equation and the three limits.
- Step 4: the four-term decomposition; each term is controlled by the lemma cited.
- Step 5: the limit equation, `|ϱ_δ(b)| ≤ 4 n_M ḡ (κ Λ_D)^{1/2} δ^{d/2} |b|`, coercivity
  `λ D_m̃ + 𝒢_δ ≥ λ m̲ I`, and `eq:general-theta`.
- **Step 6 (fixed `δ`).** Correct. `f_{ε,δ} - f_{ε,δ'} = (λ - L_ε)^{-1}(v_{ι_δ} - v_{ι_δ'})` has
  `L²(μ_ε)` norm at most `λ^{-1}‖v‖_∞ μ_ε(𝓔_δ \ 𝓔_δ')^{1/2} → 0`, and likewise
  `‖a_{ι_δ} - a_{ι_δ'}‖ → 0`, so `Θ(δ) = Θ(δ')`; since `Θ(δ') → 0` as `δ' ↓ 0` by
  `eq:general-theta`, `Θ(δ) = 0`. The argument needs: nestedness of the cylinders (same
  `δ_f`), `μ_ε(Ã_i^δ) → π_i` for every `δ` (`lem:general-cyl`(ii)), and that `a` does not
  depend on `δ`. All hold. This is an economical way to avoid a coupled limit
  `δ = δ_ε ↓ 0`, and it is the passage I would single out as the best idea in the proof.
- Step 7: polynomial approximation of `σ ↦ e^{-t(1/σ - 1)}` on `[0,1]` and the spectral theorem;
  correct.
- Step 8: induction with `u_{ι_δ} u'_{ι_δ} = (u·u')_{ι_δ}`; correct.

Observations (not errors):

1. The remark after the proof ("the cylinder means of the resolvent are within `O(δ^{d/2})` of
   the solution of the network problem with the truncated conductances") is true but weaker
   than what (i) already gives. From (i) and `μ_ε(Ã_i^δ) → π_i > 0`, the cylinder means
   converge to `a` itself for every fixed `δ`, and `|a - a^δ| = O(δ^d)` by
   `lem:general-cyl`(iv). What Step 4 genuinely adds is information on the tube limits:
   `|F_e(δ) - a_i| = O(δ^{d/2})`. In fact, with `a^{(δ)} = a`, the limit equation forces
   `Σ_e g_{e,δ,V}(b_j - b_i)(F_e(L_e - δ) - F_e(δ)) = Σ_e g_{e,V}(b_j - b_i)(a_j - a_i)` for
   all `b`, which is what one expects if `F_e` is the harmonic interpolation of `a_i, a_j`
   along the full arc. The remark should be restated accordingly.
2. `thm:markov` takes "`δ_0` as in `thm:poincare`", whereas `thm:general-markov` takes `δ_0`
   "after the reduction made before `lem:general-cyl`" (halved, and `≤ min_e L_e/4`, with
   `δ_f` small enough for disjoint cylinders). The specialization should use the same
   constant.
3. `f_{ε,δ} ∈ H^1` and the weak form tested against `φ_ε ∈ H^1` are used implicitly; one clause
   would suffice.
4. The theorem is stated for the unnormalized `Q`-chain even when the graph is disconnected;
   this is fine (π is invariant though not unique), and the sentence "The graph need not be
   connected" is accurate.

### 3.9 Order six (Section 9, Appendix B)

- Verified by hand: the boundary analysis (supports `S, T` disjoint; no singleton; row
  orthogonality excludes `(2,3)`, `(2,4)`; `(3,3)` excluded by `RR^T = 5I - A²` with spectrum
  `{1,4,4}`; exactly two `T` per pair `S`, hence 30 boundary points); the Bézout number
  `C(10,5) = 252`; the ampleness argument excluding positive-dimensional components; the
  count `60 + 192 = 252` forcing lengths; the Euler-characteristic check; the Witten-Laplacian
  conjugation (`φ = E/2`, `h = ε`); the dodecahedral Laplacian spectrum and `3 - √5`.
- Numerically spot-checked: `C_6² = 5I`; the restricted-energy identity and invariance of the
  2-torus; the saddle at `(0, -α)` with energy `-√(13+16√2)`, negative eigenvalue `2a - 2`,
  and the factorization of `|det H_s|`; `det H_m = 9`; `κ ≈ 0.0308782`; `min_φ E(0,φ) = E_s`.
- Not verified (computational, trusted to the cited bundles): `|G| = |H| = 60`; the rank-9
  Jacobians and quadratic obstruction at the 30 boundary points; the orbit sizes and
  distinctness of the 192 interior points; Morse indices of the binary points; the `G(10,2)`
  isomorphism.
- Not verified against the source: the hypotheses and conclusion of Michel's Theorem 7.1
  (labelling `p(α) = 1`, type-II minima). The reduction as described is plausible, and the
  resulting formula is the standard Eyring-Kramers rate for `dX = -∇E dt + √(2ε) dW`.
- One gap in the saddle-connection argument: "the descending branch … remains trapped in the
  open strip" needs `E(0,φ) ≥ E_s` with equality only at the saddle (true numerically; the text
  asserts the inequality without proof) and the statement that the unstable manifold lies in
  the invariant 2-torus because the unstable direction is tangent to it (said only implicitly).

### 3.10 Other statements

- `eq:opticalresistance`: verified from `eq:wgeneral`.
- Remark on `d = 2` after `thm:general`: exponents verified.
- Order-26 remark: computational claim, not verified.
- Abstract: every sentence is backed by a statement in the body; "exact conductance
  `√30 π^4/96`" matches `eq:g`; "three transverse restoring forces vanish" matches Section 3.

---

## 4. Exposition and organization

**Strong passages.**

- The heuristic for `3/2` after `thm:time` (diffusion time `ε^{-1}` times volume ratio
  `ε^{-1/2}`).
- The paragraph before the proof of `thm:general-markov` ("The proof has two inputs of
  different kinds …"): it names the real difficulty (mouth value versus cylinder mean), gives
  the resistance heuristic for `δ^{d/2}`, and says how the error is removed.
- The "Strategy of proof" of `thm:poincare` and the paragraph after its proof listing the three
  uses of `ε ≤ c_0 δ^4`.
- The opening two sentences of the proof of `lem:trace`.
- The consistency check between the junction quartic and the arc eigenvalue in Section 4.
- The statement of limits: after `eq:gapupper`, after `thm:markov`, and in Section 10.

**Friction.**

- The introduction is one paragraph of roughly five thousand characters that runs model,
  social balance, spin ground states, orthogonal couplings, order by disorder, sticky spheres,
  narrow tubes, Laplace's method, averaging, capacities, contribution list, arithmetic
  dichotomy and roadmap, with no theorem stated. A reader cannot find the main result before
  Section 4.
- The headline result is `thm:general-markov`/`thm:markov`, in Section 8. Sections 3-7 are
  needed for it, but the reader is not told so until then.
- The general theory is split across Section 7 (`thm:general`), Section 8
  (`thm:general-markov`), and Appendix A, while the order-ten proofs of `thm:mass` and
  `thm:cap` in Sections 4-5 are earlier, less rigorous versions of the same arguments. The
  result is two proofs of the mass law and one-and-a-half proofs of the capacity law.
- Section 4's long paragraph after `eq:quartic` mixes the derivation, the zero-set
  classification, a uniqueness-by-symmetry aside (a nested parenthesis of some sixty words),
  and the arc-matching check.
- Section 9 compresses the Michel hypothesis check into one dense paragraph.
- The "Computational verification" section, acknowledgments and disclosure come after the
  appendices, so the paper ends on file names.

**Notation consistency.** The paper overloads many letters. None causes a mathematical error,
but several collide within a page:

- `δ_0`: the junction radius constant, and the Dirac mass at `0` in "`⅙ δ_0 + ⅚ δ_{12g/K}`"
  (paragraph after `thm:markov`), in a sentence that also quantifies over `δ ∈ (0, δ_0]`.
- `κ`: generic junction constant (Appendix A, proof of `thm:general-markov`) and the
  Eyring-Kramers prefactor (Section 9).
- `N`: torus dimension and the manifold `(N^m, 𝗀)` in `lem:neumann`.
- `τ`: arc parameter, hitting time `τ_B`, time increment in Step 8, and tail `τ_δ(R)` in
  `lem:trace`.
- `a`: prescribed boundary values (`eq:variational`), resolvent solution, eigenvalue of `A`
  (`thm:bridge`), saddle coordinate (Section 9), lower endpoint (`eq:s8-hardy`), and
  Holley-Stroock constant (`eq:s8-hs`); `a_i` is also a row parameter in `eq:additive`.
- `A`, `B`: blocks of `Ĉ`, sets in `thm:time`, the matrix `B` of binary states, amplitudes in
  the proof of `thm:graph`.
- `g`: conductance and round metric `g_{S^{d-1}}`. `h`: cut eigenvalues `h_j`, equilibrium
  potential, semiclassical parameter. `f`: fast dimension, test function, array `f_{ij}`,
  quartic `f(x)`, resolvent `f_{ε,δ}`. `d`: soft dimension and `d = dist(x, 𝓛)` in the proof
  of `lem:comparison`. `L`: arc length and generator. `R`: cut block, remainder
  (`lem:comparison`), tube radius, resistance `R_e`. `Q`/`𝒬`: chain generator and quartic.
  `Z`: partition function and rescaled fast variable. `λ`: resolvent parameter, Hessian
  eigenvalues, spectrum of `-L`, slice marginal `λ_r`. `ℓ`: `√(n-1)` and a left null vector
  in Appendix B. `M`: incidence matrix, `𝓜`, `M_ε`, and Moessner-Chalker's `M`. `s`: arclength
  and binary vectors `s_i`. `w`: arc weight `w_e`, ray weight `w_ω`, `w_j = 1/z_j`, vectors
  `w_r`. `μ`: Gibbs measure and array mean in `eq:additive`. `m`: mass constants `m_i`, means
  `m_0, m_k`, manifold dimension.
- Vertices are written `s_i` at order ten and `i` in the general theory, so `V(s_i)` and
  `V(i)` both occur.
- Near-synonyms for one object: "binary state", "binary vertex", "binary eigenstate",
  "junction", "vertex", "valley" (and "valley index" `ι_δ`), "plateau". "Horn", "core",
  "collar", "mouth" are used before being defined (Section 8 opening; they are defined only in
  the proof of `thm:poincare`).
- "Optical" terminology (title of Section 3, `thm:bridge`, `eq:opticalresistance`) is glossed
  at the start of Section 3, which is good, but the gloss depends on the companion paper.

---

## 5. Comments

### Major

1. **State the main theorem in the introduction and restructure the opening.** Put the model,
   then a precise statement of `thm:markov` (with `Q`, `K`, `g`, the timescale, and the sense of
   convergence) and one sentence on `thm:general-markov`, on the first two pages; follow with a
   short paragraph on the mechanism and a short strategy paragraph (mass law, capacity law,
   local Poincaré, mouth matching, fixed-`δ` step); then the literature, split into two or
   three paragraphs by theme. The present single paragraph hides a good result.

2. **Give the general-dimension capacity theorem a complete proof, once.**
   `thm:general-markov` depends on `lem:general-cyl`(iii), which is "the proof of `thm:cap` …
   word for word", and that proof is a sketch (Section 3.3, gaps 1-3). The appendix already
   contains the rigorous ingredients: `lem:tube-limit` for the lower bound and the construction
   in `lem:profile`(ii) for the upper bound. I recommend stating the capacity asymptotic for
   plateau sets in dimension `N` as an appendix proposition proved from those two lemmas (the
   lower bound needs only the collar trace identification, which is immediate since `ψ_n = a_i`
   on collars), then deriving `thm:cap`, `thm:general`(2) and `lem:general-cyl`(iii) from it.
   This removes the duplication and the only place where the main theorem rests on a sketch.

3. **Tighten `thm:general` and its proof.** (a) Replace the ball condition by the precise
   one (disjoint balls in vertex charts meeting `M` only in the incident straight segments),
   in both Section 5 and the statement of `thm:general`. (b) Step 2: cite `lem:general-cyl`(ii)
   for the cylinder mass with its dominating function, and state the ball/cylinder comparison;
   fix the forward reference to Step 3 for the shell. (c) Correct the closing paragraph on
   where "edges join distinct vertices" is used (Section 3.5). (d) Say explicitly that
   `vol{q ≤ 1} < ∞` for the Gamma(`d/4`) claim.

4. **Position the Markov-limit proof against LMS and Hsu explicitly.** One or two sentences
   in the introduction or before `thm:general-markov`: which parts follow the resolvent scheme
   of Landim-Marcondes-Seo, how the setting relates to Hsu's tube model, and which estimates are
   new here. Add the two neighbouring strands noted in Section 2 (degenerate-well
   Eyring-Kramers / entropic barriers; two-scale Poincaré decompositions). Also confirm the
   four pinpoint citations I could not check (Hsu Thm. 1.2; Moessner-Chalker Eq. (4.3);
   Holmes-Cerfon et al. Eqs. (28)-(29); Kuwae-Shioya Thm. 2.4), since two of them carry
   priority statements.

5. **Section 9 / Appendix B: separate what is proved in text from what is computed.** The
   census proof interleaves hand arguments (boundary supports, Bézout, ampleness) with exact
   computations (rank-9 Jacobians, orbit enumeration, Hessian characteristic polynomials)
   without marking which is which. Mark each computational step as such at the point of use
   and give the completeness argument in one place: the count closes because
   `60 + 192 = 252`, so only *existence and distinctness* of the exhibited points and the
   *lower* bound on boundary lengths are needed from computation. Also prove or cite
   `E(0,φ) ≥ E_s` with equality only at the saddle, and state the hypotheses of Michel's
   theorem in a form a reader can match against the source.

### Minor (with locations)

1. Section 1, first paragraph: "`E_{min} = -15`; set `U = E + 15`" appears before the reader
   knows why `-nℓ/2` is attained; add "by `eq:defect` and `thm:graph`".
2. Section 2, after `eq:simplex`: the Petersen/two-graph sentence is an aside that is not used
   later except for the `K(5,2)` labelling in Section 4; shorten or move it there.
3. `thm:graph`, proof: mention that the constant array is excluded; say "closed arcs" in
   "each circle contributes two arcs" to match the Betti-number sentence.
4. `thm:bridge`, statement: "Remove one zero for common rotation" is an instruction, not a
   statement; write "On the quotient the multiplicity of `0` is `n/2 - k - 1`."
5. `thm:bridge`: `h_j ∈ (0,1]` uses `RR^T ≤ ℓ² I`; one clause.
6. Section 4, second paragraph: "Because `U` is even … and `x` lies in `ker D²U(s_i)`, we have
   `y(x) = O(|x|³)`": add that evenness makes `y` odd and the kernel/fast orthogonality gives
   `Dy(0) = 0`.
7. Section 4, paragraph after `eq:quartic`: split; move the `S_5`-uniqueness aside to a remark
   or delete it (it is not used). "Thus the horn's Gaussian volume matches … and the quartic
   core carries zero resistance at leading order" uses "horn" and "core" before definition.
8. `lem:comparison`, proof: the letter `d` for `dist(x, 𝓛)` collides with the soft dimension;
   `R` collides with the cut block.
9. `eq:K`: the symbol `K` is introduced as "the finite vertex-mass constant" before finiteness
   is shown two sentences later; reorder.
10. `thm:mass`: "any fixed sufficiently small neighborhood" - say of which form (the sheared
    neighbourhood in `(x, Y)`), since the scaled law is stated in those coordinates.
11. Section 5, (P2): the "tubular chart `(s,y)` of each arc incident to `s_i`" is not injective
    near `s = 0`; say that (P2) is a statement about image points. Also `y` here is the
    eight-dimensional transverse coordinate, elsewhere the fast variable (the appendix uses
    `y_⊥`); use `y_⊥` throughout.
12. Section 5: "Unless stated otherwise, `P_i^δ = A_i^δ`" then Section 8 uses cylinders
    throughout; say so at the start of Section 8.
13. `eq:conductances`: `e(s)` for the point of the arc at arclength `s` is not introduced.
14. `thm:cap`, proof, lower bound: "by the upper bound their scaled energies are uniformly
    bounded" - only along the chosen subsequence and after fixing the near-minimizer tolerance;
    harmless but say "we may assume".
15. After `thm:cap`: "lies in a graph satisfying the local hypotheses above" - "above" refers to
    hypotheses stated only later in `thm:general`.
16. `thm:time`: the hitting time `τ_B` and the arc parameter `τ` meet in one section.
17. After `eq:gapupper`: the parenthesis "(whereas local mixing … see also Section 10)" carries
    a second argument; make it a sentence.
18. Numerical paragraph before Section 7: give `K` to the digits actually stable, or as an
    interval, and say in the same sentence that `g` is exact.
19. Section 7, first paragraph: "is at present the only known instance" - good; consider adding
    whether small perturbations of the order-ten potential preserving (a)-(b) exist, or say
    that the hypotheses are not open conditions.
20. `thm:general`, hypothesis (b): "spherical Hessian" should be defined (Hessian of
    `q|_{S^{d-1}}`), as `lem:cap-geometry` later does.
21. `thm:general`(1): "The mass of each vertex neighborhood" - specify `A_i^δ`.
22. Remark after `thm:general` on order 26: "by an exhaustive certified computation admits 130
    binary `+5` eigenstates whose ground-state locus contains higher-dimensional strata" - the
    relative clause attaches the locus to the eigenstates; rephrase, and point to the
    verification section.
23. Section 8, first paragraph: "strictly faster than the inter-junction transition rate
    `ε^{(d+2)/4}`" - "faster by a factor `ε^{-(d-2)/4}`" is more informative.
24. Section 8: `δ_f` is "fixed small enough that `D²_{yy}U ≥ c_1 I_f`", later also "small enough
    that the six cylinders are pairwise disjoint", later again in `lem:general-cyl`. Collect
    the requirements on `δ_f` and `δ_0` in one place.
25. `thm:poincare`: constants `c` and `C` both appear; `c = 1/C`. The statement says
    "independent of `ε` and `δ`" - add "and of `i`" or say they depend on the junction data.
26. `thm:general-markov`: the hypotheses of `thm:general` are restated in full inside the
    theorem; a reference suffices, or else drop "Assume the hypotheses of `thm:general`:".
27. Proof of `thm:general-markov`, Step 1: cites `eq:s8-Z` (appendix) for the lower bound on
    `Z_i^{ε,δ}`; fine, but `ε_2` should then be `≤ c_0 δ^4`-compatible - it is, via the stated
    `min`.
28. Proof of `thm:general-markov`, Step 5: `|b|` is the Euclidean norm, `‖·‖_∞` is used
    elsewhere and `|a^δ - a|_∞` appears in `eq:general-theta`; fix one notation.
29. Proof of `thm:general-markov`, Step 8: `τ = t_{r+1} - t_r` reuses `τ`.
30. Remark after `thm:general-markov`: restate as in Section 3.8, observation 1.
31. `thm:markov`: align `δ_0` with `thm:general-markov` (Section 3.8, observation 2).
32. Paragraph after `thm:markov`: rename the Dirac masses (`δ_0` clash); "valley-indicator
    spectral measures" is undefined.
33. Section 9: `κ` for the Eyring-Kramers prefactor clashes with the appendix constant; "a,
    b" for saddle coordinates clash with many other uses.
34. Section 9: "(about `0.5%` of `|E_min| = 6`, so the Arrhenius regime sets in only for
    `ε ≪ 0.03`)" is a parenthesis carrying a claim; make it a sentence.
35. Section 10, item 1: "e.g. `δ_ε = ε^{1/8}`" - say why this scale (it is compatible with
    `ε ≤ c_0 δ^4`).
36. Appendix A, standing conventions: `κ` "depends only on the junction data and on the
    constants `δ_0, α, c_2, c_3, R_0` fixed in `lem:cap-geometry` and `lem:exterior`", but `κ`
    is used in (J1)-(J3) before those lemmas; note that the earlier uses do not depend on those
    constants.
37. `lem:neumann`: rename the manifold (clash with `N`).
38. `lem:fibre`: include `ε_1 ≤ δ_f²` explicitly.
39. `lem:exterior`: the statement requires `u ∈ H^1(B^d_δ(0))` but only uses `u` on
    `Ω_ext`; harmless.
40. Paragraph before `lem:general-cyl`: "We halve `δ_0`" changes a constant after
    `thm:poincare` has been stated with it; define the final `δ_0` once.
41. `lem:general-cyl`: complete the "exactly one arc" justification (Section 3.7).
42. `lem:tube-limit`: `F_n(s, Ŷ) = ψ_n(s, √ε_n Ŷ)` uses `Ŷ` for the full `(N-1)`-dimensional
    transverse variable, while `Ẑ` and `Y` denote fast variables elsewhere.
43. `lem:profile`: say that `φ_ε` exists and is unique.
44. Appendix B, proof: "Under the signed automorphism group `G` modulo `{±I_6}` (`|G| = 60`)
    and the coset `H` … (`|H| = 60`) preserving `±C_6`, we exhibit …" is hard to parse; define
    `G` and `H` in a sentence each before use.
45. Appendix B: `ℓ^T F(p + tv) = ct²` reuses `ℓ`.
46. Bibliography: the Abdalla et al. entry lacks volume/article number; the
    Landim-Marcondes-Seo entry has year and volume in a nonstandard order; Halmos lacks a DOI
    while most entries have one; Schmidt (2017) is cited as a preprint.
47. Source hygiene (not visible in the PDF): display labels `eq:s8-…` encode a section
    number (Section 8) although the displays live in Appendix A.

---

## 6. Recommendation

**Minor revision** (at the upper end of minor: one of the requested changes is structural).

Justification. The mathematics is correct as far as I could check, and I checked the central
chain in detail: the order-ten algebra, the quartic normal form, the mass law, the Poincaré
appendix in full, the five matching lemmas, and all eight steps of `thm:general-markov`
including the fixed-`δ` argument. Exponents specialize correctly to `d = 4`, `f = 5`, `N = 9`
everywhere. The claims are stated at their true strength and the open problems are real. The
literature positioning is fair and in places generous.

What stands between the manuscript and acceptance is exposition and one proof-architecture
issue, not correctness: (i) the introduction does not state the main theorem and is a single
overloaded paragraph; (ii) the general-dimension capacity asymptotic, on which the main theorem
depends, is proved only by reference to a sketched order-ten proof, although the appendix
already contains everything needed for a complete proof; (iii) `thm:general` has small
hypothesis/usage mismatches and forward references. I would not need to see the paper again if
Major comments 1-3 are addressed as described; Major 4-5 can be checked editorially. If the
authors prefer not to restructure the capacity proof (Major 2), I would ask for the three gaps
in Section 3.3 to be closed in place, and would want to see that version.

Unverified items, for the editor's record: computational claims in Appendix B and the order-26
remark; Michel's Theorem 7.1; the four pinpoint citations listed in Major 4.

---

## 7. Style-guide conformance (`papers/style-guide.md`)

The "AI assistance disclosure" section is a fixed mandatory block and is not assessed here
beyond noting that it is present, unnumbered, and placed immediately before the bibliography.

### 7.1 Stylistic model

**Partly.**

- Central idea early: conforms in the abstract (entropic selection; wide quartic basin versus
  narrow arcs) and in Figure 1; does not conform in the introduction, where the mechanism is
  not explained before the literature.
- Severe skeleton, main theorem early: does not conform. The principal theorem is in
  Section 8.
- Calm tone: conforms. No self-advertisement found; "Notice that the ratio 13/20 is canonically
  forced by symmetry" (Section 4) is the nearest thing to emphasis and can be cut.
- Expand where understanding is won, compress the routine: partly. Appendix A expands the right
  places. Section 5's proof of `thm:cap` and Step 2 of `thm:general` compress steps a referee
  must reconstruct.

### 7.2 Governing principles

**Partly.**

1. Lead with object, question, result: object and question yes (first three sentences);
   result no.
2. Make every word tell: mostly. Repetition: the "no exclusion of higher-energy minima" point
   appears after `eq:gapupper`, in `thm:general-markov`, after `thm:markov`, in the
   Kuwae-Shioya paragraph, and in Section 10 item 2. Keep two (the theorem and the open
   problem).
3. Hierarchy: partly. The Petersen/two-graph aside (Section 2), the `S_5`-uniqueness aside
   (Section 4) and `eq:opticalresistance` receive the same weight as load-bearing statements.
4. Natural strength with trust boundary: conforms. Numerics are explicitly marked as
   orientation only; the L-BFGS check is marked "suggestive but not a proof".

### 7.3 Layered exposition and two-track architecture

**Partly.**

- One-clause glosses at first use: conforms for "conference matrix" (abstract and Section 1),
  "optical"/"transmission" (Section 3), "plateau sets" (Section 5). Does not conform for
  "switch"/"switching by `s`" (Section 2, `thm:bridge`), "regular two-graph", "Muckenhoupt
  constant" (Section 8 opening), "horn", "core", "collar", "mouth", "valley".
  Fix: one clause each at first use.
- Conventions where adjacent fields differ: conforms (volume versus Haar; couplings not divided
  by `n`; the SDE fixing the time unit). This is done well in the first paragraph.
- Roadmap before multi-stage arguments: conforms for `thm:poincare` and `thm:general-markov`;
  absent for `thm:cap` and `thm:six-census`.
- Model case containing the mechanism in miniature: conforms. Order ten is the model case for
  `thm:general`, and Section 7 opens by saying which part is general and which is the
  conference verification.
- Four rhetorical levels (problem, mechanism, exact proof, verification boundary): the
  verification boundary is kept separate (final section); problem and mechanism are entangled
  with the literature in the introduction.
- Conceptual overview before literature survey: does not conform (Section 1).
- "What to retain / what to skip" before a dense proof: conforms before
  `thm:general-markov`; missing before Appendix A as a whole (the paragraph beginning "The
  proof of `thm:general-markov` compares averages …" partly does this for the five lemmas).
- Results-and-mechanisms table: not present; one would help. Suggested columns: scale
  (vertex mass, tube mass, capacity, time), general exponent, order-ten value, where proved.
  The table in Section 3.1 of this report can serve as a starting point.
- Duplicated proof summaries: partly. The mass law is proved in `thm:mass`, again in Step 2 of
  `thm:general`, again in `lem:general-cyl`(ii). The capacity law is argued in `thm:cap`,
  Step 4 of `thm:general`, and `lem:general-cyl`(iii).

### 7.4 Introductions and abstracts

**Abstract: conforms, with one reservation. Introduction: does not conform.**

- Abstract diagnostic: object (yes), principal theorem (yes: selection and the six-state
  chain on timescale `ε^{-3/2}`), mechanism in one sentence (it takes two: "The mechanism is
  entropic: …" plus the resistor sentence; acceptable since the mechanism is the headline),
  consequences and boundaries (order-six contrast, general theorem). "We prove" is used
  ("We prove that arbitrarily weak noise nevertheless selects those six states"); the last
  sentence has "A general local theorem proves …", which should be "We also prove …". The
  abstract is close to a table of contents in its second half (order six, cut eigenvalues,
  general theorem in three consecutive sentences); consider cutting the cut-eigenvalue
  sentence to a clause. I did not read the README, so the lede-identity rule is not assessed.
- Default opening sequence: (1) object and question - conforms. (2) principal theorem
  stated precisely - does not. (3) key idea in plain terms - does not (it is in the abstract
  only). (4) strategy of proof - does not. (5) literature - present but precedes everything
  else and is not separated from the contribution statement.
- Novelty account: one sentence listing five items ("We construct an explicit solvable
  conference network with …"); replace with a theorem and one sentence of what is new.
- Roadmap: the last sentence gives one; with informative section titles it could be dropped
  or reduced.
- Novelty disclaimers repeated later: conforms (the Moessner-Chalker point recurs at the start
  of Section 7 and after `thm:general`, but each time with new content).
- Programme-paper rules: conforms. No banners or ordinals; the companion is cited by title in
  the bibliography and as `[1]` in text. At first mention in the body ("the optical exchange
  spectra of [1]", "as in [1]") the companion is not named by title; add the title once.

### 7.5 Theorem and proof architecture

**Partly.**

- Lead with the form that carries the contribution: conforms for individual statements.
- One theorem, one conceptual scale: partly. `thm:general` combines mass law, capacity law and
  hitting time, with the hypotheses (a)-(b) in the same environment; `thm:six-census` combines
  the scheme-theoretic count, the physical census and the saddle-connection graph. Split
  `thm:six-census` into census and network; consider splitting `thm:general` into (1) and (2).
- Stable semantic identifiers for theorems: conforms (`thm:graph`, `thm:bridge`, `thm:mass`,
  `thm:cap`, `thm:time`, `thm:general`, `thm:poincare`, `thm:general-markov`, `thm:markov`,
  `thm:six-census`, and the lemmas).
- Stable semantic labels for displays, `\eqref`, no `\tag`: partly. No `\tag` or hard-coded
  numbers found. The `eq:s8-…` family (about twenty labels) encodes a section number
  (Section 8) although the displays live in Appendix A; rename to `eq:junction-…`/`eq:slice-…`. In prose, "Step 1 of the proof of
  Theorem …" references are by step number, which is fragile but conventional.
- Identify classical inputs before a proof and where they enter: conforms in Appendix A
  ("Three classical inputs are used" - Bakry-Émery, Holley-Stroock, Muckenhoupt, each with the
  form used). Partly elsewhere: Bovier et al. is named only after the proof of `thm:time`;
  Michel is named inside the Section 9 paragraph; Halmos is cited at the end of the proof of
  `thm:bridge` although the proof is self-contained.
- Strategy paragraph with the causal picture and the bottleneck: conforms for
  `thm:poincare` and `thm:general-markov` (both name the step where the naive argument fails).
  Missing for `thm:cap`.
- Separate conceptual reduction from finite exclusion: does not conform in the proof of
  `thm:six-census` (Major 5).
- Avoid "clearly/obviously/it follows" at tested bridges: conforms; none found. "word for
  word" (`lem:general-cyl`(iii)) is the functional equivalent and sits exactly on a bridge a
  referee tests.
- No checker filenames/hashes inside proofs: conforms. File names appear only in the
  "Computational verification" section.

### 7.6 Computational and formal evidence

**Partly.**

- Five categories distinguished: the verification section separates symbolic bundles from
  non-load-bearing numerics, and the text marks numerics as orientation. Within Appendix B the
  boundary between text proof and computation is not marked at the point of use (Major 5).
- For each essential finite computation - domain, completeness, symmetry reduction,
  exact-arithmetic assumptions, acceptance criterion, entry point, toolchain version, expected
  output, resources, archival version: partly. Given: domain and completeness for the order-26
  search (all `2^{25}` sign vectors), exact arithmetic (rational / `Q(i)[x]/(f)` / SymPy), an
  independent replay, a hash manifest and one entry-point command. Missing: toolchain versions
  (Python, SymPy), expected outputs, resource requirements, an archival version or DOI of the
  artifact, and a statement per claim of whether it is certificate-checked, independently
  reproduced, or trusted execution (the replay coverage for order six is described as partial,
  which is the right kind of statement).
- Formal results: the source carries per-theorem formal annotations, but the rendered paper
  makes no formal-verification claim at all. If a formalization is part of the release, the
  guide requires one matter-of-fact mention with the toolchain, the trust base, and exactly
  which statements are covered (the annotations suggest: algebraic parts of `thm:graph`,
  `thm:bridge`, `lem:comparison`, `thm:time`, `thm:markov`, `thm:six-census`, and nothing for
  the analytic theorems). If it is not part of the release, no change is needed. I did not read
  the annotation file, so I cannot say which applies.
- AI assistance disclosure: present, unnumbered, immediately before the bibliography.
  Wording not assessed.

### 7.7 No process details

**Partly.**

- Process-word grep (reviewer, referee, red team, forecast, registered, fixed before, draft):
  no hits in `main.tex` or `body.tex`.
- Acknowledgments: "This investigation was prompted by … The mathematical question answered
  here was not among the questions posed at the outset." The second sentence narrates how the
  work came about; the guide excludes this. Suggested fix: keep the acknowledgment of the
  prompt, delete the second sentence.
- The sentence after `eq:gapupper` and Section 10 item 2: "In an exploratory
  numerical check, 1000 independent L-BFGS-B runs from random starts all reached energy `-15`"
  and "supported only by exploratory numerics" (after `eq:gapupper`). These state a test by its
  criterion and outcome, which is allowed; "exploratory" is a process word and can go
  ("A numerical search (1000 L-BFGS-B runs from random starts) found no minimum above `-15`;
  this is not a proof").
- "For numerical orientation only (not a certified enclosure)": acceptable as an evidence
  boundary.

### 7.8 Literature, novelty, and tone

**Mostly conforms.**

- Pinpoint citations: conforms (equation- and theorem-level citations for Moessner-Chalker,
  Holmes-Cerfon et al., Hsu, Kuwae-Shioya, Michel). Bovier et al., LMS, Berglund-Gentz,
  Katzenberger are cited at paper level; acceptable where no specific statement is used,
  but Bovier et al. is an import in `thm:time` and should be pinpointed.
- Neighbours at their strongest accurate level, generous on precedence: conforms as far as I
  can judge without the sources (Section 2 of this report).
- Priority boundary once and neutrally: conforms ("In both settings the geometry is
  prescribed …; here it emerges from one fixed smooth potential").
- No lengthy description of work on different objects: partly. The introduction gives Schmidt
  two sentences and the Marvel-Strogatz-Kleinberg connection a long sentence; each could be
  one clause.
- No venue-directed prose or review-dialogue residue: conforms; none found.
- "Novel" without literature check: the word is not used.

### 7.9 Terminology and notation

**Partly.**

- One notation for one role: does not conform; see the list in Section 4 of this report.
  Highest-value fixes: `δ_0` versus Dirac `δ_0`; `κ` in Section 9; `N` in `lem:neumann`; `d` in
  the proof of `lem:comparison`; `τ` (four roles); `a`, `A`, `B` (rename the plateau values or
  the capacitor sets); `V(s_i)` versus `V(i)`.
- Near-synonyms for technical objects: does not conform (binary state / binary vertex /
  binary eigenstate / junction / vertex / valley). Suggested: "binary state" for the
  configuration, "vertex" for the point of `M`, "junction" for its neighbourhood; drop
  "valley" except in "valley index" or rename `ι_δ` the junction index.
- Acronyms: "QMC" (verification section) and "L-BFGS-B" are not expanded; "SHA-256" is
  universal.
- Title case: conforms ("Noise Chooses Six States: Barrierless Switching of Ten Kuramoto
  Oscillators").
- Date: conforms (`December 2026`, month and year only, no qualifier).
- Domains, quantifiers, conventions before use: mostly conforms (metric and volume
  conventions; time unit). The quantifier structure of `δ_1`, `δ_0`, `δ_f` is spread over
  Sections 5 and 7 and Appendix A (Minor 24, 40).
- Theorem statements synchronized: `thm:markov` versus `thm:general-markov` on `δ_0`
  (Minor 31).

### 7.10 Figures, tables, and exact data

**Mostly conforms** (assessed from source and captions; I did not inspect the rendered
figures for legibility or colour-independence).

- Each figure has a job: Figure 1 (the two landscapes and their escape laws) and Figure 2
  (transverse volume versus resistance along an arc) both do.
- Captions define encodings and state the point: conforms; Figure 2's caption includes the
  useful caveat "regular-arc limiting expressions, not finite-temperature densities at the
  junctions".
- Figure 1's caption gives `ΔE ≈ 0.031` and "limiting mass 1/6 each" before either is derived;
  acceptable for an orienting figure.
- Tables: none. A scale/exponent table would serve the repeated general-versus-order-ten
  comparison (7.3).
- Build log: no overfull boxes or undefined references reported.

### 7.11 Sentence and paragraph discipline

**Partly.**

- One job per paragraph: does not conform in Section 1 (first paragraph), Section 4
  (paragraph after `eq:quartic`), Section 9 (second paragraph), and the verification section
  (one paragraph listing every bundle).
- Sentences carrying claim + qualification + citation + consequence: several in Section 1,
  e.g. the Marvel-Strogatz-Kleinberg sentence and the Schmidt-Luban sentence; the order-26
  sentence after `thm:general`; the quartic-points bullet in Appendix B (one sentence of about
  150 words with three nested parentheses).
- Listed chatbot-register vocabulary (delve, intricate, meticulous, pivotal, underscore,
  comprehensive, crucial, enhance, insights, nuanced, showcase, realm, seamless, unveil,
  utilize): no occurrences. Also none of "remarkable", "surprising", "powerful", "it is worth
  noting", "for completeness", "we emphasize".
- Automatic transitions and stage labels: "Moreover" at `lem:comparison` (statement),
  Section 4 ("moreover, converting …"), `lem:tube-limit` (statement); "Notice that" /
  "Notice the" in Section 4, after `thm:time`, after `thm:markov`; "Specifically" in
  Section 4; "Thus" opens several consecutive sentences in Sections 2-4. Fix: delete the
  three "Notice" openers and "Specifically"; replace "Moreover" in theorem statements by a
  new sentence or an enumerated item.
- Canned moves: the introduction's five-item contribution list; "not a point mass at `s_i`
  or the stationary distribution conditioned on `A`" (Section 6, legitimate clarification -
  keep); habitual triples are rare.
- Architectural metaphors for logical dependence: "load-bearing" in the verification section
  ("are not load-bearing for any theorem"); replace with "no theorem depends on them".
- Parentheses containing a second argument: Section 4 (the `S_5` aside), after `eq:gapupper`,
  Section 9 (`0.5%` remark), Section 10 item 2 (the L-BFGS remark), Appendix B bullets.
- Lists revealing parallel structure: conforms ((P1)-(P2), (a)-(b), (J1)-(J3), the three open
  problems).

### 7.12 Conclusions and open problems

**Partly.**

- Open problems: conforms. Three concrete, actionable problems, each separated from what is
  proved, each with enough context.
- Conclusion restating the conceptual bridge: there is none; Section 9 ends with a one-sentence
  contrast and Section 10 opens directly on the open problems. A short paragraph at the start of
  Section 10 saying what the order-ten example teaches (junction volume, not energy, sets the
  timescale; the cut spectrum sets both the transverse stiffness and the resistance) would do
  it without repeating the abstract.
- End mathematically, not administratively: does not conform. After the appendices the paper
  closes with "Computational verification", acknowledgments and the disclosure, so the last
  mathematical impression is a list of file names. The disclosure's position is fixed; the
  verification section could move before the appendices or become a lettered appendix placed
  before Appendix A, so that the appendices' mathematics is not followed by an unnumbered
  administrative section.
