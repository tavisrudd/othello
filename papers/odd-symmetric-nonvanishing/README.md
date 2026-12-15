# Universal Continuation of Nonvanishing for Odd Symmetric Power L-Functions

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25253629-blue.svg)](https://doi.org/10.5281/zenodo.25253629) · Originally published 2026-12-15 ([10.5281/zenodo.25253630](https://doi.org/10.5281/zenodo.25253630))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/odd-symmetric-nonvanishing/odd_symmetric_nonvanishing.pdf) · [Visual guide](https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf) · [TeX source](odd_symmetric_nonvanishing.tex) · [References](refs.bib)

We prove a simultaneous nonvanishing theorem for all odd symmetric powers of a fixed finite family of non-CM elliptic curves over ℚ. We construct one sequence of cyclic fields. Given any Dirichlet twist with nonzero central value, we can discard finitely many initial fields so that every finite-order character of the remaining compositum preserves nonvanishing. Each prime-power degree with sufficiently large underlying prime occurs infinitely often.

For a finite list of such twists we count cyclic fields of degree $p^m$ that can precede a tail common to the list but depending on the field. The loss in the logarithmic exponent of our discriminant lower bound is $O(p^{-2})$. We compute it from the symmetric powers and the orders of the twists. For a fixed character, adding a fresh prime to the level multiplies an indexed linear period by a local factor. The rank of multiplication in a finite group algebra then bounds the number of nonzero character evaluations.

## Visual companion

Can we choose the fields before we know which central value to preserve? The [seven-plate guide](https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf) follows two twists through a single row of the construction. The last three plates show how the first surviving term of a period helps count possible first fields, and why the starting index matters.

[![Cover. Four nonzero central values have different starting fields. All four rows work from the fifth field on.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=8"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
</p>

<details>
<summary><strong>Show or hide all 7 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Two active coordinates give a mixed twist that separate tests would miss.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Odd powers of a root of order four occupy the two positions that avoid one, even after a sign change.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Projection and evaluation have identical weights after reduction, preserving a nonzero element for Fourier inversion.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Each old twist fills a row of five products. A ramified prime splits in every other field.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. After omitting the trivial character, three nonzero diagonal entries certify three choices in the example.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Multiplication by the square of the variable retains five of seven basis directions in the free model.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. The lower bound with a moving tail exceeds the fixed-tail upper bound for large primes and small positive epsilon.](visual_proof/pages/page-8.png)](https://tavisrudd.github.io/odd-symmetric-nonvanishing/visual_proof/odd_guide.pdf#page=8)

</details>

## Which fields can be used together?

The sequence is chosen before the powers and twists. The number of fields to discard can depend on the starting value. For a finite list, take the largest of the required indices. The trivial character explains why the argument needs each starting value to be nonzero.

For each sufficiently large prime $p$ depending on the list and each $m\ge 1$, put $Y=X^{1/(p^{m-1}(p-1))}$. Among cyclic fields of degree $p^m$ unramified at $p$ with absolute discriminant at most $X$, at least a constant times $Y/(\log Y)^{\Delta_p}$ work with a suitable tail, where $0\le\Delta_p=O(p^{-2})$. Every product of a character of the field and a character of that tail preserves the listed nonzeros. Each prime ramifying on one side splits completely on the other.

For a single elliptic curve with nonzero central value, taking the first power and the trivial starting twist gives $\Delta_p=2/(p^2-1)$. Whether a positive proportion works for fixed $p$ remains open.

Fixing the tail in advance gives a smaller upper bound even if one asks only that the compositum have cyclic decomposition groups. The obstruction comes from local splitting.

## Checking the PDFs

With GNU Make and Nix flakes enabled, run `make release-check` from this directory. This compares both PDFs and the eight guide images byte for byte with a clean build using the pinned toolchain. Use `make check-guide` to check only the guide or `make guide` to regenerate it and its images. The mathematical argument uses no numerical certificates.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and Anthropic Claude. Under the author's direction, the systems assisted with proof exploration, literature research, exact computation, verification, and manuscript drafting and revision. The author checked the resulting arguments, computations, code, and cited sources, reviewed and edited all AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Universal Continuation of Nonvanishing for Odd Symmetric Power L-Functions*, December 2026.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
