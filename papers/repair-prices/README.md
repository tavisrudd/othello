# Repair Prices and Subspace Containment in Linear Codes

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25245966-blue.svg)](https://doi.org/10.5281/zenodo.25245966) · Originally published 2026-12-15 ([10.5281/zenodo.25245967](https://doi.org/10.5281/zenodo.25245967))

*What Determines a Linear Repair Port?*

[Read the working note (PDF)](https://tavisrudd.github.io/repair-prices/repair_prices.pdf) · [Visual guide](https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf) · Tavis Rudd · December 2026

A linear repair port lists the minimal sets of columns that span a target subspace. We classify the implications among nine observations of a repair system, including implications from combined data and the additional rules over the binary and ternary fields. The full port recovers the column rank of every subset of the labels it uses. The images of differences between repair maps span the space of dependencies on those labels. Even with coefficients and prices, a cutoff one below the ambient dimension can lose a minimal repair. For a proper target of dimension at least two, spanned by local helpers whose nonzero columns lie outside it, we determine the largest ambiguity left by operational prices up to a common field multiplier. We also give the exact adaptive cost of identifying a target by tagged spanning tests on a known list. Eight binary designs in degree six are inequivalent under field multiplication yet agree on all operational prices and all labelled tag assignments.

## Visual companion

What survives when two helpers exchange places? [What repair costs reveal about linear codes](https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf) follows a pair of labels through the swap, recovers a hidden relation and compares the information in prices and tagged tests. This six-plate guide accompanies the expanded working note. It uses the note’s general theorems to explain why eight distinct field placements can give identical answers.

[![Cover. One choice from each of four pairs supplies both target sums.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="128" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="128" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="128" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="128" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="128" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="128" alt="Go to proof plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Swapping the second and third axes preserves all sixteen repairs while a selected plane loses its target line.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Two binary expressions for a cancel the same x and expose a dependency among c, y and d.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. The implication diagram and a binary swap show how size-two records miss a minimal triple.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Nine orbits of seven points each give nine omissions with equal operational prices.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. On a binary target plane the fourth combination follows after three misses. Knowing two coordinates reduces the worst case from nine to six tests in rank four.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Matching bases transports exterior holes. The union of three-element repairs has seven points for an exterior hole and six for an interior hole.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/repair-prices/visual_proof/repair_guide.pdf#page=7)

</details>

## Reading guide

Start with the nine observations in the first section. The implication theorem answers questions about combinations of tables. The final proof lists the maximal collections that can still miss each output.

* The visible labels are exactly those used by some minimal repair. Differences of coefficient maps on minimal repairs recover the dependencies there.
* Attaching other linear systems through the target gives an operational meaning to the subspaces supplied by each selection.
* Ordinary prices can leave several scalar placements possible. Specifying just one available label per external copy determines all the labelled directions up to a common multiplier.
* For a fixed spanning list, each additional independent target coordinate saves a power of the field size in the optimal adaptive procedure.

The same family of one-direction omissions compares linear and scalar equivalence. All proofs are in the text.

## Build

From this directory, run `nix develop .#manuscript --command make check` to build in a temporary directory and compare the PDF byte for byte. Run `nix develop .#manuscript --command make pdf` to update the PDF.

Run `nix develop .#manuscript --command make guide` to regenerate the visual guide and its page images. Use `nix develop .#manuscript --command make check-guide` to compare the PDF and all seven images byte for byte.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Repair Prices and Subspace Containment in Linear Codes*, working note, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
