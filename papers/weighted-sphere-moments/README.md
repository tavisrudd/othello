# Survival of Singularities in Weighted Sample Skewness

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25156703-blue.svg)](https://doi.org/10.5281/zenodo.25156703) · Originally published 2026-12-13 ([10.5281/zenodo.25156704](https://doi.org/10.5281/zenodo.25156704))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/weighted-sphere-moments/main.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf) · [TeX source](main.tex) · [Build](#build)

We prove that every critical value of the weighted cubic on a centered unit sphere is a singularity of its density. This law describes standardized skewness for independent Gaussian readings of a common mean with known relative precisions. As \(n\) varies, two contributions at one height can cancel for any prescribed positive odd number of orders. Separating Airy oscillations on three rays gives multiplicities that determine the least differential order of the characteristic function and the least recurrence width of the even moments. The width is generically exponential. Yet for known n ≥ 3, applying the power-sum generating-series method and fast Newton-basis conversion computes the first n − 1 nonconstant even moments in quasi-linear arithmetic time, and recovers from them, in the same time bound, the monic polynomial whose roots are the normalized weights.

## Visual companion

Can two singularities cancel? The [seven-plate guide](https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf) follows the proof of *Survival of Singularities in Weighted Sample Skewness*. The diagrams explain the Gaussian law, the comparison of successive terms, the cost of repeated heights and the exact inverse. The paper proves independence of the Airy expansions and minimality of the equations.

[![Cover. The interval for one laboratory of precision three covers the intervals for three unit laboratories.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=8"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
</p>

<details>
<summary><strong>Show or hide all 7 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Projecting away the mean gives uniform directions. Groups of mass three sixteenths share the same two critical coordinate levels.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Three negative tangent signs oppose two positive and one negative. The two phase arrows cancel.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Restoring the mean and radius gives a cubic in each coordinate and a triangular coefficient matrix with nonzero diagonal.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The orbit of a wave line has three members. Allowed moves connect the occupation grid even where two cells have mass three sixteenths.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Unequal reciprocal sums give a delay of one. The next arrows point in the same direction with lengths in ratio 99 to 31.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Fourteen occupations pair to seven squared heights counted with multiplicity. The two equal entries give a double root at 100 over 39.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. The diagonal of ones allows triangular inversion. The sum of the weights fixes the final polynomial coefficient.](visual_proof/pages/page-8.png)](https://tavisrudd.github.io/weighted-sphere-moments/visual_proof/survival.pdf#page=8)

</details>

## Five laboratories

Give five laboratories relative precisions 3, 1, 1, 1 and 10. The first laboratory alone has the same precision as the three unit laboratories together. The two configurations give the same skewness height, $10/\sqrt{39}$. Their leading terms cancel. The next two contributions point the same way in ratio 99 to 31. The density has one continuous derivative there and fails to have two.

The sphere uses normalized precisions as weights and the weighted root mean square as divisor. Unequal weighting of identically distributed errors generally gives another law. The recovery algorithm assumes exact moments and returns a polynomial with the weights as roots, including multiplicities.

## Build

With Nix and flakes enabled, run `make check` to rebuild both PDFs and all eight guide images in a temporary directory and compare them byte for byte. Run `make update` to regenerate them.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Survival of Singularities in Weighted Sample Skewness*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
