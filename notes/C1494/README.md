# Which token can you delete?

[Private guide (PDF)](visual_proof/eviction.pdf) · [Proof](2026-12-13-seven.org) · [General support theorem](2026-12-13-support.org) · [Examples for Opus](opus.org) · [Build](#build)

A weighted attention head has seen six tokens. You know the three possible endings. Can you throw away even one token before learning which ending arrives?

## Visual companion

The [seven plates](visual_proof/eviction.pdf) prove the exact answer for a fixed synthetic head. A summary uses one nonnegative reweighting of retained tokens for all queries between −log 2 and log 2. At Euclidean tolerance 1/240 the answer needs five tokens. Irreversible deletion can force you to hold six. The last plate explains why matching the output of a prefix can fail after one more arrival.

[![Cover. Deleting the negative key in row two lets a late value with zero third coordinate defeat the summary.](visual_proof/pages/page-1.png)](visual_proof/eviction.pdf)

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

[![Plate 1. Six tokens form three pairs of opposite keys. The two endpoint queries exchange the mass multipliers.](visual_proof/pages/page-2.png)](visual_proof/eviction.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. A tripled first coordinate of 19/12 forces the late weight past one half at query zero.](visual_proof/pages/page-3.png)](visual_proof/eviction.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. The numerator for a single key sign changes fourfold while the normalizer changes by less than twofold.](visual_proof/pages/page-4.png)](visual_proof/eviction.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Disjoint tests require both signs in row two and both signs across the other two rows.](visual_proof/pages/page-5.png)](visual_proof/eviction.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Two weight tables delete different rows. Both residuals vanish at the outer queries and peak at the center.](visual_proof/pages/page-6.png)](visual_proof/eviction.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Each deleted row fails on its matching ending. Uniform choice of a row succeeds with probability two thirds against each fixed ending.](visual_proof/pages/page-7.png)](visual_proof/eviction.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Five final slots can require six earlier slots. Equal averages with distinct masses separate after a common addition.](visual_proof/pages/page-8.png)](visual_proof/eviction.pdf)

</details>

## Build

Run `make check` inside visual_proof for a fresh comparison of the PDF and eight 180 dpi pages. Run `make update` to regenerate them using the pinned phasor-moments toolchain. The title and public destination remain open.
