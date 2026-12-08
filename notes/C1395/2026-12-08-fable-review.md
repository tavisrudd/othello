# Merged referee report: `conference-noise-metastability`

Date: 2026-12-08. Final merged version of two independent cold reads: Fable (this file's first
draft) and a second reviewer (Claude Opus, `notes/C1395/2026-12-08-claude-review-observations.md`).
Neither read the other's work, or any earlier review, before writing.

**Erratum (from C1404, commit 637a24687):** the order-26 "ground strata of local dimension 4 and 5"
stated in Section 0 and Mystery-ledger rows 15-16 are an artefact: the projection measured the
span of several 3-dimensional sheets meeting along an arc. Every order-26 sheet found is
3-dimensional. See `notes/C1404/2026-12-08-report.md` for the exponent hierarchy (binary vertices
win, exponent 19/2).

Attribution tags: **[B]** found independently by both reviewers; **[F]** Fable only; **[C]** second
reviewer only. A [C] item marked "(F-checked)" was re-verified by Fable during the merge.

Object: `papers/conference-noise-metastability/` — `main.tex` (line numbers refer to it; equation
numbers to the built PDF), `visual_proof/noise_visual_proof.tex`, `README.md`, `claim-ledger.md`,
`verification/`. `python3 verification/verify.py --check` passes.

Scratch (not evidence, not committed):
`/tmp/claude-1000/s/583402922348/scratchpad/fable/{t10,tK,t6,tmin,tp25,tp25b}.py` (Fable);
`/tmp/claude-1000/s/583402922348/scratchpad/{paley,paley2,petersen}.py` (second reviewer).

## 0. Reconciliation of the order-26 count

Conflict: the first Fable draft said the Paley matrix of order 26 "gives 30 binary `+5`
eigenvectors"; the second reviewer's exhaustive search found 130.

Resolution: **130 is the correct total; 30 was the count of a restricted family and the draft's
wording was wrong to present it as the total.**

- Same matrix in both runs: Paley conference matrix over `F_25 = F_5[t]/(t^2-2)`, apex coupled
  `+1` to all field points, `C^2 = 25 I`.
- Fable's original run (`tp25.py`) only *tested* the vectors `(1; 1 - 2*1_X)` with `X` a union of
  two parallel lines of `AG(2,5)` in one of the three square-direction parallel classes
  (`3 * C(5,2) = 30` candidates); all 30 passed. It never searched outside that family.
- Second reviewer's run (`paley.py 5 2`): all `C(25,10)` subsets `N` of size `(q-l)/2 = 10` with
  apex `+1`: 130 solutions.
- Fable's merge-round recount (`tp25b.py`), wider domain and independent code: **all `2^25` sign
  vectors on the field points with apex `+1`** (no size restriction, bit-enumeration, integer
  arithmetic): exactly 130, every one with `|N| = 10`, spanning the 13-dimensional `+5`
  eigenspace. Stop condition: full enumeration. Modulo the global sign this is the complete list.
- Pair statistics agree exactly: of `C(130,2) = 8385` pairs, 1950 have optical rank `k = 11`
  (cut sizes 12/14); 6435 have `k in {5,7,8,9}` (845, 1300, 1950, 2340 respectively).
  Gram values off the diagonal: `+-2, +-6, +-10, +-14`.
- 30 of the 130 are two-parallel-line unions; the other 100 are not (second reviewer), so they
  are genuinely three-class sums `a_i + b_j + c_k`.

Effect on the linkage / `d > 2m` picture (Fable, new in the merge round; local dimension measured
by projecting kernel perturbations back onto `U = 0` and taking the rank of the displacements):

| Pair type `k` | Hessian zero modes on the open arc (mod rotation) | Measured local dimension of the ground locus at mid-arc |
|---------------|---------------------------------------------------|---------------------------------------------------------|
| 11            | 1                                                 | 1 (isolated arc, Thm 3.1 applies)                       |
| 9             | 3                                                 | 3 (the equilateral 6-gon linkage space of one class)    |
| 8             | 4                                                 | 4                                                       |
| 7             | 5                                                 | 5                                                       |
| 5             | 7                                                 | about 1: six zero modes are not integrable; the whole arc is singular |

So the draft's statement "each parallel class carries a 3-dimensional family, `d = 12 > 2*3`" is
true but incomplete: smooth ground strata of dimension at least 5 exist, and the `k = 5` arcs are
degenerate along their entire length, a phenomenon with no order-ten analogue. The criterion
"vertex wins iff `d > 2m`" (ej-6) survives as the right *local* test against a smooth
`m`-dimensional stratum: at order 26 a binary vertex has `d = 12`, exponent `13/2 + 12/4 = 9.5`;
a smooth `m`-stratum has exponent `(25-m)/2`. Binary selection therefore fails only if a stratum
of dimension `m >= 7` exists (`m = 6` is the logarithmic tie). Largest dimension seen: 5. Whether
binary states are selected at order 26 is **open**; both reviewers agree order ten is the graph
case and order 26 lies outside Thm 7.1.

## 1. Summary and contribution

The paper studies the reversible diffusion `L = eps*Lap - grad(U + eps V).grad` on `T^10/S^1`
for the Kuramoto-type energy of the order-ten symmetric conference matrix. Claims:

1. (Thm 2.1) Ground-state locus = doubled `K_6`: fifteen closed geodesic circles, thirty arcs.
2. (Thm 3.1) Along any quadrature circle of any conference matrix the Hessian spectrum is
   `l(1 +- sqrt(1 - h_j sin^2 2tau))`; at order ten `h = 8/9` (x3).
3. (Lemma 4.1, Thm 4.2) Explicit quartic `Q` at a vertex; `Z ~ K eps^{7/2} sum e^{-V(s_i)}`;
   concentration on six vertices; `U/eps => Gamma(7/2,1)`.
4. (Thm 5.1, 6.1, eq. 22) Two-sided capacity limit with `g = sqrt(30) pi^4/96`; mean hitting time
   `~ K/(10g) eps^{-3/2}`; spectral upper bound `12g/K`.
5. (Thm 7.1) Abstraction to quartic-junction graphs with `d > 2` soft modes.
6. (Thm 8.1, 8.2) Local Poincare inequality, gap `>= c eps/delta^2`; `L^2(mu)` resolvent and
   finite-dimensional convergence to a six-state Markov chain.
7. (Sec. 9, App. A) Order six: exact critical-point census (degree 252), dodecahedral saddle
   graph, Arrhenius gap via Michel.

Joint verdict: neither reviewer found a false statement. Sections 2-7 and Appendix A are correct
and essentially complete. Section 8 is correct in strategy, and both reviewers re-derived its
displayed estimates, but both proofs are outlines with load-bearing steps asserted. Both
reviewers independently flagged the same two defects in Thm 8.2 (G1, G3 below).

## 2. Significance and scope

- A fully explicit instance of thermal order-by-disorder with rigorous *dynamics*: sharp singular
  Laplace law, a two-sided capacity limit across singular junctions, and a Markov limit on a
  polynomial timescale. The static mechanism is Moessner-Chalker soft-mode counting; the paper's
  own contributions are the capacity theorem, the optical/cut identity, the exact quartic, and the
  local Poincare inequality with the correct `delta^2/eps` scaling.
- Scope limits to state up front:
  (i) [F] selection is polynomially weak: arcs carry probability `O(eps^{1/2})` with an order-one
  constant (about `1.66 eps^{1/2}` on the middle halves of the arcs alone);
  (ii) [F] `K` is an explicit integral known to four digits, not a closed form;
  (iii) [B] the Markov limit is for the stationary process in the iterated limit, and the spectral
  statement is one-sided;
  (iv) [B] order ten is the graph case; the next admissible order is not (Section 0);
  (v) [B] the order-six Arrhenius regime needs `eps << 0.03`.
- [C] Why order six is different is arithmetic: a binary `+l` eigenvector needs `s^T C s = n l`
  with integer left side, so `l = sqrt(n-1)` must be an integer; with `n = 2 mod 4` this gives
  `n = 10, 26, 50, 82, ...`. Order six (`l = sqrt 5`) cannot saturate the spectral bound with
  binary states. The paper should say this in Sec. 1 or Sec. 9; it is the one-line reason for
  the title's contrast.

## 3. Correctness

### 3.1 Per-result verdicts

| Result                        | Lines   | Verdict                    | Checked by | Independent check                                                   |
|-------------------------------|---------|----------------------------|------------|---------------------------------------------------------------------|
| Eq. (2) defect identity       | 26-29   | complete                   | F          | by hand                                                             |
| Sec. 2 setup, (5), (6)        | 42-50   | complete; S6 claim unproved in text | B | Gram `12I-2J`, `CB = 3B`; exactly six binary +3 states (F enumeration, C exhaustive) |
| Thm 2.1 ground-state graph    | 52-71   | complete                   | F          | both cases re-derived                                               |
| Thm 3.1 optical-dynamical     | 74-86   | complete (wording nit)     | B          | by hand (B); numeric spectra on three pair types (F)                |
| Order-ten constants           | 88-97   | complete                   | B          | `96 sqrt2 sin^3`, `v`, `L` by hand (B) and numerically (F)          |
| Quartic `Q`, zero set         | 102-113 | complete                   | B          | by hand (B); `U_eff/Q -> 1` numerically (F)                         |
| Lemma 4.1                     | 117-129 | complete                   | B          | normal Hessian `100 I` by hand                                      |
| `K`, (12)-(13)                | 131-140 | complete                   | B          | polar formula (B); own QMC `K = 122.87-122.89` (F)                  |
| Thm 4.2 mass / Gamma law      | 142-152 | complete                   | B          | exponents (B); Laplace-transform argument (F)                       |
| Thm 5.1 capacity              | 168-208 | complete                   | B          | `g`, `R` by hand (B) and by quadrature (F)                          |
| Thm 6.1 hitting time          | 223-237 | complete                   | B          | Green identity normalisation                                        |
| Eq. (22) gap upper bound      | 241-245 | complete                   | F          | min-max                                                             |
| Thm 7.1 general principle     | 252-270 | complete (minor)           | F          | exponents re-derived                                                |
| Thm 8.1 local Poincare        | 283-343 | fixable gaps (write-up)    | F          | every displayed scaling re-derived                                  |
| Thm 8.2 Markov limit          | 351-388 | fixable gaps (write-up)    | B          | energy bound, valley variance, `O(delta^2)` horn bound re-derived by both |
| Sec. 9 order-six constants    | 393-411 | complete given Michel      | B          | `kappa`, Laplacian root (B); Newton census of all 132 points (F)    |
| Thm A.1 census + dodecahedron | 440-461 | complete (nits G7-G9)      | B          | invariant-torus argument judged rigorous by both                    |

Numbers reproduced: `g = 5.557620465`, `R = 0.1799331`, `K ~ 122.88`, `K/(10g) ~ 2.211`,
`12g/K ~ 0.5427`, `Delta E = 0.0311293365`, `det H_m = 9`, `|det H_s| = 13.04662`,
`lambda_- = 2a - 2`, `kappa = 0.03087822`, binary energy counts 6/10/10/6 with Morse indices
2,2,3,3 (not stated in the paper), Euler-characteristic check `20-30+16-16+30-20 = 0`.

[B] Cross-check the paper does not make, found by both: the soft arc eigenvalue of Thm 3.1,
`lambda^- ~ (16/3) tau^2 = (5/9) s^2`, equals the transverse Hessian of `q` on a null line
(`100` in `u`-coordinates). General rule [C]: normal Hessian along a zero line `= 2 l h/v^2` per
unit `s^2`. Consequences: [F] the `s -> 0` asymptote of `w(s)` equals the vertex-side Gaussian
volume (both `42.68 s^{-3}`); [C] the horn weight `eps^4 r^{-3}` is the endpoint asymptotic of
`w`, so the quartic core carries zero resistance at leading order and the full-arc `g` is the
true inter-junction conductance.

### 3.2 Gaps, in decreasing weight

G1 [B]. Thm 8.2, lines 376-382. `|fbar_e(r_0) - a_i| -> 0` is claimed from an `L^2` variance bound
at a single radius, which it does not control. Both reviewers give the same fix: average over the
collar `r in [r_0, 2r_0]` (mass fraction bounded below) and use the radial-derivative bound (25)
to pass to one radius. [F] In addition "Hence `|F_e(delta) - a_i| <= C delta^2`" identifies a
flat-tube weak limit with spherical-cap, fast-averaged means; needs strong `L^2` convergence on
cylinders, the sup bound on `f` for tails, and the `O(eps|Y|^2/r)` slice offset.

G2 [F]. Thm 8.2, lines 371-375. The bilinear pairing `D(f, phi-tilde)` lives on the fixed-radius
tube; Thm 5.1's argument is for a quadratic form on `|Y| < R`. Add the Cauchy-Schwarz tail
estimate and the exponentially small patching region. Line 365: "along a subsequence".

G3 [B]. Thm 8.2, line 387. "Trotter-Kato for symmetric Markov semigroups" does not apply as
cited: the spaces `L^2(mu_eps)` vary, the limit space is `R^6`, resolvent convergence is proved
only for valley-constant data, the projection depends on delta, and the limit is iterated. Fixes
offered: Ethier-Kurtz Thm 1.6.1 along a diagonal sequence plus the standard f.d.d. induction [F];
Kurtz / Kuwae-Shioya with explicit embedding maps, or the Landim-Marcondes-Seo resolvent approach,
which is this proof's architecture and supplies the f.d.d. conclusion [C]. Adjudication: these are
compatible; citing Landim-Marcondes-Seo is the shortest route if its hypotheses (stated in
`L^inf`/pointwise form) can be met from the `L^2` statement, otherwise use Ethier-Kurtz. No
reference is given now.

G4 [F]. Thm 8.1, lines 340-342. "Anchored to the collar" and "standard overlap gluing" are
assertions. Fill: start the ray Hardy inequality at each `t in [r_0, 2r_0]` and average; state the
gluing lemma with its dependence on overlap fractions. The claimed Muckenhoupt constant
`O(eps^2/r_0^6)` is right.

G5 [F]. Thm 8.1 hypotheses. `eps^{1/4} << delta` must be `eps <= c_0 delta^4`; cap radius
`< pi/2`; Riemannian Hessian on the sphere; the uniform comparabilities at lines 303 and 333 are
true (need `R_0` large) but unproved; non-even case needs the Euler-field argument for
`partial_r R`.

G6 [C]. Line 281, "Theorems ... hold verbatim with `A-tilde` in place of `A`". The cylinders
extend a fixed `delta_f` in the fast directions, possibly larger than `delta`, so the Thm 5.1
test function must be re-patched to be constant on `A-tilde_i`. Harmless because `U >= c
delta_f^2 > 0` off the ground locus there. Adjudication: the Fable draft passed this sentence
after checking only that tube collars lie inside the cylinder; the second reviewer is right that
the upper-bound construction also changes. One sentence fixes it.

G7 [B]. App. A, line 446. "would lie entirely in the affine open torus, which is impossible"
needs its reason: on the solution set the boundary is `{z_0 w_0 = 0}`, a `(1,1)` divisor, ample
on `P^5 x P^5`, hence meets every positive-dimensional subvariety. Both reviewers supplied the
same justification. [F] The length-two step is sound: with rank 9 the residual along the implicit
curve has the same `t^2` coefficient as along the straight line because `l^T DF = 0`.

G8 [B]. Sec. 9, line 399, Michel's Theorem 7.1. The configuration is non-generic (all minima at
one depth, full symmetry). State and check the hypotheses (separating-saddle / labelling
assumptions), not only the conclusion. [F] A Theorem 7.1 exists in Sec. 7.1.1 of arXiv 1702.01837
and concerns the weighted-graph description; its leading coefficient squares to the paper's
`kappa` under `phi = E/2`, `h = eps`. Exact hypotheses not read by either reviewer. The paper is
not in the shared literature cache.

G9 [F]. App. A, line 452: distinctness of the thirty orbit points at each root needs `f`
irreducible over `Q(i)` (true, F-checked). Line 460: trajectory convergence needs isolated
critical points; `E(0,phi) >= E_s` is asserted (true numerically). [C] The restricted flow is a
gradient flow because the torus tangent vectors are orthogonal to `1`.

G10 [F]. Thm 3.1, line 79: say "for `sin 2tau != 0`" and note `0 < h_j <= 1`.

G11 [C]. Lines 61-63 of the second reviewer's notes: Thm 8.1 is stated in the general setting but
Thm 8.2 only at order ten. The general version (timescale `eps^{-(d+2)/4}`, generator with `m_i`
and `g_{e,V}`) is free and should be stated. Fable agrees; the proof uses nothing order-ten
specific beyond Thms 4.2/5.1, which Thm 7.1 already generalises.

G12 [F]. Computation as proof. Rank-9 Jacobians, orbit sizes, Hessian characteristic polynomials
and the `G(10,2)` isomorphism rest on the SymPy generator; the stdlib replay covers only the
rational/combinatorial subset (its "degree 252" check sums four JSON integers; its `kappa` check
evaluates the closed form). `main.tex` line 464 states this correctly; README does not.

### 3.3 Limits and uniformity: status

| Claim                                              | Line    | Status                                      |
|----------------------------------------------------|---------|---------------------------------------------|
| Vertex mass by dominated convergence               | 151     | proved                                      |
| Tubular weight -> `w_e e^{-V}` uniformly           | 183     | routine, asserted                           |
| Capacity: eps -> 0 at fixed delta, then delta -> 0 | 169-173 | proved; order of limits stated              |
| Poincare constants independent of eps, delta       | 284     | true; ingredients asserted (G4, G5)         |
| Energy bound uniform in eps, delta                 | 359     | proved (both)                               |
| `a^(delta) -> a`                                   | 387     | proved given G1-G2                          |
| Semigroup / f.d.d. convergence                     | 387     | needs G3                                    |
| Coupled `delta = delta(eps)`                       | 416     | correctly listed as open                    |

## 4. Exposition and organization

### 4.1 Structure

- [F] No main theorem in the introduction; the abstract is a table of contents. One headline
  theorem on page 2 plus a five-line proof map.
- [F] The mechanism is never said in one sentence: hop time = vertex mass / capacity, and
  quartic directions have width `eps^{1/4}`.
- [B] Sec. 8 invokes Bakry-Emery, Holley-Stroock, Muckenhoupt, gluing and Trotter-Kato with no
  citations.
- [C] Sections 2 and 4 read as coordinate tricks; naming the underlying objects (ej-9) makes them
  canonical.
- [F] Title-page figure has no caption and no reference.

### 4.2 Notation

- [F] "optical", "transmission", "exchange" are never defined here. "hidden labels" (line 102)
  is opaque.
- [B] `Z_0` used at line 359 before definition.
- [C] `i` is both an index and the imaginary unit in Thm 2.1 (`s_i cos tau + i s_j sin tau`).
- [C] `m_i` is defined twice with different normalisation (Thm 7.1 and eq. 26).
- [B] Overloads: `g` (conductance, test function, data vector), `B` (sign matrix, block, target
  set, `B_H`), `A`, `h` (cut eigenvalues, equilibrium potential, Witten parameter), `L`, `a`,
  `Q` vs `\Q`. [F] also `R`, `s`, `lambda`, `l`, `tau`, `eps_i`.

### 4.3 Mismatches between surfaces

1. [F] README Method item 3 cites the optical resistance as "(11)"; in the PDF it is (20).
2. [F] README order-six verification row credits the stdlib replay with Hessian and boundary
   checks it does not perform.
3. [F] README "proved in the manuscript" row omits Sec. 8.
4. [F] Visual companion p. 4 "not yet a full Markov-chain limit" and footer "Sections 1-6" are
   stale.
5. [B] Abstract/README "Every result persists under an arbitrary smooth energy perturbation":
   the gap bound and all of Sec. 9 are `V = 0` only.
6. [C] Abstract and README must not suggest a two-sided spectral result; a spurious local minimum
   would put an exponentially small eigenvalue below the six-state cluster. [F] Lines 245 and 390
   need one reconciling sentence.
7. [F] "exact polynomial first-passage prefactor" (line 39): `K` is explicit, not exact.
8. [F] `claim-ledger.md` calls the Thm A.1 proof self-contained; it is certificate-dependent.

## 5. Major comments

M1 [B]. Write Section 8 as proofs (G1-G6, G11), with references.

M2 [B]. Literature positioning. Both reviewers independently named Landim-Marcondes-Seo,
Berglund-Gentz and Freidlin-Wentzell graph diffusions. Also: Avelin-Julin-Viitasaari [C];
Menz-Schlichting, Zwanzig / Fick-Jacobs, Kapovich-Millson polygon spaces [F]; Kuchment-Zeng and
Post on thin domains to quantum graphs, Watanabe's singular learning theory, equiangular tight
frames, Ling-Xu-Bandeira / McRae-Boumal benign landscapes [C]. All recalled from memory; each
must be checked and logged per the literature-audit conventions before manuscript use. The
ledger's novelty rows currently measure only against Moessner-Chalker and BEGK.

M3 [B]. State the regime and the arithmetic reason for the order-six contrast (Sec. 2 (i), (v),
and the `l` integrality dichotomy).

M4 [F]. `K`: certified enclosure or weaker language.

M5 [B]. Any "next instance" or generality remark must say that order 26 is outside Thm 7.1
(Section 0).

M6 [F]. Trust boundary of App. A at point of use (certificate keys; which facts lack a replay).

## 6. Minor comments

1. [B] Line 50: prove the `S_6` symmetry in one line via `C = B B^T/2 - 3I` (second reviewer's
   `petersen.py` confirms the identity; Fable derived it by hand, with `C^2 = 9I` following from
   `B^T B = 12I - 2J`, `B1 = 0`).
2. [F] Line 60: "if `b` is constant". Line 70: note `|z_0| = 1` is automatic.
3. [F] Line 104: evenness gives `y` odd; `x in ker` gives `Dy(0) = 0`.
4. [F] Line 140: `Q(omega) ~ (5/2) theta^2` near a null direction.
5. [F] Line 221: `e_{A,B}` is a measure; cite.
6. [F] Line 247: seeds and sample counts belong in the evidence file.
7. [F] Line 253: smoothness class; "common `d`" needed only for the weights.
8. [C] Line 272: `d = 2` deserves a proposition, not an exclusion (ej-10).
9. [F] Line 275: one sentence proving the zero-gap claim (radial test functions).
10. [F] Line 397: state binary Morse indices and the Euler-characteristic check.
11. [C] Sec. 9: `ab = sqrt2 - 1` exactly (F-checked: equivalent to the generator's identity
    `a - b = ab`), so `12ab = 12(sqrt2 - 1)`; `|det H_s|` and `kappa` likely simplify.
12. [F] Line 417: a larger random-start search (same method, new seed) also finds only `-15`.
13. [C] In Thm 3.1 language "`d = k+1`": adjudication — this holds only for isolated arcs
    (`k = n/2 - 2`). In general `d = n/2 - 1` at every binary vertex regardless of `k` (order 26:
    `d = 12`, `k` from 5 to 11). The entropic criterion is therefore not "`k >= 2`" but the
    stratified test of ej-6.

## 7. ej (extra juice)

ej-1 [F]. Spectral-measure corollary of Thm 8.2: valley-indicator spectral measures converge to
`(1/6) delta_0 + (5/6) delta_{12g/K}` at `V = 0`. Makes precise what the open problem leaves.

ej-2 [F]. Correlation function: `P(same valley at 0 and t eps^{-3/2}) -> 1/6 + (5/6)
exp(-12gt/K)`; pair rate `2g/K ~ 0.0905`.

ej-3 [B]. `Q` is forced: `S_5`-invariant quartics on the sum-zero 4-space are spanned by
`p_2^2, p_4`; `max p_4/p_2^2 = 13/20`, attained exactly on the orbit of `(4,-1,-1,-1,-1)`, so `Q`
is the extremal nonnegative invariant; the scale `1/8` is fixed by `h = 8/9`. Found
independently by both; strongest candidate for a remark replacing the computation.

ej-4 [F]. Occupation numbers: `mu(middle halves of arcs) ~ 1.66 eps^{1/2}`; predicted
`eps^4 log(1/eps)` correction to `Z` (heuristic).

ej-5 [F]. Conditional sharp gap: no nonground local minimum at order ten implies
`lambda_j/eps^{3/2} -> 12g/K`. Ingredients present; needs decomposition bookkeeping.

ej-6 [F, revised in merge]. Stratified criterion: against a smooth `m`-dimensional ground
stratum through a vertex with `d` soft modes, the quartic integral converges iff `d > 2m`, and
the same inequality is vertex-mass dominance `f/2 + d/4 < (N-m)/2`. Thm 7.1 is `m = 1`. Order 26
needs `m` up to at least 5 and a separate treatment of the fully degenerate `k = 5` arcs
(Section 0). [C] poses the same question: what does noise select on a stratified ground locus?

ej-7 [F]. Fragility: an energy perturbation favouring arc interiors by `eta*Delta` overrides the
selection once `eta*Delta >~ (eps/2) log(1/eps)`.

ej-8 [F]. Transition-path time `O(eps^-1)` against holding time `O(eps^{-3/2})`.

ej-9 [C]. Canonical identification. The six selected states are the six Petersen graphs in the
switching class of the regular two-graph on ten points (`720/120 = 6`); the junction labels
"pairs `ab` of the other five" are the Kneser `K(5,2)` labelling; the symmetry group is
`S_6 = Sp(4,2) ~ PSigmaL(2,9)`; the matrix is the Paley(9) conference matrix. (Script-verified by
the second reviewer; consistent with Fable's bisection model `C = BB^T/2 - 3I` and with `M` being
the `K_5` incidence matrix. Fable did not rerun the script.)

ej-10 [C]. `d = 2` proposition: vertex integral grows like `log(delta eps^{-1/4})`, so vertex
mass `~ eps^{(f+1)/2} log(1/eps)` against arc mass `eps^{(f+1)/2}`: vertices win
logarithmically, with weights from horn coefficients. Fable concurs (same `int dr/r` that
produces the log term in ej-4).

ej-11 [C]. General Gamma law: `U/eps => Gamma(f/2 + d/4)` under Thm 7.1's hypotheses; the proof
at line 151 transfers verbatim.

ej-12 [C]. General Markov theorem (G11).

## 8. tt (what Tao would see or ask)

tt-1 [F; count corrected per Section 0]. Linkages. For `b` constant the order-ten ground states
are planar rhombi `|a_1+a_2+a_3| = 1`, whose moduli space is three circles meeting at collinear
configurations; Thm 2.1 is two rhombus spaces plus nine mixed circles, and Moessner-Chalker's
tetrahedron is the same object. At order 26 each square-direction class carries an equilateral
6-gon space (dimension 3, verified), but that accounts for only 30 of the 130 binary states.

tt-2 [B]. Bisection / two-graph model (minor 1, ej-9).

tt-3 [B]. Arc dynamics. [F] On the `eps^-1` scale the arc coordinate is a Fick-Jacobs diffusion,
near a vertex a Bessel process of dimension `2 - d`; escape = attempt time `eps^{-1/2}` times
success probability `eps^{d/4}`, giving `eps^{-(d+2)/4}`; "barrierless" is really a logarithmic
entropic barrier. [C] The intermediate-scale limit should be a sticky diffusion on the metric
doubled `K_6` (Freidlin-Wentzell; Kuchment-Zeng, Post). Adjudication on "absorbed" (Fable draft)
versus "sticky" (second reviewer): on the `eps^-1` scale alone the vertex is absorbing (holding
time `eps^{-3/2}` is infinite on that scale); "sticky" is the right word for a description valid
across both scales. Both are correct at their scale; the paper should say which scale.

tt-4 [B]. Varying-space convergence (Mosco / Kuwae-Shioya) as the single framework for Thm 5.1,
eq. (22) and Thm 8.2; Thm 8.1 plus trap exclusion is asymptotic compactness.

tt-5 [B]. Nonground local minima (open problem 2). [C] The six binary states make the phase
relaxation of max-cut tight with a degenerate optimal face (arcs are rank-2 optima);
Burer-Monteiro benign-landscape tools are the natural route. [F] Second-order points satisfy
`sum v_j^2 mu_j <= ||P_-(v o z)||^2`, `mu_j = Re(conj(z_j)(P_- z)_j)`; the obvious averaging gives
only `U <= 25/3 - |sum z_j^2|^2/12` (quick derivation, lightly checked). Bezout does not apply
directly because the ground graph is a positive-dimensional component.

tt-6 [C]. Singular learning theory. `Z ~ K eps^{7/2}` is a free-energy asymptotic with real log
canonical threshold `f/2 + d/4` and multiplicity 1; the `d = 2` log is multiplicity 2; the
`Gamma(7/2)` law is the singular analogue of Wilks. A clean exactly solvable example for that
literature.

tt-7 [C]. Equiangular tight frames. The rows of `B`, normalised, are ten equiangular lines in
`R^5` with angle `1/3` (the maximum). Ground states are unimodular vectors in the range of the
frame's analysis operator. (F-checked: row inner products are `+-2` out of 6.)

tt-8 [C]. Torsion cosets. The complexified ground locus is `{z in G_m^10 : z in W, z^{-1} in
W}`, `W = im P_+`; each circle is a torsion coset of a one-dimensional subtorus, and the proof of
Thm 2.1 is a unit-equation argument. Testable: is the complex variety exactly the fifteen
complexified circles? Fable's caveat: the proof of Thm 2.1 uses `conj(z) = 1/z` through real
parts (the rectangle lemma), so the complex statement is a new claim, not a corollary.

tt-9 [F]. Non-reversible perturbations (frequency detuning is not a gradient on the torus);
closed form of `K` (rational integrand on `S^3`; 20-digit evaluation then integer-relation
search); pointwise starts via `L^2`-to-`L^inf` regularisation; Hermitian conference matrices.

## 9. Hypothesis-generated conjectures

Source: an unverified social-media announcement by L. Alpoge dated 2026-12-07 (claims including
abc, effective Roth/subspace, effective Mordell, Vojta, effective Zilber-Pink, ERH/Artin). No
paper exists. **The announcement must not be cited in the manuscript, README, ledger or any
public artifact, and nothing below depends on it.** It is used only as a prompt: "if a statement
of type X held, what would it say here, and what can be tested now?" For every useful row the
test can be run today and classical unconditional results already suffice: Laurent's theorem on
torsion points of subvarieties of tori, Evertse-Schlickewei-Schmidt on unit equations,
Blokhuis / Sziklai on Paley cliques.

| If this held (hypothesis only)                  | What would follow here                                                                                          | Test runnable now                                                                                  | Classical result that suffices          | Value  |
|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|-----------------------------------------|--------|
| Effective Zilber-Pink, torus case               | Maximal anomalous subvarieties of `X_n = W cap W^{-1} cap G_m^n` effectively listable; ground strata are torsion cosets | `n = 10`: is `X_10` exactly the fifteen complexified circles? `n = 26`: are all strata generated by the 130 binary states? | Laurent; Aliev-Smyth algorithm          | high   |
| Uniform abc / unit equations over number fields | Bounded counts of unit-coordinate critical points per degree                                                    | Are all isolated critical-point coordinates algebraic units? (order six: yes, below)               | Evertse-Schlickewei-Schmidt             | medium |
| RH for curves via Stepanov                      | Character-sum constraints on binary `+l` eigenvectors of Paley(`l^2`)                                           | Classify the 100 non-line sets at order 26; structured search at order 50                          | Blokhuis; Sziklai; Hanson-Petridis      | medium |
| Effective Mordell, Vojta, ERH/Artin, Skolem     | Nothing: the objects carry no height or integrality content                                                     | none                                                                                               | n/a                                     | none   |

Adjudication of an internal tension in the second reviewer's notes: one section lists these tests
and a later one concludes "no conjecture from that post is testable here". Both are right in
different senses and the merged position is: the *announcement's claims* are not testable here
and add nothing; the *questions it prompts* are testable and stand on classical theorems.

Order-six unit result [C; F-checked with SymPy]. The saddle coordinates `x -+ ib` have minimal
polynomial `x^8+4x^7+8x^6-4x^5-2x^4-4x^3+8x^2+4x+1`: monic, constant term 1, palindromic, not
cyclotomic. With the binary and three-phase points, every order-six critical-point coordinate is
an algebraic unit; the saddle ones are non-torsion units on the unit circle.

**Conjecture U [C].** For every symmetric conference matrix, all coordinates of isolated critical
points (chart `z_0 = 1`) are algebraic units.

Fable's comments on Conjecture U:
- Mechanism to test it against: the critical scheme in `P^{n-1} x P^{n-1}` is stable under
  `z <-> w`, so units reduce to integrality; a coordinate fails to be integral at a prime `p`
  exactly when an interior point specialises to the boundary `{z_i w_i = 0}` modulo `p`. Hence
  U is equivalent to "no interior point reduces to the boundary at any prime".
- The boundary is nonempty in characteristic zero (30 double points at order six), so U is not
  automatic; the primes to examine first are `2` (where `+1 = -1` and the saddle quartic becomes
  `(x^2+x+1)^2`) and the primes dividing the `2x2` minors that define boundary points.
- Next tests: order-ten isolated critical points off the ground graph; order 26.

## 10. Mystery ledger

| #  | Surprising or unexplained feature                               | Found by | Status                                                                                                             |
|----|-----------------------------------------------------------------|----------|--------------------------------------------------------------------------------------------------------------------|
| 1  | Coefficients `13, 20, 1/8` in `Q`                               | B        | Settled: extremal `S_5`-invariant quartic; scale from `h = 8/9` (ej-3).                                            |
| 2  | `d > 2` is the threshold for `K < inf` and for scale separation | F        | Settled: hop time / arc diffusion time = vertex mass / arc mass `= eps^{-(d-2)/4}`.                                |
| 3  | Exponent `(d+2)/4`                                              | F        | Settled heuristically (attempt time times Bessel escape probability). No proof.                                    |
| 4  | `Gamma(7/2)`                                                    | B        | Settled: five quadratic + four quartic modes; general law `Gamma(f/2+d/4)` (ej-11).                                |
| 5  | All `h_j = 8/9`                                                 | F        | Settled: `A = J_4 - I_4`, `S_6`; trace check `sum h = 24/9`.                                                       |
| 6  | Why order six is Morse and order ten is not                     | C        | Settled: `l = sqrt(n-1)` must be an integer for binary saturation.                                                 |
| 7  | Why a graph at order ten                                        | B        | Settled: rhombus linkage / Petersen two-graph; order 26 is stratified (Section 0).                                 |
| 8  | Closed form of `K ~ 122.88`                                     | F        | Open. Gate: 20+ digits, then integer-relation search.                                                              |
| 9  | Order-six barrier is `0.5%` of the depth                        | B        | Open. Both note the crossover `eps ~ 0.03`. Fable's conjecture: a near-degenerate dodecahedral analogue of the order-ten graph. Gap: energy and Hessian profile along the thirty connections. |
| 10 | Nonground local minima at order ten                             | B        | Open. Routes: tt-5, ej-5.                                                                                          |
| 11 | Order-six boundary points have length exactly two               | F        | Open, minor.                                                                                                       |
| 12 | Is `eps/delta^2` sharp                                          | F        | Settled heuristically (arc diffusion rate).                                                                        |
| 13 | `eps^4 log(1/eps)` correction to `Z`                            | F        | Open (prediction); same mechanism as the `d = 2` log (ej-10).                                                      |
| 14 | 130 binary states at order 26, 100 not line unions              | C, F-confirmed | Open: no structural description of the 100. Count settled by two exhaustive searches (domain in Section 0). |
| 15 | `k = 5` arcs at order 26: seven zero modes, local dimension ~1  | F        | Open: a junction-like singularity spread along a whole arc. Evidence: one representative pair, numerical projection. Gate: quartic form transverse to such an arc. |
| 16 | What noise selects at order 26                                  | B        | Open. Binary vertices win unless a stratum of dimension `>= 7` exists; largest seen is 5.                          |
| 17 | All order-six critical coordinates are units                    | C        | Observed (F-checked). Conjecture U open; reduction-to-boundary test proposed (Section 9).                          |
| 18 | `ab = sqrt2 - 1`                                                | C        | Settled (equivalent to `a - b = ab`); closed forms for `|det H_s|`, `kappa` not yet written.                       |

## 11. Recommendation

Major revision, positive outlook; the two reviews agree. The mathematics checked by either
reviewer is right, including every constant. Sections 2-7 and Appendix A need only minor
additions (G7-G10, the `S_6` line, the ampleness sentence). The abstract's strongest claim rests
on Thm 8.1/8.2, which are proved in outline; both reviewers independently hit the single-radius
trace step (G1) and the misapplied Trotter-Kato citation (G3), which makes those two the firmest
findings in this report.

Top five actions:

1. Rewrite Section 8 as full proofs: collar-averaged trace (G1), varying-space semigroup theorem
   or Landim-Marcondes-Seo (G3), tail and gluing lemmas (G2, G4), quantified hypotheses (G5),
   re-patched test function (G6), and state the general Markov theorem (G11); add the missing
   references.
2. Fix the surface mismatches before any export: README equation number (20 not 11), README
   replay claim, README proof row, stale visual-companion sentence, the "every result persists"
   and "exact prefactor" wording, and remove any suggestion of a two-sided spectral result.
3. Reposition against the literature (M2) after checking each source, and state the regime: the
   `l`-integrality dichotomy, the `eps^{1/2}` arc mass, the `eps << 0.03` order-six window, and
   that order 26 has 130 binary states on a stratified locus outside Thm 7.1.
4. Add the cheap canonical upgrades: `C = BB^T/2 - 3I` with the Petersen / two-graph
   identification, `Q` as the extremal invariant quartic with its scale tied to `h = 8/9`, the
   general `Gamma(f/2+d/4)` law, the `d = 2` logarithmic proposition, and the spectral-measure
   and correlation-function corollaries.
5. Decide the status of `K` and of open problem 2: a certified enclosure of `K`; the conditional
   sharp-gap theorem (ej-5); and a card for the order-26 stratified selection question together
   with Conjecture U, both kept out of this paper.
