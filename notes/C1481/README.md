# When do two batches agree?

[Visual guide (PDF)](visual_proof/agreement.pdf) · [Manuscript (PDF)](../../papers/phasor-moments/main.pdf) · [Build](#build)

Two batches can choose the same collections in different orders. Which pairs survive a phase average, and how often does each collection appear when the batches agree?

## Visual companion

This private [six-plate guide](visual_proof/agreement.pdf) to *Fast Exact Moments and Gradients for Random Phasors* follows two slots and three collections from a grid of word pairs to one polynomial for all the expected counts. The last two plates show where a modulus loses information and how to recover every length, including repeats. The paper gives the bit bounds and the proof of the lifting precision.

[![Cover. Six crosses mark agreement on counts despite reversing the order of the two draws.](visual_proof/pages/page-1.png)](visual_proof/agreement.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-2.png" width="128" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-3.png" width="128" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-4.png" width="128" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-5.png" width="128" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-6.png" width="128" alt="Go to proof plate 5"></a>
<a href="#user-content-proof-plate-6"><img src="visual_proof/pages/page-7.png" width="128" alt="Go to proof plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Independent uniform phases erase all but 15 of the 81 ordered pairs.](visual_proof/pages/page-2.png)](visual_proof/agreement.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Squaring the six class masses gives total weight 294. Marking C twice on CC gives weight 342 for C.](visual_proof/pages/page-3.png)](visual_proof/agreement.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. The logarithm adds columns with power sums 14 and 98. Exponentiation recovers the weight 294.](visual_proof/pages/page-4.png)](visual_proof/agreement.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Shifting one row of series coefficients gives the derivative at each degree. A single line gives three count means after scaling.](visual_proof/pages/page-5.png)](visual_proof/agreement.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Modulo 27 the derivative 32 wraps to 5. A staircase counts the bits in separately written reduced denominators.](visual_proof/pages/page-6.png)](visual_proof/agreement.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Equal signs in the quadratic recurrence prevent cancellation. Reversing the recovered polynomial keeps the triple unit root.](visual_proof/pages/page-7.png)](visual_proof/agreement.pdf)

</details>

## Build

From visual_proof, run `make check` to rebuild and compare the PDF and seven page images. Run `make update` to regenerate them with the manuscript’s pinned tools. A public landing page is pending.
