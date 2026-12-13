# How many bits choose a batch?

[Private visual guide (PDF)](visual_proof/allocation.pdf) · [Analytic proof](2026-12-13-proof.org) · [Worked cases](opus.org) · [Build](#build)

Two retrieved passages can come from three collections in six ways. In the displayed order, two fair bits can already determine the whole allocation. A different pair of bits leaves the choice unresolved.

## Visual companion

This [six-plate guide](visual_proof/allocation.pdf) illustrates a private proof draft on exact fixed-total sampling. It follows the conditional count through a tree, counts the coefficients requested at each level and shows why a single interval works throughout. The proof record gives the precise integer encoding, expected bit costs and limitations.

[![Cover. The dyadic interval for bits 10 lies entirely inside the allocation BC.](visual_proof/pages/page-1.png)](visual_proof/allocation.pdf)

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

[![Plate 1. The diagonal with two slots has three weights, 241, 52 and 1, summing to 294.](visual_proof/pages/page-2.png)](visual_proof/allocation.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Adding the dilated logarithm coefficients and exponentiating produces the right subtree weight 241.](visual_proof/pages/page-3.png)](visual_proof/allocation.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Six slots spread among eight sources request 14, 16 and 18 entries on successive split levels.](visual_proof/pages/page-4.png)](visual_proof/allocation.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The probability denominator cancels a factor of the current integer interval length. Every subsequent cut remains integral.](visual_proof/pages/page-5.png)](visual_proof/allocation.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The two unresolved ends of an interval give a geometric tail and expected fair-bit overhead of at most three per vector.](visual_proof/pages/page-6.png)](visual_proof/allocation.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. A directional response sums to zero. Swapping different counts forces every null direction to be constant in the nondeterministic model.](visual_proof/pages/page-7.png)](visual_proof/allocation.pdf)

</details>

## Build

Run `make check` in visual_proof for an isolated comparison of the PDF and seven 180 dpi page images. Use `make update` to regenerate them. The private guide uses the phasor-moments toolchain. Public scope and landing page are pending.
