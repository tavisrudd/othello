# Exact Compositional Transfer of Bounded Linear Recovery

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.22051903-blue.svg)](https://doi.org/10.5281/zenodo.22051903) · Originally published 2026-08-22 ([10.5281/zenodo.22051904](https://doi.org/10.5281/zenodo.22051904))

## Read the paper

[**Open the paper (PDF) →**](https://tavisrudd.github.io/compositional-recovery/compositional_recovery.pdf) · [Visual companion (PDF)](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf)

**Title:** *Exact Compositional Transfer of Bounded Linear Recovery*

We determine two exact thresholds for bounded linear recovery in concatenated
codes. The first counts the fewest helpers in a system that uses an external
coefficient. The second asks when the repair needs an external helper.
A separating functional certifies local failure by vanishing on the chosen
local columns while detecting a requested direction. Restricting the local
helpers to its kernel lets the same labelled costs answer both questions.
These costs compose associatively, and stored lifts reconstruct coefficients.

The second threshold characterizes transfer of reliability for all availability
laws and of fractional and integral support allocations for all capacities.
If every outer dual word touching the target block has weight greater than
`r+1`, all minimal repairs of size at most `r` stay local, regardless of inner
dual distance. For one locally recoverable nonzero target coordinate, tests
on two blocks determine both thresholds in every finite outer context.

For a target set `P` and helper set `J`, shortening and puncturing the inner
dual onto `J` give `K_P = short_J(I⊥) ⊆ D_P = punct_J(I⊥)`. Thus the pair depends
only on the inner code and the target/helper split, not on a generator-row
basis. The paper proves
that the `t`th relative generalized Hamming weight `M_t(D_P,K_P)` is the exact
minimum helper-union size for recovering `t` independent target combinations.
For any nonzero target-message subspace, an outer code with at least two
blocks, and a target block with nonzero coordinate projection, the exact finite
nonconfinement cost is an optimization
of prescribed-coset support costs over the complete outer functional dual. For
any outer code with at least two blocks and `d(O⊥) > r+1`, this criterion
reduces to

```text
r < M_t(D_P,K_P) + d(I⊥).
```

Below this threshold, zero-extension preserves every bounded normalized
recovery equation and its exact helper support. For outer families whose dual
distance tends to infinity, the outer-distance condition is automatic for all
sufficiently large lengths at each fixed `r`.
Across all recoverable target subspaces, nonconfinement is already detected
in dimension one: restricting a nonconfined higher-rank system to a
line cannot increase its helper support. Thus the rank-one threshold governs
whether every internally recoverable target subspace is confined at a fixed
radius.

For one target coordinate, the general theorem becomes the scalar
target-constrained coset-weight formula. It can certify transfer when ordinary
outer support distance cannot; a construction using a Singer cycle and
`[k+1,k,2]_q` inner codes gives explicit examples.

For repeated concatenation, ordinary labelled costs compose by min-sum
substitution. With free target coefficients one can fix a target lift
by linear algebra and solve a single helper problem for the residual.
A separate recursion carries the inner dual distance.

For target dimension t, unequal responses through integer helper radius r
are detected at length at most max(2,r+1) and dual dimension at most min(t,r).
Exact comparisons also need only finitely many contexts, even for the first
external minimal repair, whose cost can grow without bound. The proof
reduces large optimal repairs to one outer label direction, then repeats
each available column direction to test its cost. For every t ≥ 2 two
problems agree on both thresholds at every smaller dual dimension, even
at unbounded length. A test of dual dimension t on t+2 blocks separates
both. For t = 2 this takes just four blocks. The original leaf
boundary and target normalization stay fixed throughout.

## Visual companion

Labelled recovery costs and their exact composition. Read the [print guide](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf).

[![Cover. A missing symbol and the helper equations that can recover it.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=8"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
<a href="https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=9"><img src="visual_proof/pages/page-9.png" width="110" alt="Go to proof plate 8"></a>
</p>

<details>
<summary><strong>Show or hide all 8 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Different helper supports recover a failed symbol.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Recovery supports answer distinct availability, price and capacity questions.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. A quotient identifies coefficient choices yielding the same information.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Joint recovery pays for the union of helper coordinates.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. An F₄ example shows why unlabelled recovery costs can fail to compose.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Functional labels separate the exact cost across disjoint blocks.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Zero and nonzero outside labels give distinct ways confinement can fail.](visual_proof/pages/page-8.png)](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=8)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. A dual-distance condition transfers minimal recovery supports.](visual_proof/pages/page-9.png)](https://tavisrudd.github.io/compositional-recovery/visual_proof/guide.pdf#page=9)

</details>

## Ergodis companion

[Ergodis](https://github.com/tavisrudd/ergodis) is now a separately developed
compiler and exact solver for finite algebraic optimization. Its source and
software license are maintained in that repository; the paper does not bundle
the engine.

Ergodis makes the paper's retained information executable. Functional labels
permit exact composition through code towers, and stored lifts return repair
coefficients on the original helpers. Compressed support families and resource
alternatives permit failures, prices, and capacities to select among repairs.
The manuscript explains how these data connect to scheduling, repeated queries,
and bounds that certify optimality, and why an interface sufficient for one
numerical objective may not preserve reliability or later reweightings.

The mathematical optimizer and its enabling interfaces are in the main
algorithmic section. The short verification section states the trust boundary;
companion documentation contains the formal details, while Ergodis's benchmark
records contain the measurements. `verification/artifact-versions.json` identifies the
software sources and historical measurements by content hash. The Lean
companion has its own, narrower scope: the associated-pair exact sequence.

## Main consequences

- Minimizing simultaneous recovery cost over all target `e`-sets gives
  `d_e(C⊥) − e`.
- MDS inner codes have an exact recovery-cost staircase. When the helper
  columns span the message space, it attains the confinement ceiling at every
  recovered dimension. Equality at any one admissible dimension forces
  the MDS condition and equality throughout the hierarchy.
- Suitable outer families copy the normalized equations onto coordinate
  classes of positive density while retaining positive rate and relative
  distance.
- Target-touching outer dual distance greater than `r+1` preserves minimal
  supports, reliability under any availability law with the same local
  marginal, fractional service regions, and support-based integral allocations.
  Growing outer dual distance gives eventual transfer at every fixed radius.
- Two systems can have identical complete relative-weight hierarchies but
  different bounded repair reliabilities.
- Different ambient inner-dual realizations of the same abstract nested pair
  can have different confinement thresholds. This is not a change of generator
  basis for one fixed inner code.
- A projective-simplex family has
  `M_t = (q^m − q^(m−t))/(q−1)` and an explicit reliability law in terms of
  projective ranks.

The scalar repair model downloads one base-field symbol from each participating
helper. The paper does not make a repair-bandwidth or subpacketization claim.

[`REVIEWER_GUIDE.md`](REVIEWER_GUIDE.md) gives a short route through the
principal proof and an explicit checklist for hidden hypotheses, quantifier
changes, convention shifts, and evidence-scope claims.

## Proof and evidence scope

The manuscript contains human proofs of the complete theorem chain. The
paper-owned Lean companion in [`lean/`](lean/), built with Lean 4 against a
pinned Mathlib revision, kernel-checks the exact sequence

```text
0 → K_P → D_P → W_P → 0
```

for the associated nested code pair. Its reviewer terminals report only
`Classical.choice`, `Quot.sound`, and `propext`. The RGHW identity, exact
prescribed-coset transfer theorem, its confinement specializations,
applications, and separations are explicitly
classified as human-only in [`lean/verification/claims.json`](lean/verification/claims.json).
No coding-theory result is introduced as a Lean axiom.

Each theorem-like environment also carries a typographically empty
machine-readable annotation from [`formal-annotations.tex`](formal-annotations.tex).
The annotations mark the exact sequence as Lean-complete and mark every
stronger theorem as absent from the formal companion; they do not alter the
rendered manuscript. Detached proofs identify the statement they prove, so
their dependency annotations are checked at claim level.

The two displayed rank-one reliability polynomials are obtained from the
printed union-size table by inclusion–exclusion. Finite replay artifacts may
audit examples, but no exhaustive computation is a premise of a body theorem.

## Verification

From this directory,

```text
make check
```

performs a clean deterministic rebuild, checks the tracked PDF and metadata,
rejects TeX warnings and private-path leakage, and validates the declared
evidence scope. The standalone formal companion has its own pinned build and
axiom-audit instructions in [`lean/README.md`](lean/README.md).

## Files

- `compositional_recovery.tex` is the manuscript driver.
- `formal-annotations.tex` defines the nonprinting formal-coverage and
  dependency macros used by the manuscript.
- `sections/` contains the proofs, applications, conclusion, and verification
  statement.
- `lean/` is the paper-owned Lean 4 companion and depends on a pinned Mathlib
  revision.
- `verification/` contains release and evidence checks.
- `refs.bib` contains the bibliography.
- `.zenodo.json` contains deposit metadata.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted
with proof exploration, literature research, symbolic and finite computation,
code and formal-proof development, verification, and manuscript drafting and
revision. The author checked the resulting arguments, computations, code, and
cited sources, reviewed and edited all AI-assisted material, and assumes
responsibility for all content.

## Citation

The existing Zenodo record is
[`10.5281/zenodo.22051903`](https://doi.org/10.5281/zenodo.22051903). A new
record version must be deposited before that record can be cited as the
archive of this rewrite.

## License

This paper and its formal companion are licensed under the MIT License; see
`LICENSE`. The separate Ergodis repository carries its own software license.
