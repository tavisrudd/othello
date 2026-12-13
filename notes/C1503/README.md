# How much must cross the cut?

[Private guide (PDF)](visual_proof/width.pdf) · [Path algorithm](path.org) · [Sharp width proof](width.org) · [Larger blocks](grouped.org) · [Build](#build)

Choose known row blocks at minimum nonnegative additive cost. Losing any one purchased block must still leave full rank. What information has to pass between successive decisions to certify that protection?

## Visual companion

The [nine plates](visual_proof/width.pdf) give a private visual proof of the exact worst-case path width when each block is one nonzero row. The local rule and rank check also work for larger blocks. The guide leaves the grouped width bounds, algorithmic bookkeeping and measurement discovery outside its scope. There is no public landing page.

In the binary rank-four example every row is indispensable, but every row is redundant in the full list. Two relations cover all six positions. Proving that every order requires width two takes a further step, because a width-one binary path can sometimes stay put. The final plate rules out that move. The lower bound concerns this certificate and makes no claim about the running time of other algorithms.

[![Cover. Each line through the missing centre of a binary projective plane pairs two of the remaining six points.](visual_proof/pages/page-01.png)](visual_proof/width.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-02.png" width="80" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-03.png" width="80" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-04.png" width="80" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-05.png" width="80" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-06.png" width="80" alt="Go to proof plate 5"></a>
<a href="#user-content-proof-plate-6"><img src="visual_proof/pages/page-07.png" width="80" alt="Go to proof plate 6"></a>
<a href="#user-content-proof-plate-7"><img src="visual_proof/pages/page-08.png" width="80" alt="Go to proof plate 7"></a>
<a href="#user-content-proof-plate-8"><img src="visual_proof/pages/page-09.png" width="80" alt="Go to proof plate 8"></a>
<a href="#user-content-proof-plate-9"><img src="visual_proof/pages/page-10.png" width="80" alt="Go to proof plate 9"></a>
</p>

<details>
<summary><strong>Show or hide all 9 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Three nonzero determinants and the partial sums of one relation verify the three-row instance modulo seven.](visual_proof/pages/page-02.png)](visual_proof/width.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. The three equal sums place a block in the span of all other blocks. Intersecting prefix and suffix spans proves the converse.](visual_proof/pages/page-03.png)](visual_proof/width.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. A fixed suffix separates two prefix choices. The cut tracks redundancy separately through partial sums of relations.](visual_proof/pages/page-04.png)](visual_proof/width.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The six binary rows form three pairs. Two running sums are independent at the third cut and equal at the fourth.](visual_proof/pages/page-05.png)](visual_proof/width.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Match lifts and kernel bases on adjacent steps to join their local data into simultaneous relations.](visual_proof/pages/page-06.png)](visual_proof/width.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. A pair whose deletion drops rank gives two proportional coordinate functionals on the relation space.](visual_proof/pages/page-07.png)](visual_proof/width.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Projection merges six points into three. At every such projection the least avoiding codimension cannot drop.](visual_proof/pages/page-08.png)](visual_proof/width.pdf)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Duplicating every dual direction forces purchase of every row and gives the binary rank thresholds one, four and eleven.](visual_proof/pages/page-09.png)](visual_proof/width.pdf)

<a id="proof-plate-9" name="proof-plate-9"></a><a name="user-content-proof-plate-9"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 9. A pause on a width-one path would require a four-row prefix ending no later than the start of a four-row suffix among six rows.](visual_proof/pages/page-10.png)](visual_proof/width.pdf)

</details>

## Build

From this directory run `make -C visual_proof update` to regenerate the PDF and ten page images. Run `make -C visual_proof check` to rebuild in isolation and compare the PDF and the entire 180 dpi PNG set. Both use the pinned phasor-moments typesetting environment of the private checkout.
