# Minimum-Cost Spanning Families Resilient to One Subspace Loss

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25171262-blue.svg)](https://doi.org/10.5281/zenodo.25171262) · Originally published 2026-12-14 ([10.5281/zenodo.25171263](https://doi.org/10.5281/zenodo.25171263))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/surviving-block-loss/main.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf) · [TeX source](main.tex) · [Build](#building-the-paper)

A purchase supplies a subspace of a finite vector space. We seek
a minimum-cost family that still spans after any one purchase is
lost. For a fixed finite field and bounded purchase dimension, we
prove that the problem admits a deterministic algorithm with rank
dependence $2^{O(r\log(r+1))}$ and linear dependence on the number
of candidates after input reduction. The algorithm carries a small
space of partial sums across each cut in the input order. Relations
must project onto every purchased subspace, so that a whole missing
block can be replaced. We determine the sharp worst-case cut
dimension for inclusion-minimal resilient families of single vectors.
For larger blocks our upper and lower bounds differ by at most one
dimension.

## Visual companion

[The cost of spanning after one block fails](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf) opens with two layouts
of the same checkpoint. Swapping two fragments between racks raises the
least cost of surviving one rack loss from seven units to ten. Follow the
partial sums to see why a small cut can certify recovery and why even the
best ordering sometimes needs a plane.

[![Cover. Three lines through the missing point of the binary plane pair the six marked points.](visual_proof/pages/page-01.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=2"><img src="visual_proof/pages/page-02.png" width="55" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=3"><img src="visual_proof/pages/page-03.png" width="55" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=4"><img src="visual_proof/pages/page-04.png" width="55" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=5"><img src="visual_proof/pages/page-05.png" width="55" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=6"><img src="visual_proof/pages/page-06.png" width="55" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=7"><img src="visual_proof/pages/page-07.png" width="55" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=8"><img src="visual_proof/pages/page-08.png" width="55" alt="Go to proof plate 7"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=9"><img src="visual_proof/pages/page-09.png" width="55" alt="Go to proof plate 8"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=10"><img src="visual_proof/pages/page-10.png" width="55" alt="Go to proof plate 9"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=11"><img src="visual_proof/pages/page-11.png" width="55" alt="Go to proof plate 10"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=12"><img src="visual_proof/pages/page-12.png" width="55" alt="Go to proof plate 11"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=13"><img src="visual_proof/pages/page-13.png" width="55" alt="Go to proof plate 12"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=14"><img src="visual_proof/pages/page-14.png" width="55" alt="Go to proof plate 13"></a>
<a href="https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=15"><img src="visual_proof/pages/page-15.png" width="55" alt="Go to proof plate 14"></a>
</p>

<details>
<summary><strong>Show or hide all 14 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Exchanging two strings changes the surviving rank from four to three and the optimal price from seven to ten.](visual_proof/pages/page-02.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Three modular vectors span after any deletion, with partial sums returning to zero.](visual_proof/pages/page-03.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. The equal sums at a step force the purchased block into the span of its neighbors.](visual_proof/pages/page-04.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Two prefixes accept different completions, which the determinant detects.](visual_proof/pages/page-05.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Every image of a new basis vector must be forbidden if the smaller coordinate map cannot extend.](visual_proof/pages/page-06.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Deleting less than the threshold weight leaves a spanning family of dual spaces.](visual_proof/pages/page-07.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Counting incidence dots in two directions and sharing the weight of a repeated point excludes four relations at binary rank six.](visual_proof/pages/page-08.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=8)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. The intersection and a graph specify the next cut. Exterior dimensions bound the labels per cut.](visual_proof/pages/page-09.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=9)

<a id="proof-plate-9" name="proof-plate-9"></a><a name="user-content-proof-plate-9"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 9. Six binary rows have two relations whose partial sums span a plane at the middle cut.](visual_proof/pages/page-10.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=10)

<a id="proof-plate-10" name="proof-plate-10"></a><a name="user-content-proof-plate-10"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 10. Matching the local maps at a shared cut turns the triples into simultaneous relations.](visual_proof/pages/page-11.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=11)

<a id="proof-plate-11" name="proof-plate-11"></a><a name="user-content-proof-plate-11"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 11. Two deletions cost rank exactly when the two dual points coincide.](visual_proof/pages/page-12.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=12)

<a id="proof-plate-12" name="proof-plate-12"></a><a name="user-content-proof-plate-12"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 12. Projection from a missing point identifies three pairs of marked points.](visual_proof/pages/page-13.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=13)

<a id="proof-plate-13" name="proof-plate-13"></a><a name="user-content-proof-plate-13"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 13. Doubling all three binary projective points gives six positions at rank four.](visual_proof/pages/page-14.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=14)

<a id="proof-plate-14" name="proof-plate-14"></a><a name="user-content-proof-plate-14"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 14. A first pause needs four prefix rows and a last pause needs four suffix rows, impossible in six positions.](visual_proof/pages/page-15.png)](https://tavisrudd.github.io/surviving-block-loss/visual_proof/width.pdf#page=15)

</details>

## Building the paper

With Nix flakes enabled, run `make check` to rebuild and compare
the PDF byte for byte. Run `make update` to replace it.
For the guide and its page images, run `make -C visual_proof check`
or `make -C visual_proof update`.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Minimum-Cost Spanning Families Resilient to One Subspace Loss*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
