# Which difference peaks survive?

[Private guide (PDF)](visual_proof/peaks.pdf) · [Proof](proof.org) · [Repeated draws](iid-multiplicities.org) · [Four switched loads](example.org) · [Build](#build)

A meter reports aggregate levels and loses the switch labels. A real load should appear as the difference between many pairs of readings. How much evidence is there when two pairs share a spurious level?

## Visual companion

The [six plates](visual_proof/peaks.pdf) start with a false two-unit load. They show why disjoint pairs tolerate adversarial edits below one quarter of the clean set. Then the experiment changes to independent retention without contamination. The weakest real peak competes against a quadratic number of two-bit rivals. Their tail rates set the sharp sampling scale for strict ranking.

The dimension and scale are known, readings are exact real numbers, and distinct signed words with digits −1, 0, 1 give distinct totals. The goal is to recover the step directions up to sign and permutation. The baseline is a nuisance parameter. In the square channel both roots of a reading are lifted together. The sample bound for strict ranking leaves room for other recovery rules. The final uniqueness argument gives no efficient search algorithm.

[![Cover. Two of three length-two edges share the inserted midpoint.](visual_proof/pages/page-1.png)](visual_proof/peaks.pdf)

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

[![Plate 1. Removing shared endpoints lowers the false difference count from ten to seven below the cutoff of seven and a half.](visual_proof/pages/page-2.png)](visual_proof/peaks.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Two different triples of masses share the squares of 89, 109 and 111 after one erasure each.](visual_proof/pages/page-3.png)](visual_proof/peaks.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Fixing each changed bit halves the free pairs, and opposite edges count once after projection.](visual_proof/pages/page-4.png)](visual_proof/peaks.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Two incident edges require three retained observations while disjoint edges require four.](visual_proof/pages/page-5.png)](visual_proof/peaks.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The true lower tail rate crosses half the two-bit upper tail rate and a tie fails strict ranking.](visual_proof/pages/page-6.png)](visual_proof/peaks.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. The same endpoint can be counted twice in a draw histogram, while a competing dictionary overlaps at most three quarters of the clean set.](visual_proof/pages/page-7.png)](visual_proof/peaks.pdf)

</details>

## Build

From the repository root, run `make -C notes/C1495/visual_proof check` for an isolated byte comparison of the PDF and all page PNGs. Use `make -C notes/C1495/visual_proof update` to regenerate both. The cover precedes plate 1. This private draft has no approved manuscript or public landing page.
