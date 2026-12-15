# Sharp Product Bounds under Limited Independence and a Distance-Five Threshold for Quantum Codes

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25213743-blue.svg)](https://doi.org/10.5281/zenodo.25213743) · Originally published 2026-12-14 ([10.5281/zenodo.25213744](https://doi.org/10.5281/zenodo.25213744))

Tavis Rudd · December 2026

[Working note (PDF)](https://tavisrudd.github.io/limited-independence-leakage/main.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf) · [TeX source](main.tex)

How many coordinates must be independent to control the expectation of a product? We prove that for $k$-wise independent complex variables in the unit disk, the optimal power of the total variance in the factorization error is $\lfloor k/2\rfloor$. Matching examples on the unit circle give the sharp dependence on the variance and the independence order up to absolute constants inside the power. The proof bounds the cost of reaching a given number of active coordinates and returning to the constants. Its operator form gives a threshold for pure quantum codes. At distance five and above, every continuous path of product unitaries between projectively distinct exact physical gates reaches a common time when the probability of remaining in the code is exponentially small in the distance for every input. At distance four, a product path can implement a logical Pauli with arbitrarily little leakage on every input throughout.

## Visual companion

Why does distance five force leakage? [This six-plate guide to the working note](https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf) follows a product of local gates back to a question about limited independence. The same count of sites explains why the error becomes quadratic at distance five. At distance four, two carefully chosen distributions let a logical sign change cost arbitrarily little leakage.

[![Cover. Pairing the four uniform sites of a pure distance-five code gives a quadratic error bound, one power higher than at distance four.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="128" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="128" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="128" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="128" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="128" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="128" alt="Go to proof plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Projecting back onto the code measures survival. On a distance-seven example the minimum is one in 64 for every input.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Two functions supported on two sites each have an inner product determined by at most four sites, also after quantum encoding.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. The forward and adjoint evolutions meet at level two. Integrating their product gives one twelfth times the fourth power of the standard deviation.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Symmetric changes to the binomial law of eight signs preserve moments through degree five. The general estimate pairs consecutive independence orders.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. At distance five the convex upper bound on the survival amplitude dips below one. Every continuous product path to a nonscalar exact gate from the identity crosses this region.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Two sign sums lie in opposite residue classes modulo a multiple of four. The endpoint phases are i and minus i, yet leakage can stay arbitrarily small for a family of pure distance-four codes.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/limited-independence-leakage/visual_proof/guide.pdf#page=7)

</details>

## Reading the proof

- [The product estimate](support.tex) explains why each gain of one variance power takes two more independent coordinates.
- [Sharpness](lower.tex) constructs dependent signs with the required low moments and transfers the example to a quantum subspace.
- [The threshold](threshold.tex) shows what changes between distances four and five. Survival means passing a test of the original code, with no intermediate recovery.
- [Approximate independence](approximate.tex) gives a finite-alphabet error bound.

## Related work

[Robust Local-Unitary Rigidity of Stabilizer AME States](https://github.com/tavisrudd/ame-lu) studies average leakage for encoders from absolutely maximally entangled states. [Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes](https://github.com/tavisrudd/transversal-survival) allows degeneracy under bounds on the checks and requires distinct logical actions.

## Build

With Nix flakes enabled, run `make check` to rebuild and compare the PDF byte for byte.

Use `make visual` to rebuild the guide in isolation and compare the PDF and all seven page images byte for byte. Run `make visual-update` to regenerate them.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Sharp Product Bounds under Limited Independence and a Distance-Five Threshold for Quantum Codes*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
