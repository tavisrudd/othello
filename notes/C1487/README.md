# Which fit gives the shorter recurrence?

[Private visual guide (PDF)](visual_proof/clustering.pdf) · [Proof](proof.org) · [Seven-link example](example.org) · [Build](#build)

A chain has seven links of lengths 1, 1, 2, 2, 3, 3 and 4 in sixteenths. Group the links and replace each length by its group average. How short a recurrence can we get for moments of squared endpoint distance if the fitted chain must pass a prescribed error test?

## Visual companion

Two fits pass. One has 30 possible count triples and the other has 32. In the [six plates](visual_proof/clustering.pdf), count which triples take half the length. Those four hits in the larger grid bring the recurrence width down from 15 to 14. The [hand proof](example.org) shows that 14 is optimal even if we allow arbitrary partitions, and every minimum-product fit misses it.

The product still gives an efficient approximation. For either width, fixed accuracy allows polynomial time. Requiring polynomial dependence on inverse accuracy as well would imply P = NP for a deterministic algorithm, even one returning only the fitted partition. The last two plates explain why. A ratio of fitted means reveals the spacing of the hits. The odd part of a denominator then forces equal group sizes.

In this private draft “from the paper” refers to the [proof record](proof.org). It imports the two width formulas and supplies the approximation schemes and reduction estimates. Section C also gives the separate sphere certificate. All feasibility tests concern certified error. Optimizing directly against the observed response lies outside the argument.

[![Cover. Taking half the fitted chain length gives two hits in each layer of the four by four grid.](visual_proof/pages/page-1.png)](visual_proof/clustering.pdf)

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

[![Plate 1. The squared length changes sum to one and four thirds in raw units. Both meet the planar response certificate.](visual_proof/pages/page-2.png)](visual_proof/clustering.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. No triple balances fit A. Four balance B and leave fourteen complementary pairs.](visual_proof/pages/page-3.png)](visual_proof/clustering.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. An ordered assignment saves twice a rectangle area. For each possible last interval, add its exact squared error to the preceding prefix entry.](visual_proof/pages/page-4.png)](visual_proof/clustering.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Four increasing paths hit the central rank once each. Each can contain at most one balanced choice.](visual_proof/pages/page-5.png)](visual_proof/clustering.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Splitting the middle items gives two groups. A wider lattice step loses more hits than unequal sizes can save in the product.](visual_proof/pages/page-6.png)](visual_proof/clustering.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Incompatible bounds on the odd divisor force equal sizes. For target two the lower group must take the larger middle item.](visual_proof/pages/page-7.png)](visual_proof/clustering.pdf)

</details>

## Build

From notes/C1487 use `make -C visual_proof check` to compare the rebuilt PDF and seven images with the checked-in files. Use `make -C visual_proof update` to regenerate both together. The pinned environment comes from papers/phasor-moments. This private draft has no public landing page.
