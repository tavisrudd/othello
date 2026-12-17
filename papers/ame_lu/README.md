# Robust Local-Unitary Rigidity of Stabilizer AME States

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21681856-blue.svg)](https://doi.org/10.5281/zenodo.21681856) · Originally published 2026-07-29 ([10.5281/zenodo.21681857](https://doi.org/10.5281/zenodo.21681857))

## Read the paper

[**Open the paper (PDF) →**](https://tavisrudd.github.io/ame-lu/ame-lu.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf) · [Browse the plates](#visual-companion)

Tavis Rudd · December 2026

Can two inequivalent stabilizer perfect tensors become arbitrarily close
under independent changes of local basis? We prove a gap independent of
both the number of parties and the local dimension. Let ψ, φ be additive
stabilizer AME(2m,q) states with m ≥ 2 and q a prime power. If a product
unitary takes ψ within vector distance ε ≤ 1/4 of the ray of φ, a
product Clifford takes it there exactly. After adjusting local phases,
the squared normalized Hilbert–Schmidt errors sum to at most 4ε²/3. The
proof recovers local Weyl axes from paired stabilizer supports and their
phases from balanced cuts.

For encoders with these Choi states, small average leakage controls the
conversion error on every input. Now fix any encoder with an AME(2m,q)
Choi state, even a nonstabilizer state. Every continuous path of product
unitaries between two code-preserving gates distinct up to phase incurs
average leakage of at least 1/4 somewhere. The guaranteed peak
approaches one exponentially in m.

## Visual companion

**Exact Clifford conversions between stabilizer AME states** Two settings of a transversal gate pass
the same average leakage test. Can you tune one into the other without
leaving the code with high probability? [The six plates](https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf)
start with four qutrits and show how a matching forces a choice of local
basis. The final plate explains what a calibration can certify for
stabilizer AME encoders and why it still matters which gate you intended.

[![Cover. Two modular linear forms on a three by three grid have just one square with first value zero and second value one.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="128" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="128" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="128" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="128" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="128" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="128" alt="Go to proof plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Any two of the four qutrits determine the others. Only two sites survive the product commutator.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. A matching of probability above three quarters under independent draws must include the heaviest row and column together.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. A nonzero shift would demand more probability than a row holds. A chord rules out a large collective correction.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Squaring singular values reduces overlap. For at least five outputs the mixed terms vanish after compression to the code.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Every continuous product path between distinct exact physical rays crosses the point where the two exponential rates agree.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. For stabilizer AME encoders, two product gates of leakage at most one thirty-second can stay below one quarter along a path exactly when their physical Clifford rays agree.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/ame-lu/visual_proof/guide.pdf#page=7)

</details>

## Correcting a proposed conversion

An absolutely maximally entangled (AME) state has maximally mixed
reductions on every set containing at most half its parties. Fix the
party labels, applying any specified permutation first. Write ε for
the distance from Uψ to the ray of φ. For one-party unitaries write δ
for normalized Hilbert–Schmidt distance minimized over phase.

| Question | Guarantee |
|---|---|
| Does an exact conversion exist? | At ε ≤ 1/4, a product Clifford K takes ψ to the ray of φ. |
| How much must the factors change? | Each δ(Uᵢ,Kᵢ) ≤ ε and their squared sum is at most 4ε²/3. |
| How close can distinct Clifford orbits come? | For each inequivalent pair the minimum product-unitary error exceeds 1/4. |
| How large is the radius for logarithms of limited spectral spread? | For approximate symmetries and q ≥ 64 the exact radius is 2/√q under the budget below. |

The last question requires a decomposition up to phase

    U = K ⊗ᵢ exp(i hᵢ),      Kψ ∝ ψ,
    (sumᵢ ||hᵢ||_F²)^(1/2) ≤ π sqrt(q) ε.

Each hᵢ is traceless Hermitian with spectral spread at most π and
the Frobenius norm is unnormalized. Three eigenvalues of a single
factor can prevent its spectrum from fitting in a semicircle.

## From leakage to exact gates

For a product unitary on the physical outputs of a stabilizer AME
encoder, let ℓ be the probability of leaving the target code on the
maximally mixed encoded input. The two codes may differ. At ℓ ≤ 1/32
an exact transversal Clifford conversion exists. The worst-case
encoded-input operator error up to phase is at most π√(2ℓ/3) for
m ≥ 3 and π√(2ℓ) for m = 2. The output tests in Section 7 certify
entry without access to the reference.

Two such low-leakage gates can be joined by a continuous product path
with leakage below 1/4 exactly when their rounded physical gates agree
up to phase. If the rounded gates differ up to phase, the path reaches
at least max{1/4, 1 − (55/24)(16/25)ᵐ}. The underlying bound for exact
endpoints holds for every AME Choi state. The path uses a fixed code
with no recovery, ancillas or entangling operations.

## Why the proofs work

1. **A marginal exposes every Weyl axis.** Stabilizers supported on
   any m+1 parties project bijectively onto each retained party’s Weyl
   labels. An exact conversion must permute these axes.
2. **Two shared sites expose the approximate axes.** Comparing source
   and target stabilizers whose supports overlap on two sites forces
   dominant Weyl labels to match. A balanced cut then detects any
   remaining error in the stabilizer phases.
3. **A balanced cut bounds survival.** Maximal mixing removes the
   low-degree terms of a polynomial in the nonscalar parts of the
   local gates. The same polynomial separates exact gates and bounds
   survival at an intermediate point of a path.

The four-qutrit state

```text
ψ = (1/3) sum_{x,y in F_3} |x, y, x+y, x+2y>
```

runs through the stabilizer, transition-map, character-repair and verification
constructions. An `F_9` example explains why the additive local Clifford group
is larger than the `F_q`-linear subgroup.

## Finite structure and recognition

A half-set gives a systematic stabilizer matrix. Its invertible party blocks
define transition maps, and consistency around fundamental four-cycles gives
a complete invariant for fixed-party local-unitary equivalence.

**Input:** promised stabilizer-AME check matrices, with fixed party labels.
**Output:** inequivalence or compact symplectic witnesses. When stabilizer
phases are supplied, a linear solve supplies a Clifford–Pauli conversion.

Over a prime field, the four-entry intertwiner space turns the determinant
condition into one quadratic form. Decision is deterministic; exact witnesses
are constructed by a Las Vegas algorithm, whose randomness affects runtime
only. Using classical matrix arithmetic:

```text
O(m³ + log q) field operations from check matrices,
O(m² + log q) field operations from systematic matrices.
```

The witness bounds are expected. With `b=ceil(log_2 q)`, a sufficient bit bound
is `O(m³ b²+b³)`. Efficient nonbinary local-Clifford recognition was already
established by Bahramgiri and Beigi; the paper gives the AME reduction and
explicit growing-prime cost using classical quadratic-form methods.

For arbitrary additive prime-power dimension `q=p^e`, the general enumeration
bound remains

```text
O((me)^3 + |Sp(2e,F_p)| m² e³) operations in F_p.
```

Unknown party relabelling introduces a separate exhaustive-search factor of
at most `(2m)!`. The prime-field improvement does not replace the full
additive symplectic problem over extension fields.

The compatible symmetry group is controlled by an intrinsic endomorphism
algebra. In prime local dimension there are five possible algebra types.
Four-party states always have algebra `M_2(F_q)` and compatible symplectic
group `SL_2(q)`; six-party states always have algebra dimension at least two.
These prime-field refinements do not restrict the scope of the rigidity
results.

## Marginals, verification and conversion

- **Optimal marginal determination.** Exactly `m` appropriately chosen
  `m+1`-party marginals determine a stabilizer AME state among all density
  operators. Both the marginal size and number are minimal. Their support
  projectors give a commuting parent Hamiltonian at the smallest possible
  locality.
- **Complementary marginal tests.** Randomly test one of `2m` supports,
  each containing `m+1` parties. The optimal uniform verification gap is
  `ν=(m+1)/(2m)`, giving `1−F≤r/ν` from rejection probability `r`.
  Joint operations inside a tested subset are allowed; this is a restriction
  on total test support, not a count of laboratory measurement bases.
- **Universal extension.** The uniform gap and determination from any `m`
  tests in this complementary library hold for arbitrary AME targets. The
  exact weighted and test-count tradeoffs are proved for stabilizer targets;
  the universal weighted result is a lower bound.
- **An observable entry criterion.** For a product-unitary image of a
  stabilizer AME state tested against another such target, rejection
  probability at most ν·63/1024 guarantees defect at most 1/4. An
  all-pass record on independent copies gives a sufficient count of
  order log(1/α) for confidence 1−α. The count is uniform in m and q.
  Each test still acts jointly on m+1 parties.
- **Exact stochastic conversion.** Every successful product-Kraus branch
  between two stabilizer AME states has factors proportional to Clifford
  unitaries. Exact single-copy conversion therefore has optimal success
  probability one or zero according to local Clifford equivalence.

## Reading guide and scope

For uniform rigidity, read the introduction, support dictionary
and the transition-map and phase-correction arguments at the start of
Section 4, then Section 7. Section 6 gives a separate cleaning argument
for approximate symmetries. Section 8 derives the path bound directly
from maximal mixing and ends by combining it with uniform rounding.

The verification statements assume trusted measurements. The stochastic
conversion results are exact and single-copy; they do not cover approximate
filtering, catalysts or arbitrary tensor-network equivalence. Exact MDS–CSS
logical groups and six-point applications are treated separately.

## Proof and evidence boundary

The results have manuscript proofs, with standard inputs cited at their use.
The theorem proofs do not depend on a computation or certificate. The
companion recognition implementation has exhaustive small-field regression
tests and independent reference oracles.

The uniform transport and path theorems have manuscript proofs only.
Selected support, axis, holonomy, character, Choi and second-moment
arguments have partial Lean formalizations. The encoded norm estimate in
the cleaning argument has a conditional Lean proof given a scalar
compressed Gram matrix. Appendix D describes the limits of this coverage.
The paper supplies no end-to-end formal verification of the main results
or self-contained replay of those partial developments.

## Build and verification

From this directory:

```text
make check
make software-check
make guide-check
python3 release/verify_release.py
```

`make check` lints the sources, rebuilds the PDF and rejects TeX warnings.
The default build uses Nix to obtain XeLaTeX and latexmk; an existing TeX
installation can be selected with `make check LATEXMK=latexmk`.
`make software-check` replays the exact recognition tests and verifies their
source/output hashes. The release verifier checks the recorded public-source,
software and PDF hashes. In a
paper-only checkout it reports that the formal companion is absent; it does
not claim to have checked those recorded formal artifacts.

With Python 3, pdfLaTeX (TeX Live 2025 with STIX Two and IBM Plex Mono)
and Poppler 26.09.0 on the path, `make guide` rebuilds the guide PDF and
seven page images at 180 dpi. `make guide-check` rebuilds in a temporary
directory and compares the file set and bytes without changing the originals.

## Companion implementation

[`software/prime-recognition/`](software/prime-recognition/) contains the
reference algorithm, a JSON example using the four-qutrit state, independent
exhaustive oracles, and a reproducible test record. It accepts promised
prime-field check matrices or systematic block arrays and returns compact
symplectic frames. It does not construct dense Clifford lifts or perform the
subsequent character repair. See its README for the exact input convention,
commands, test domains and evidence boundary.

## Files

- `ame-lu.pdf` is the paper; `main.tex` is its manuscript driver.
- `sections/` contains the proofs, worked example and appendices.
- `figures/` contains the source diagrams.
- `refs.bib` contains the bibliography, including version-pinned arXiv links.
- `release/` contains the artifact manifest and its verifier.
- `.zenodo.json` contains deposit metadata.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted
with proof exploration, literature research, symbolic and finite computation,
code and formal-proof development, verification, and manuscript drafting and
revision. The author checked the resulting arguments, computations, code, and
cited sources, reviewed and edited all AI-assisted material, and assumes
responsibility for all content.

## Citation and license

The DOI link is [10.5281/zenodo.21681856](https://doi.org/10.5281/zenodo.21681856).
The current source revision may be newer than the deposited version.
The manuscript is licensed under Creative Commons Attribution 4.0
International; see [LICENSE](LICENSE).
