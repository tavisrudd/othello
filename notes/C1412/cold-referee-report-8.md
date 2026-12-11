# Cold referee report 8: conference-noise-metastability

Paper: *Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators* (T. Rudd).
Stage: cold phase of a two-phase review. Editorial charter, audience brief, style guide, prior
reports and venue were withheld and not consulted. This report is a referee's reading, not a
certification of the results.

## 1. Source and coverage

Source revision: commit `78646a6a3`, files as on disk (the paper directory was clean and
`main.pdf` postdates `body.tex`).

Read in full: `main.tex`, `body.tex` (all sections and Appendices A to C, bibliography),
`README.md`, `lean/README.md`, `verification/README.md`, `verification/imported-sources.json`
(Halmos and Bovier entries). Rendered and inspected: Figure 1 and Figure 2 (pages 2 and 4).

Run by me:

- `python3 verification/verify.py --check`: pass (three standard-library replays and manifest).
- `python3 lean/verification/check_formal_artifact.py --source-only`: pass.
- An independent floating-point script of my own (not part of the paper's bundles), which
  confirmed: `C^2 = 9I`, the Gram and outer-product identities of the six binary vectors, the
  Hessian spectrum of Theorem 3.1 at several points of three arcs, fast Hessian `6I`,
  `M^T M = 3I + J`, the ratio `U_eff/Q -> 1` near a vertex, `K = 122.86 +- 0.03` (Monte Carlo on a
  Voronoi cell of a null direction with the singularity removed by the polar Jacobian),
  `g = 5.5576`, `K/(10g) = 2.211`, `12g/K = 0.5428`, the agreement value `0.651`, the constant
  `c = 2.37` of the simulation paragraph (by hand), and for six oscillators `C_6^2 = 5I`, the
  invariant two-torus and its sum-of-squares energy, the saddle energy, `det H_m = 9`,
  `|det H_s| = 13.047`, `kappa = 0.0308782`, and a Newton multi-start census that found exactly
  the stated critical points modulo rotation with the stated energies and Morse indices.

Checked against sources in the shared literature cache: Michel (arXiv:1702.01837; framework,
Definitions 2.1, 2.3, 2.5, 2.7, Theorem 2.8, Lemma 3.3, (4.7), Theorem 5.8, Theorem 7.1); Hsu
(arXiv:2511.21548, Theorem 1.2); Wang and Zhu (arXiv:2611.14603, Theorem 2.3 and its
assumptions, at the level of the statement); Moessner and Chalker (Eq. (4.3) and surrounding
text); Holmes-Cerfon, Gortler and Brenner (Eqs. (28) and (29)).

Not verified or not assessed:

- The Lean package was not built and the axiom audit was not re-run. I read only the terminal
  statement `groundStateLocus_decomposition` and the README's scope description.
- The SymPy generators were not re-executed (only the standard-library replays ran).
- `numerical_diagnostics.py` (the published estimate of `K`, the 1000-start search) and the Rust
  simulation were not re-run; I read `summary.json` for the outside fractions only.
- Sources not in the cache were not opened: Bovier et al. (the pinpoint Eq. (2.27)), Halmos,
  Kuwae and Shioya (Thm. 2.4), Townsend, Stillman and Strogatz, Abdalla et al., Marvel et al.,
  Schmidt and Luban, Lee and Seo, Landim, Lee and Seo, and the remaining related-work citations.
  The Bovier identity and the Halmos block algebra are re-derived in the paper and I checked
  those derivations directly, so the results do not depend on the unopened pinpoints.
- `claim-ledger.md`, `claims.json` and `evidence.json` were exercised only through the two
  gates above, not read line by line.
- Novelty was probed with two web searches only (see Section 5.4).

## 2. Cold identity

Formed from the title, abstract and Section 1 before reading proofs.

- **Question.** Ten identical Kuramoto oscillators with signed unit couplings given by the
  order-ten conference matrix have a connected, degenerate set of global minima with no energy
  barrier inside it. What does weak noise select on that set, and on what timescale and by what
  law does the system move within it? First visible: abstract, sentences one to four; Section 1,
  first two paragraphs.
- **Principal theorem.** Theorem 1.1: (1) the minimum set is thirty geodesic arcs joining six
  binary states as a doubled `K_6`; (2) the Gibbs measure converges to the uniform law on the six
  states; (3) on the timescale `eps^{-3/2}` the valley index converges in finite-dimensional
  distributions, from the stationary law or from the stationary law conditioned on one valley,
  to the symmetric random walk with rate `2g/K` per pair. First visible: page 2 to 3.
- **Decisive mechanism.** Volume, not energy. At a binary state three transverse restoring
  rates vanish, the energy is quartic in four directions, and the vertex carries Gibbs mass
  `eps^{7/2}` against `eps^4` per unit length of arc; the arcs are one-dimensional resistors of
  conductance `g eps^5`; waiting time is mass over conductance. The technical crux is a local
  Poincare inequality in a valley of fixed radius, with gap of order `eps/delta^2`, although the
  rescaled quartic measure has no spectral gap. First visible: "Key idea" paragraph and
  Figure 1(d) for the heuristic; "Strategy of proof" for the crux.
- **Intended community.** Two audiences are addressed. The title, Section 1, the order-parameter
  remarks, the physical units and the simulation speak to nonlinear dynamics and statistical
  physics of coupled oscillators. Sections 7 and 8 and Appendix A are written for probabilists
  and analysts working on metastability of reversible diffusions. The first four pages are
  accessible to both.
- **Scope.** One explicit system (order ten), one toy example (the cube potential), and a general
  theorem for straight-arc graphs on a flat torus with quartic junctions of a common soft
  dimension `d > 2`. Reversible perturbations `eps V` are included. First visible: abstract
  (general statement), "Scope" paragraph page 4, Theorem 8.1.
- **Evidence boundaries stated by the paper.** Convergence is in `L^2` of the Gibbs measure and
  for finite-dimensional distributions; no path-space statement, no deterministic start, no
  lower bound on the spectral gap; local minima off the network are not excluded; the order-six
  census uses three trusted executions of one SymPy program; the Lean companion formalizes
  Theorem 2.1 and algebraic fragments only; the simulation and the numerical value of `K` are
  illustrative. First visible: "Scope" and "Verification" paragraphs on page 4; restated in
  Section 7 (after Theorem 7.2), Section 10, the first paragraph of the proof of Theorem B.1,
  and Appendix C.

The identity is recoverable from the first three pages without the proofs, and nothing I read
later contradicted it.

## 3. Summary and contribution

The paper studies the overdamped Langevin dynamics of the Kuramoto energy
`E = -(1/2) z^* C z` for the order-ten conference matrix at noise `eps`.

1. Algebra (Sections 2 to 4). The ground states are the unit-modulus vectors of the `+3`
   eigenspace; a short argument classifies them as fifteen quadrature circles through six binary
   eigenvectors. The Hessian along an arc is diagonalized by a two-block reduction, giving
   normal eigenvalues `6, 6, lambda^+(tau), lambda^-(tau)` (the last two triple) with
   `lambda^- ~ (4/3) sin^2(2 tau)` at the ends. At a vertex the effective soft energy is the
   explicit `S_5`-invariant quartic `Q = (13 p_2^2 - 20 p_4)/8`, vanishing exactly on five lines.
2. Statics (Section 4). A uniform comparison `U_eff = q (1 + O(|x|^2))` justifies the singular
   Laplace integral: `Z ~ 6 K eps^{7/2}`, concentration on the six vertices, `U/eps` converging
   to a Gamma law.
3. Capacity and hitting time (Sections 5 and 6). A two-sided limit of the Dirichlet capacity
   between vertex neighbourhoods at scale `eps^5`, with explicit arc conductance
   `g = sqrt(30) pi^4 / 96`, and, through the capacitary identity, a mean hitting time
   `K/(10 g) eps^{-3/2}` from the equilibrium boundary law.
4. Dynamics (Sections 7 and 8, Appendix A). A local Poincare inequality on a sheared cylinder
   around a quartic junction (fibre Bakry-Emery, core, polar horns with a Muckenhoupt-Hardy
   inequality, off-horn exterior), then resolvent convergence in `L^2(mu_eps)` to the six-state
   chain, semigroup convergence, and finite-dimensional distributions. All of this is proved for
   a general class ("quartic junction graphs") and specialized to order ten by a hypothesis
   check.
5. Contrast (Section 9, Appendix B). For the order-six conference matrix an exact census of
   critical points (a degree count in `P^5 x P^5`) and Michel's theorem on the Witten Laplacian
   give twenty low eigenvalues equal to an Eyring-Kramers rate times the Laplacian spectrum of
   the dodecahedron.

The new mathematics, as I read it, is the junction analysis: the uniform Poincare constant
`delta^2/eps` on a fixed-radius valley whose rescaled limit has no gap, and the device that
removes the non-vanishing `delta^{d/2}` trace error by comparing two radii (Step 11). The
order-ten identities supply a natural, fully explicit instance.

## 4. Significance and scope

- The result is a rigorous instance of entropic (barrierless) metastability in which the wells
  and bottlenecks are not prescribed geometrically but emerge from one fixed smooth, real
  analytic potential as the noise vanishes. I know of no earlier result of this type for quartic
  junctions; two short searches found none (Section 5.4). The closest cited works (Hsu on narrow
  tubes; sticky-sphere rates; dumbbell domains; Wang and Zhu on singular wells behind a
  nondegenerate saddle) are described accurately and the differences drawn are real.
- The limits of scope are stated in the paper and are material: weak (`L^2`, finite-dimensional)
  convergence only; starts from the stationary law or its restriction to a valley; a one-sided
  spectral bound; a single nontrivial instance of the general theorem beyond the toy cube, with
  the next Paley case shown to fall outside the hypotheses. The general theorem assumes a flat
  torus, straight arcs and a common `d`, which is exactly what the proof uses.
- For the oscillator community the interest is a solvable frustrated network in which the
  standard order parameter is blind to the dynamics and the switching law is explicit. For the
  metastability community it is a clean test case for resolvent methods without a spectral gap
  in the rescaled well.
- The order-six section is a counterpoint, not a second main result; its proof is an application
  of Michel's theorem to an exact census. It is correctly presented as independent of the rest.

## 5. Correctness

Categories: **V** verified by me (read line by line and found complete, with any arithmetic
redone); **L** checked locally (numerical or script confirmation by me, not a proof);
**I** imported; **C** certificate or trusted computation; **N** not assessed.

### 5.1 Order ten: algebra and statics

- **Conventions, (3) and (7).** V. `P_+ = B B^T / 12` and `C = B B^T/2 - 3I` follow
  from the overlap counts; L by script. The quotient is a flat nine-torus and the noise projects
  to it. Order parameter `2/5` and overlaps `1, 1/5`: V.
- **Theorem 2.1 (ground-state graph).** V for the manuscript proof: the one-direction case via
  `(u+v)(v+w)(w+u) = 0`, the two-direction case via the mixed second difference and the centred
  rectangle, the apex constraint, and the intersection claim from the single linear relation
  `sum s_i = 0`. Lean: I read the terminal statement, an equivalence between `E = -15` and "a
  unit multiple of a binary vector or of an open-arc point"; with the companion terminals named
  in the README (distinctness of arc points, uniqueness, intersections) this matches the
  theorem under the two conventions the paper states. Build and axiom audit: N.
- **Theorem 3.1 (restoring rates).** V. The switched Hessian is `3I - W(cos 2 tau)`, the pairing
  `u -> R^T u / sqrt 8` gives `+- sqrt(1 + 8 cos^2 2 tau)`, and the trace argument fixes the
  multiplicities of `0` and `6`. L by script on three arcs. The sentence extending the argument
  to "any conference matrix and any two binary eigenvectors" is a pointer to the companion paper
  and was not assessed (N); nothing later depends on it. Halmos: I; only the elementary block
  algebra is used and it is proved in place.
- **Arc speed, length, (9).** V: `v^2 = 48/5`, `sqrt(det H_perp) = 96 sqrt 2 sin^3(2 tau)`.
- **Quartic (10) and its zero set.** V: I recomputed `3 ||P_- b||^2 = Q(u)` and the
  mixed-difference argument; `y(x) = O(|x|^3)` follows from evenness. L by script. The value
  `100 I` of the normal Hessian: C (bundle and Lean fragment); consistent with the match
  `(5/9) s^2` to Theorem 3.1, which I checked.
- **Lemma 4.1 (uniform comparison).** V. The key points (remainder and its gradient vanish on
  the five lines; the segment from the nearest point stays in the ball) are correct.
- **`K`, (12), (13).** V for finiteness and the polar form; L: my estimate `122.86 +- 0.03`
  agrees with the stated range.
- **Theorem 4.2 (selection, local law, Gamma law).** V. The Laplace-transform identity
  `Z_{eps/(1+t)}/Z_eps` gives the Gamma law directly; the heat-capacity remark follows from
  convergence of exponential moments.
- **(16) arc mass.** V.

### 5.2 Capacity, hitting time, Poincare inequality, Markov limit

- **Theorem A.11 (general capacity limit) and Theorem 5.1.** V. Upper bound: the test function is
  well defined, Lipschitz and admissible, and off the tubes and plateau neighbourhoods the
  energy is bounded below. Lower bound: Lemma A.10 (tube limits) plus (P2) and Cauchy-Schwarz.
  `g = sqrt(30) pi^4/96`: V by hand.
- **Theorem 6.1 (first passage).** V. The identity `int u de = D(h,u) = int h e^{-U/eps - V}`
  is a two-line consequence of the weak equation for `u` and the definition of `e_{A,B}`; I
  checked it without the cited pinpoint (Bovier Eq. (2.27): N as a pinpoint, I as attribution).
- **Spectral upper bound (22).** V (min-max on the six-dimensional space of harmonic
  extensions).
- **Lemmas A.1 to A.7 and Theorem 7.1 (local Poincare).** V. I checked each constant chain: the
  Neumann Bakry-Emery argument and its boundary term; cap geometry (i) to (v); cap measures;
  the fibre reduction and its covariance formula; the core by Holley-Stroock; the horn by
  Muckenhoupt with `B_H <= kappa delta^2/(d(d-2))`; the exterior ODE inequalities and the
  anchor-averaging step; the gluing through collars. The three uses of `eps <= c_0 delta^4`
  are as stated, and the constants are independent of `delta`.
- **Lemmas A.8 (cylinders), A.9 (slices), A.10 (tubes), A.12 (trace), A.13 (profile).** V. In
  A.12 the comparison of the curved slab `H_J` with the straight slab is correct, including the
  `eps R^2/delta` slab error and the tail bound `b_delta(R)`.
- **Theorem 8.1 (general principle), Steps 1 to 14.** V. Steps 1 to 5 use only Theorem A.11 and
  Lemma A.10; Theorem 7.1 and Lemma A.8 use only the hypotheses and Steps 1 to 4; Steps 6 to 14
  use everything. I traced this order and found no circularity, although the written order of
  Appendix A and the `\uses` annotations do not display it (finding R8-2). Step 10 gives
  `|a^{(delta)} - a^delta| <= C delta^{d/2}` with `C` independent of `delta` because
  `Lambda_D` is; Step 11's two-radius comparison is valid; Step 12 (Weierstrass in the
  resolvent variable) and Steps 13 and 14 are routine and correct.
- **Lemma 8.2 (order ten satisfies the hypotheses).** V.
- **Theorem 7.2 and Theorem 1.1.** V as consequences. Rates `2g/K`, eigenvalue `-12g/K`,
  autocorrelation formula: V.
- **Proposition A.14 (cube).** V: `m_i = Gamma(1/4)^3/2`, `g_e = 2`, the chain and its spectrum.
- **Kuwae-Shioya paragraph.** N against the source; the paper's own proof does not use it.
- **Simulation paragraph.** Illustrative. The disjointness bound `sum m_j^2 = (60 - 4E)/100`,
  `tau_0`, and `c` are V. The observed ratio to `eps^{1/2}` sits a few percent below `c` at all
  six noise levels; this is the size of the first correction (the outside fraction itself), so
  I see no conflict with (16).

### 5.3 Order six

- **Boundary classification, properness, degree count.** V: the support argument excludes all
  splits except `(2,2)`; the ample-divisor argument excludes positive-dimensional components;
  ten `(1,1)` divisors give degree `binom(10,5)`. The local length-two claim from rank nine plus
  a nonzero quadratic obstruction is a correct argument.
- **Inputs to the count.** C, single implementation: Jacobian ranks and obstructions at the
  boundary points; orbit sizes and distinctness in `Q(i)[x]/(f)`; Hessian characteristic
  polynomials. The paper states this. The irreducibility argument for `f` over `Q(i)` is V. L:
  my floating-point Newton census reproduces the real critical points, energies and indices
  exactly as stated, and the Euler characteristic and the Morse inequalities are consistent.
- **Invariant torus and saddle connections.** V for the trapping argument given the census; the
  identity for `E + 6`, invariance and the saddle data are L by script; `G(10,2)` isomorphism: C
  with independent replay (replay run by me).
- **Proposition 9.1 via Michel.** I, checked against the source at statement level. The
  conjugation to the Witten Laplacian and the factor bookkeeping (`phi = E/2`, `h = eps`,
  cancellation of the dimensional factors) are V. The labelling matches Michel's definitions:
  all saddles separating, one saddle value, nineteen non-root minima of type II in one class
  with `p(alpha) = 1`, root included in the augmented set. Theorem 7.1 there gives singular
  values `h^{1/2} zeta e^{-S/h}` with `zeta` a classical symbol whose leading terms are the
  nonzero singular values of `Upsilon`; Theorems 5.8 and 2.8 give the eigenvalues up to
  `1 + O(e^{-c/h})`. The stated relative error `O(eps)` therefore follows, and the count of
  twenty eigenvalues in `[0, eps_0]` is Michel's localization statement divided by `h`.
  Michel's own Figure 1.1 example is this situation (one saddle value, all minima global).

### 5.4 Novelty comparisons

- Hsu: Theorem 1.2 does assume a vertex of strictly smallest order; the paper's contrast (all
  junctions at one mass scale, geometry emerging from a potential) is accurate.
- Moessner and Chalker: Eq. (4.3) is the integral `v^{D-S-M-1}`; the translation
  `D = 1, S = 0, M = d - 1` and the `|sin theta|^{-1}` weight are as cited. The paper credits the
  dichotomy at `d = 2` to them and claims only the normal form, constants and dynamics. That is
  proportionate.
- Holmes-Cerfon et al.: Eqs. (28) and (29) are reciprocal integrals along one-dimensional
  manifolds summed over lines and normalized by `Z_0`; cited accurately.
- Wang and Zhu: single nondegenerate index-one gate, threshold and multiplicity in the
  prefactor; cited accurately at statement level.
- The paper makes no priority claim beyond "the only instance known" for the criterion among
  conference networks, which is a statement about the author's knowledge. My two searches
  (barrierless metastability at degenerate minimum sets; conference-matrix Kuramoto ground
  states under noise) returned nothing overlapping. This is lack of evidence of prior work from
  a shallow search, not verified novelty.
- Not assessed: the characterization of Townsend, Stillman and Strogatz (four zero eigenvalues,
  escape time of order `eps^{-1}`), the Marinari-Parisi-Ritort and Parisi-Potters attributions,
  and the Schmidt-Luban lineage.

## 6. Exposition and organization

Brief; the calibrated phase can go further.

- The first four pages do their job: a reader learns the system, the theorem, the mechanism and
  the limits before any machinery. Figure 1 is correct against the formulas (I checked the three
  phasor panels) and Figure 1(d) is labelled as a schematic.
- Sections 2 to 6 read linearly. Section 7 opens well (the no-gap example) but its last
  paragraph, on the metastability literature, is a single very long paragraph that mixes three
  purposes: singular Laplace asymptotics, resolvent and capacity methods, and Gamma-convergence
  results.
- Appendix A is rigorous and self-contained, but its written order does not follow its logical
  order (R8-2). This cost me more time than any other feature of the paper.
- Letters are reused across sections (`B`, `A`, `R`, `K`, `w`, `c`, `d`); each use is locally
  defined and I was never misled, so I list this as a preference only.

## 7. Prioritized findings

No blocking findings. No finding affects the truth of a stated theorem.

**R8-1. Six-oscillator claim is stated at process level but proved at spectral level.**
- Location: abstract, last sentence ("switch by Arrhenius activation"); Section 1, "Six
  oscillators" ("switching follows the Arrhenius law"); Section 10, first paragraph.
- Claim: six oscillators switch between minima at Arrhenius rates.
- Defect: Proposition 9.1 is a statement about the twenty low eigenvalues of the generator. No
  statement about the process (hitting times, a Markov-chain limit) is proved or imported for
  order six, whereas for order ten the paper is careful to separate these.
- Consequence: a small asymmetry in the precision of the two halves of the headline contrast.
- Severity: minor.
- Smallest remedy: replace the verb, for example "relax at Arrhenius rates, exponentially slow
  in `1/eps`", in the three places; or cite a process-level theorem for Morse potentials (the
  paper already cites Rezakhanlou and Seo) if its hypotheses are checked.

**R8-2. Appendix A is written in an order that hides its logical order.**
- Location: Appendix A, "Choice of constants" (R1), Lemma A.8, and the proof of Theorem 8.1;
  the `\uses` annotations of `thm:general`, `thm:poincare` and `lem:general-cyl`.
- Claim: the argument is not circular (stated in one sentence at "Items 3 and 4").
- Defect: Theorem 7.1 and Lemma A.8 cite "Step 1" and "Steps 2 and 3 of the proof of
  Theorem 8.1", which appear many pages later, inside the proof of the theorem whose items 3
  and 4 they serve. The annotation graph records `thm:general -> thm:poincare -> thm:general`.
  I confirmed the dependence is acyclic (Steps 1 to 5, then Theorem 7.1 and Lemma A.8, then
  Steps 6 to 14), but a reader must reconstruct that.
- Consequence: the hardest part of the paper to referee; a machine-readable dependency graph
  that contains a cycle.
- Severity: minor.
- Smallest remedy: move Steps 1 to 5 (the proof of items 1 and 2) to the front of Appendix A as
  a lemma on local structure and static asymptotics, after Theorem A.11 and Lemma A.10, and let
  Theorem 7.1, (R1) and Lemma A.8 cite that lemma. The non-circularity sentence then becomes
  unnecessary and the `\uses` graph becomes acyclic.

**R8-3. Lemma A.12 (trace matching) omits hypotheses its proof uses.**
- Location: statement of Lemma A.12 ("In the setting of Lemma A.10").
- Defect: Lemma A.10 allows `delta` up to `delta_1`, but the proof of A.12 uses the slice
  averages and the Holder bound of Lemma A.9, which require `delta <= delta_0` and
  `eps_n <= c_0 delta^4`.
- Consequence: none for the paper, since the only use (Step 9) satisfies both.
- Severity: minor.
- Smallest remedy: add "with `delta` in `(0, delta_0]` and `eps_n <= c_0 delta^4`" to the
  statement.

**R8-4. "Valley" is used for two different sets around Theorem 6.1.**
- Location: Section 1, sentence after the proof of Theorem 1.1 ("the mean time the diffusion
  itself takes to reach another valley"); Section 7, simulation paragraph ("no theorem of this
  paper concerns residence times").
- Defect: "valley" was defined two paragraphs earlier as the sheared cylinder; Theorem 6.1 is
  stated for metric balls. The two sentences also sit awkwardly together, since Theorem 6.1 is
  a theorem about a mean transition time.
- Consequence: a reader may think Theorem 6.1 concerns the same sets as item 3 of Theorem 1.1.
- Severity: minor.
- Smallest remedy: in Section 1 write "to reach a ball around another binary state"; in
  Section 7 write "no theorem of this paper concerns residence times in the overlap sets".

**R8-5. Three stale cross-references in the text and companion files.**
- `lean/README.md`: "lists all ten labelled theorem-like environments" beside a coverage line
  reporting a larger claim inventory.
- `verification/README.md`: states that the application of Michel's theorem "sits outside a
  theorem environment"; it is now Proposition 9.1 with its own `\imports`.
- Appendix A, first paragraph: "the edge rate `kappa` of Section 9"; that symbol is typeset as
  `varkappa` there.
- Severity: minor. Remedy: correct each phrase.

**R8-6. The first figure cited is the last figure printed.**
- Location: Section 1, second paragraph cites the landscape figure, which is Figure 4 on
  page 20.
- Consequence: the reader of the introduction is sent to Section 9 for a picture of the object
  being introduced; figure numbers are out of citation order.
- Severity: minor.
- Smallest remedy: cite Figure 1 at that point, or move the landscape figure to Section 1.

**R8-7. Trust boundary of the order-six census.**
- Location: proof of Theorem B.1, "Division of labour"; Appendix C.
- Observation: completeness of the census, and with it the Morse data used in Proposition 9.1,
  rests on three executions of a single SymPy program. The paper says so plainly. My independent
  floating-point census agrees with every real count, energy and index.
- Severity: preference.
- Remedy if desired: extend the standard-library replay to the boundary Jacobian ranks and to
  orbit distinctness, which need only rational arithmetic and arithmetic in `Q(i)[x]/(f)`.

No further findings.

## 8. Passages that work, and why

- **"Key idea" paragraph and Figure 1(d).** The exponents `4`, `7/2`, `5` and `-3/2` are each
  derived in one clause from a count of directions, so the main theorem's scaling can be
  reconstructed from memory.
- **The arithmetic remark on order six** (`s^T C s = n l` forces `l` to be an integer). One line
  explains why the contrast case cannot have binary junctions.
- **Opening of Section 7.** The explicit test function showing zero spectral gap for
  `e^{-q} dX` tells the reader exactly what the local Poincare inequality must overcome and why
  truncation at fixed `delta` helps.
- **The paragraph after Theorem 7.2** names the one error that does not vanish with `eps` (the
  `delta^{d/2}` trace mismatch) and how it is removed. This is the right thing to tell a reader
  before a twenty-page appendix.
- **"The proof uses the constraint `eps <= c_0 delta^4` in exactly three places."** An audit
  sentence of this kind makes the constants checkable.
- **"Division of labour" in the proof of Theorem B.1** and the matching sentences of Appendix C
  state which inputs are proved, which are certified with a replay, and which are single trusted
  executions.
- **The paragraph distinguishing the conductances of Theorems 6.1 and 7.2** pre-empts a natural
  confusion between truncated and full arcs.
- **Lemma A.1 with its proof recalled.** The boundary term is the only place convexity enters,
  and the lemma is applied on spherical caps where a reader might otherwise doubt it.

## 9. Recommendation

**Minor revision.**

Reasons. I read every proof in the chain leading to Theorem 1.1 and Theorem 8.1 and found each
step complete; the explicit constants were recomputed by hand or confirmed numerically; the one
imported theorem that carries real weight (Michel) was checked against its source and supports
the stated error term; the novelty comparisons I could check are accurate and proportionate; and
the paper states its own limits (weak convergence, starting laws, one-sided spectral bound,
trusted computations) in the places where a reader needs them. The findings are a wording
adjustment for the order-six claim (R8-1), a reordering that would make Appendix A's logic
visible (R8-2), a missing hypothesis in one lemma statement (R8-3), and small consistency
repairs (R8-4 to R8-6). None requires new mathematics.

Items a later reader should know I did not do: build the Lean package, re-run the SymPy
generators or the simulation, or open the uncached sources listed in Section 1.
