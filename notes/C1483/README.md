# Can two singularities cancel?

[Visual guide (PDF)](visual_proof/survival.pdf) · [Manuscript (PDF)](../../papers/weighted-sphere-moments/main.pdf) · [Build](#build)

Five laboratories with relative precisions 3, 1, 1, 1 and 10 give two ways to choose a group of total precision three. Their leading arrows cancel. What remains of the singularity?

## Visual companion

This private [seven-plate guide](visual_proof/survival.pdf) follows the proof of *Survival of Singularities in Weighted Sample Skewness*. The diagrams explain the Gaussian law, the comparison of successive terms, the cost of repeated heights and the exact inverse. The paper proves independence of the Airy expansions and minimality of the equations.

[![Cover. The interval for one laboratory of precision three covers the intervals for three unit laboratories.](visual_proof/pages/page-1.png)](visual_proof/survival.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="#user-content-proof-plate-6"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="#user-content-proof-plate-7"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
</p>

<details>
<summary><strong>Show or hide all 7 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Projecting away the mean gives uniform directions. Groups of mass three sixteenths share the same two critical coordinate levels.](visual_proof/pages/page-2.png)](visual_proof/survival.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Three negative tangent signs oppose two positive and one negative. The two phase arrows cancel.](visual_proof/pages/page-3.png)](visual_proof/survival.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Restoring the mean and radius gives a cubic in each coordinate and a triangular coefficient matrix with nonzero diagonal.](visual_proof/pages/page-4.png)](visual_proof/survival.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The orbit of a wave line has three members. Allowed moves connect the occupation grid even where two cells have mass three sixteenths.](visual_proof/pages/page-5.png)](visual_proof/survival.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Unequal reciprocal sums give a delay of one. The next arrows point in the same direction with lengths in ratio 99 to 31.](visual_proof/pages/page-6.png)](visual_proof/survival.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Fourteen occupations pair to seven squared heights counted with multiplicity. The two equal entries give a double root at 100 over 39.](visual_proof/pages/page-7.png)](visual_proof/survival.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. The diagonal of ones allows triangular inversion. The sum of the weights fixes the final polynomial coefficient.](visual_proof/pages/page-8.png)](visual_proof/survival.pdf)

</details>

## Build

From this directory, run `make check` to compare the PDF and all eight page images byte for byte with a clean build. Run `make update` to regenerate them with the paper's pinned Nix tools. The public landing page is pending.
