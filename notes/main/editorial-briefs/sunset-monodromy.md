# Editorial brief for `sunset-monodromy`

**Private · Proposed · 2026-12-12 · Owner Tavis Rudd.** Source revision
`0559bfc789b1160c398c76ac9fae81d921ab07cf` for both manuscripts and the
congruence inputs under `papers/sunset-monodromy/`.

## Mathematical identity

**Object and question.** Fix the positive masses of the two-dimensional sunset
with unit propagator powers and $n\ge3$ edges ($n-1$ loops). Which integral
isometries of the closed period lattice come from loops in squared momentum $s$?

**Principal contribution and quantifier boundary.** In `sunset-monodromy.tex`,
`th:main` gives finite index for distinct subset sums. `th:ext` gives the wider
sufficient condition. Group equal masses of value $a_j$ and multiplicity
$n_j$. A partition is compatible when each part separately cancels every
relation $\sum b_j a_j=0$ with integer $|b_j|\le n_j$, as in `eq:rel`.
Odd $n$ needs at least two parts. Even $n$ needs two parts with one edge
each (`th:two`). At every positive list, `th:all` gives the full **complex**
Zariski closure (symplectic for odd $n$, orthogonal for even $n$) and
irreducibility on every connected finite cover. Outside the sufficient
conditions, the finite-index versus thinness question is open here.

**Decisive idea and bottleneck.** Windings label vanishing spheres whose
intersections are explicit. A compatible partition keeps the threshold
relations intact while varying the masses, so the corresponding conjugates of
the first threshold operator lie in the fixed-momentum image. Make this
transport visible before invoking arithmeticity. The reader should remember
how a calculation with movable masses supplies generators on a single pencil.

**Proof spine.** Identify the rational period summand using the compact
resolution and cyclic closed period → use the first threshold to determine the
complex group → pair the real sphere with the primitive crossing torus at
infinity and compute the winding Gram form → transport admissible conjugates
back to the fixed-mass pencil → exhibit the transvections or opposite
orthogonal unipotents that give finite index.

**Supporting and separate results.** `th:all` also gives the Hodge numbers and
the sole nonzero Smith invariant $n!$ of $(U-1)^{n-2}$ on both lattices.
`th:pair` gives the full-rank translate lattice and its signed Euler pairing
for all positive lists. Its closed-form saturation index has the narrower
scope of odd $n$ with pairwise distinct masses. Exact membership belongs to
the second note, `sunset-congruence.tex` with `general.tex` (`th:general`,
`independence-of-primes-and-a-discrete-consequence`, and
`the-rank-two-endpoint`), and assumes odd $n\ge3$ with distinct subset sums.
`five.tex` (`th:five`) gives
least ambient level 48 and index $(3^{12}-1)2^{56}|\mathrm{Sp}_{12}(\mathbb F_2)|$
for five such edges. The translate index 192, winding quotient order 24, and
discriminant action order 6 measure different objects. A formula for the least
ambient level in all larger odd ranks and membership with collisions remain
open here. Affine monodromy of the uncut chain and algorithms lie outside scope.

## Intended readers

- **Primary.** Arithmetic geometers working on integral monodromy of period
  families. They want the image for a specified base and integral lattice.
  Assume Picard–Lefschetz theory, polarized variations, and algebraic groups.
  An arithmetic or algebraic geometry journal is a plausible class. Confidence
  is moderate and venue-specific fit is open.
- **Vocabulary and bridge.** Introduce sunset (banana) once for Feynman-period
  readers. Identify the angular resolvent $G$ once as a closed residue period.
  Use $T$, $\Lambda=H_{n-2}(X_s,\mathbb Z)/\text{torsion}$, and
  $\Lambda_T=\Lambda\cap T$ in the manuscript's notation. State complex
  orientation and the order of tangent frames for the pairing, and define
  $U$ by positive winding in $t=1/s$. Keep individual mass turns distinct
  from momentum monodromy. Subordinate Bessel background and group-order tables.
- **Calibration (targeted excerpts).** Singh and Venkataramana (2013),
  Theorem 1.2, explicitly separate Zariski density from the three-transvection
  and unipotent-radical hypotheses. Use that sequence in the odd proof.
  [Arithmeticity of Certain Symplectic Hypergeometric Groups](https://arxiv.org/pdf/1208.6460v2)
- Goto (2017), §5, especially Theorem 5.2, names the individual coordinate
  loops and the discriminant meridian before using them as generators. In the
  congruence note give the ray transport and the winding count before passing
  to the representation. [The Monodromy Representation of Lauricella’s Hypergeometric Function F_C](https://arxiv.org/pdf/1403.1654v4#page=8)
- Candelas, de la Ossa, Kuusela and McGovern (2023), §§6.1–6.2, move from
  integral coordinate monodromy to monodromy on specified lines. State the
  one-parameter restriction and which lattice carries the action before
  displaying matrices. [Mirror Symmetry for Five-Parameter Hulek–Verrill Manifolds](https://arxiv.org/pdf/2111.02440v3#page=61)
- **Open calibration.** No journal benchmark for how much of the semistable
  model or the local congruence calculation belongs in the body. Confirm venue
  class and whether the two notes should remain separate for submission.

## Placement and voice

- **Title, abstract, opening.** Lead with integral monodromy and the fixed
  momentum line. State finite index with its condition, then give the
  intersection-pairing mechanism and the all-positive complex result. Keep the
  five-edge lists $(1,2,4,8,16)$ and $(1,2,3,10,20)$ together. The pair
  shows exactly where the arithmetic criterion and membership test diverge.
- **Proof and supporting material.** Follow `sec:group`, `sec:limit` and
  `sec:top` through primitivity, then `sec:mellin`, `sec:ring`, `sec:transfer`
  and the two parity arguments. Expand `lem:transport` and the even
  two-singleton step, including the input to `lem:enlarge`. In the second note,
  explain both inclusions in
  `general.tex` §2 and the move from the translate lattice to full homology in
  `five.tex` before the local calculations. Leave discriminant comparisons in
  Part III and build reproduction with the guides and README.
- **Protected passages and voice.** Preserve the threshold question at the
  start of the first note and the three measurements at the start of the
  second. They tell the reader what to track. Preserve verbatim the author
  lines, both TeX disclosures, their README copy, and citation and license
  blocks. Use verbs with mathematical objects as subjects (spheres shrink,
  loops transport, pairings determine). Keep the local matrix calculations
  and repeated descriptions of the three measurements out of the opening.

## Gate

- **Recorded feedback.** `notes/main/2026-12-12-sunset-a-review.md` records
  the earlier snapshot and its partial analytic and even-orthogonal coverage.
  The later referee at `2f78ed57e353` inferred the fixed-pencil discrete image
  as central, in agreement with this brief. The recorded comparison
  favored retaining the modulo-48 preview and chamber explanation.
  See `notes/C1463/2026-12-12-sunset-monodromy-v0.1.0.md`, editorial checks 5–8.
- **Author decision and evidence.** C1463 records the separate closed working
  notes scope through the five-edge level. The proposed audience hierarchy and
  venue class await author approval. The semantic locators above reconcile
  the proved claims with the pinned `sunset-order` v0.2.0 inputs, specifically
  `th:main`, `prop:resolution` and `sec:all`. Picard–Lefschetz, arithmeticity
  criteria and the congruence subgroup theorem are imported. The manuscript
  proofs and explicit local calculations carry the claims. The recorded build
  replay establishes artifact reproduction. This brief used source inspection
  and existing review records.
- **Next review trigger.** A venue decision or a material change to the scope
  or dependency chain. A venue pass should test whether a reader can recover
  the fixed-ray generator proof, the even-orthogonal input and the ambient
  level calculation from the exact proposed submission.
