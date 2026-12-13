# A quarter of the power

[Private guide (PDF)](visual_proof/quarter.pdf) · [Proof A–G](proof.org) · [Receiver example](opus.org) · [Reflection check](reflection-check.org) · [Build](#build)

Eight paths arrive with independent uniform phases. Normalize their amplitudes to sum to one. Can a change that preserves mean power make the power density lose smoothness at exactly one quarter?

## Visual companion

The [seven plates](visual_proof/quarter.pdf) follow the power law in the private verification. At the target, reversing a subset with one quarter of the amplitude produces a critical configuration. A size constraint aligns the complex contributions. The normalized coefficient counts labelled subsets exactly, even for distinct rational weights exponentially close to equal when the path count is a multiple of four. This is a statement about exact input data. The guide makes no claim about detecting singularities from samples.

[![Cover. Reflecting the four offsets through 4.5 keeps both their sum and their square sum.](visual_proof/pages/page-1.png)](visual_proof/quarter.pdf)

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

[![Plate 1. Four matched offsets yield quarter subsets in A and the disjoint offsets in B yield none.](visual_proof/pages/page-2.png)](visual_proof/quarter.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Turning a quarter of the amplitude backwards leaves half the length and one quarter of the power.](visual_proof/pages/page-3.png)](visual_proof/quarter.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Two positive and five negative directions align all four stationary contributions in A.](visual_proof/pages/page-4.png)](visual_proof/quarter.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Two ternary digits force one tag per label and the remainder determines the selected sum.](visual_proof/pages/page-5.png)](visual_proof/quarter.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The shifted quarter target lies in the two-label band, retaining both solutions.](visual_proof/pages/page-6.png)](visual_proof/quarter.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Complementary pairs give the same six sums in both reflected lists.](visual_proof/pages/page-7.png)](visual_proof/quarter.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. The surviving diagonal coefficients give a second moment difference controlled by three nonzero pair factors.](visual_proof/pages/page-8.png)](visual_proof/quarter.pdf)

</details>

## Build

From the repository root, run `make -C notes/C1490/visual_proof check` to rebuild in isolation and compare the PDF and every page image. Replace `check` with `update` to regenerate both. The cover precedes plate 1. This draft has no approved manuscript or public landing page.
