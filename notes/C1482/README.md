# How many moments does a recurrence need?

[Visual guide (PDF)](visual_proof/phasor-width.pdf) · [Manuscript (PDF)](../../papers/phasor-recurrences/main.pdf) · [Build](#build)

Two signed walks finish at the same point. Would one more distinct endpoint make the recurrence longer? Try changing one length and count the roots that move.

## Visual companion

This private [seven-plate guide](visual_proof/phasor-width.pdf) follows *Minimum Recurrence Width for the Moments of a Planar Walk with Prescribed Step Lengths*. Stacked marks count choices among equal lengths. The paper supplies the analytic argument that preserves their multiplicities even when leading terms cancel.

[![Cover. Five independent steps and their vector sum determine the random distance whose moments are studied.](visual_proof/pages/page-1.png)](visual_proof/phasor-width.pdf)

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

[![Plate 1. Five different positive frequencies carry eight occupations when repeated endpoints are stacked.](visual_proof/pages/page-2.png)](visual_proof/phasor-width.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Two parity steps produce an output and a new state, bounding the width by the dimension of the image.](visual_proof/pages/page-3.png)](visual_proof/phasor-width.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Averaging separates distinct frequencies. A correction shrinking to zero places each component in the closed kernel.](visual_proof/pages/page-4.png)](visual_proof/phasor-width.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The changes in frequency single out the moves for each distinct length even when the sums coincide.](visual_proof/pages/page-5.png)](visual_proof/phasor-width.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Each shift contributes one power of the variable in the leading polynomial.](visual_proof/pages/page-6.png)](visual_proof/phasor-width.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Three independent series at one frequency force three distinct exponents and a triple root.](visual_proof/pages/page-7.png)](visual_proof/phasor-width.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Lengthening one step splits the double root without saving a shift despite cancellation in the original walk.](visual_proof/pages/page-8.png)](visual_proof/phasor-width.pdf)

</details>

## Build

From visual_proof run `make check` to compare the PDF and eight page images with an isolated build. Use `make update` to regenerate them. The public landing page is pending.
