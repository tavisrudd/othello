# Minimax Reconstruction of Ordered Families in Total Variation

[Manuscript](ordered-reconstruction.pdf) · [Visual guide](visual_proof/ordered.pdf)

Which single law best approximates every setting? When each outcome probability rises and falls once, a short list of settings certifies the unavoidable error. For binomial laws a second construction returns a distribution that attains it.

## Visual companion

You have 24 units to divide among four columns. Can you cover ten units in each of three different arrangements? The [private guide](visual_proof/ordered.pdf) uses this example to explain the general path bound, the binomial reconstruction algorithm and the cost of requiring independent outputs.

[![Cover. Two extreme columns and a third profile share two strips of height three.](visual_proof/pages/page-1.png)](visual_proof/ordered.pdf)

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

[![Plate 1. Interval superlevel sets make the new area equal to the distance from the preceding row.](visual_proof/pages/page-2.png)](visual_proof/ordered.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Adding the fair row leaves 42 units uncovered across three rows, forcing error at least 14 in 24.](visual_proof/pages/page-3.png)](visual_proof/ordered.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Buying the longest surviving strips covers ten units per row with purchases of ten, seven and seven.](visual_proof/pages/page-4.png)](visual_proof/ordered.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The count blocks need ten, four and ten units. Splitting the four evenly works for every bias.](visual_proof/pages/page-5.png)](visual_proof/ordered.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Two counts enter together with unequal heights. Reflection and averaging recover the symmetric law.](visual_proof/pages/page-6.png)](visual_proof/ordered.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Each individual probability drop is bounded by the total drop across the competing prefixes.](visual_proof/pages/page-7.png)](visual_proof/ordered.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Independent fair signs assign only three units to each constant string. The joint law assigns ten.](visual_proof/pages/page-8.png)](visual_proof/ordered.pdf)

</details>

## Private build

From notes/C1510 run `make -C visual_proof check` to rebuild and compare the guide and all eight page images. Use `make -C visual_proof update` after editing the source.
