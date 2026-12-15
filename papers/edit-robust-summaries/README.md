# Counting Grid Sets with Few Predecessors

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25258225-blue.svg)](https://doi.org/10.5281/zenodo.25258225) · Originally published 2026-12-15 ([10.5281/zenodo.25258226](https://doi.org/10.5281/zenodo.25258226))

Tavis Rudd · December 2026

[Manuscript (PDF) ↗](https://tavisrudd.github.io/edit-robust-summaries/main.pdf) · [Visual guide (PDF) ↗](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf) · [TeX source](main.tex) · [Build and verification](#build-and-verification)

Call a subset of a grid *k*-thin if each member lies above at most *k* others in the componentwise order. We prove that the number of *k*-thin subsets of an R × R grid is exp((1 + o(1)) πR√(k/3)) as k → ∞ with k = o(R²), and give an explicit formula for k = 1. The constant comes from a weighting of the vertices on the boundary path of the set, matched by a random band whose density decays with depth. The *k*-thin sets are the states that a summary of the grid must distinguish if it is to answer every dominance query after *k* changes to the data. For scores 0, …, S on a grid of side *n* in fixed dimension d ≥ 2, such a summary needs Θ(nᵈ log(1 + S(k+1)^(1/d)/n)) bits, uniformly in *n*, *S* and k < nᵈ. In the plane the space is asymptotic to (π/(√3 ln 2)) SR√k bits when k → ∞ and S√k/R → 0.

## Visual guide

Which points can you afford to forget if the data might change tomorrow? This guide to *Counting Grid Sets with Few Predecessors* follows one hidden point through the exact one-edit count and the matching bounds for growing edit budgets. It ends with the cost of retaining several score levels. The proof of the asymptotic estimates is in the manuscript. [Open the guide (PDF) ↗](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf)

[![Cover. The selected grid cell lies southwest of five marked staircase vertices.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=8"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
<a href="https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=9"><img src="visual_proof/pages/page-9.png" width="110" alt="Go to proof plate 8"></a>
</p>

<details>
<summary><strong>Show or hide all 8 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Removing a shared point separates two sources whose present query answers agree.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Three disjoint stars occupy separate rows and columns. Four centre positions are possible for two leaves.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. A diagonal band admits all subsets for five edits. Earlier blocks on a diagonal share a bound of five.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. A vertex sees a rectangle. The same diamond occurs under vertices four through eight.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Overlap of sliding intervals gives a sum of squares in the upper bound.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. At depth z there are at most z plus one candidates. A decaying density attains the sharp binary rate.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Threshold five reveals a hidden score. Increasing blocks and decreasing score classes control the count.](visual_proof/pages/page-8.png)](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=8)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Three levels fill fifteen blocks independently. The relative shortfall vanishes for sparse score levels.](visual_proof/pages/page-9.png)](https://tavisrudd.github.io/edit-robust-summaries/visual_proof/grid-guide.pdf#page=9)

</details>

## Build and verification

`make update` builds the manuscript, the [visual guide](visual_proof/grid-guide.tex) and its nine page images. `make check` rebuilds them and compares the bytes.

Only the table of growth constants depends on computation. `python3 verification/transfer.py 3` solves the transfer system of the rationality theorem exactly for k = 0, 1, 2, 3 and compares the series with exhaustive counts on small grids. It needs Python 3 and SymPy. `python3 verification/check_enumeration.py` needs only Python 3. It counts *k*-thin sets by a row recursion and compares the counts for k = 1 with the explicit formula. It also fits the denominators of the generating functions to the counts, as a second route to the table.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## License

See [LICENSE](LICENSE).
