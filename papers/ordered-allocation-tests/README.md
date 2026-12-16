# When Adaptation Saves Lists in Two-Resource Allocation

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25262602-blue.svg)](https://doi.org/10.5281/zenodo.25262602) · Originally published 2026-12-16 ([10.5281/zenodo.25262603](https://doi.org/10.5281/zenodo.25262603))

Tavis Rudd · December 2026

[Manuscript (PDF) ↗](https://tavisrudd.github.io/ordered-allocation-tests/main.pdf) · [Visual guide (PDF) ↗](https://tavisrudd.github.io/ordered-allocation-tests/visual_proof/walk.pdf) · [TeX source](main.tex)

An unknown monotone binary table tells whether the resources left after selecting jobs suffice to finish a task. We append immutable menus to lists and observe only the optimal total reward after each append, including one unit for finishing. How many fresh lists are needed to identify the table? Let $s$ be the smaller of the two capacities and let rewards range over $1+j/q$ for a given positive integer $q$ and all integers $j\ge0$. We prove that deterministic adaptive strategies need $s/(q(q+1))+O(1)$ lists in the worst case. Fixed designs need $\Theta(1+s/q)$ lists. On a square of capacity $n^2$ per resource with $q=n$, four adaptive lists suffice while every fixed design needs at least $n/4$. Each failed comparison in a staircase search rules out a region of loads, limiting the effect of old offers on later readings.

## Visual companion

How can adding one job leave more room? Follow a search with six units of each resource. The [three-plate guide](https://tavisrudd.github.io/ordered-allocation-tests/visual_proof/walk.pdf) shows how a failed test lets the next offer change which jobs the optimum selects. It then uses the bounds from the paper to compare adaptive and fixed lists.

[![Cover. A staircase separates successful loads from failures when the task succeeds up to five units of total load.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/ordered-allocation-tests/visual_proof/walk.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/ordered-allocation-tests/visual_proof/walk.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="150" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/ordered-allocation-tests/visual_proof/walk.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="150" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/ordered-allocation-tests/visual_proof/walk.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="150" alt="Go to proof plate 3"></a>
</p>

<details>
<summary><strong>Show or hide all 3 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. A diagonal finds a success at (3,1) and a failure at (4,2). Four tests settle the six cells in the right rectangle.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/ordered-allocation-tests/visual_proof/walk.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Switching the high option from the first job to the newest one gives (5,0). Keeping the old high option gives (6,1), beyond a known failure.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/ordered-allocation-tests/visual_proof/walk.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Two marked loads fit together. On a square of capacity n squared with reward step 1/n, four adaptive lists suffice while fixed designs require at least n/4.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/ordered-allocation-tests/visual_proof/walk.pdf#page=4)

</details>

## Build

Run `make update` to build both PDFs and the guide images with Nix. Run `make check` to rebuild them in a temporary directory and compare the files byte for byte.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## License

See [LICENSE](LICENSE).
