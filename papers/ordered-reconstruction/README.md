# Minimax Reconstruction of Ordered Families in Total Variation

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25166997-blue.svg)](https://doi.org/10.5281/zenodo.25166997) · Originally published 2026-12-13 ([10.5281/zenodo.25166998](https://doi.org/10.5281/zenodo.25166998))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/ordered-reconstruction/main.pdf) · [Visual guide](https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf) · [TeX source](main.tex) · [Build](#building-the-paper)

Which single distribution best approximates every law in a family?
Consider laws on a finite space indexed by finitely many ordered
settings or varying continuously over a compact interval. Assume
each outcome probability rises and then falls, with its own peak.
We prove that the minimax total variation error equals the maximum,
over increasing paths, of the sum of successive distances divided
by the number of vertices. A witness needs at most one vertex per
outcome. For binomial laws on any closed bias interval we construct
an attaining distribution from a partition of the counts and an
envelope of cumulative probabilities. With rational endpoints of at
most $H$ bits, we certify both a reconstruction and the optimum to
error $2^{-P}$ in $(m+1)\mathrm{poly}(P+H+\log(m+1))$ bit
operations for $m$ trials. Over the full bias range the best worst-case
overlap is asymptotic to $2\sqrt{\log m}/(\pi\sqrt{m})$. Independent
reconstruction of the individual trials achieves only $2^{-m}$.

## Visual companion

You have 24 units to divide among four columns. Can you cover ten units in each of three different arrangements? The [visual guide](https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf) uses this example to explain the general path bound, the binomial reconstruction algorithm and the cost of requiring independent outputs.

[![Cover. Two extreme columns and a third profile share two strips of height three.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=8"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
</p>

<details>
<summary><strong>Show or hide all 7 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Interval superlevel sets make the new area equal to the distance from the preceding row.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Adding the fair row leaves 42 units uncovered across three rows, forcing error at least 14 in 24.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Buying the longest surviving strips covers ten units per row with purchases of ten, seven and seven.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The count blocks need ten, four and ten units. Splitting the four evenly works for every bias.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Two counts enter together with unequal heights. Reflection and averaging recover the symmetric law.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Each individual probability drop is bounded by the total drop across the competing prefixes.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Independent fair signs assign only three units to each constant string. The joint law assigns ten.](visual_proof/pages/page-8.png)](https://tavisrudd.github.io/ordered-reconstruction/visual_proof/ordered.pdf#page=8)

</details>

## Building the paper

With Nix flakes enabled, run `make check` in this directory to rebuild
in a temporary directory and compare the PDF byte for byte. Run
`make update` to regenerate the tracked PDF.

Run `make -C visual_proof check` to verify the guide and all eight page
images. Run `make -C visual_proof update` to regenerate them.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Minimax Reconstruction of Ordered Families in Total Variation*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
