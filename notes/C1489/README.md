# How many changes can one loop reveal?

[Private guide (PDF)](visual_proof/loops.pdf) · [Proof](proof.org) · [Examples](controls.org) · [Technical review](fable-review.org) · [Build](#build)

Choose independent uniform angles and add the projections of steps of lengths 1, 2, 3 and 4. Two different selections of signs make the sum of the signed lengths zero. A loop around zero produces two independent changes on the solution space of the least scalar differential equation for the Cauchy transform. Why do both survive when we keep only one coordinate?

## Visual companion

The [eight plates](visual_proof/loops.pdf) follow the two balanced selections through the full system and its scalar quotient. With an even number of steps a change might fail to occur, or the scalar projection might hide it. The dual and original equations exclude these possibilities separately. At infinity, the lengths of the Jordan blocks tell us how to reconstruct the multiplicities. The final example shows how two different transforms can have the same separate local classes.

This private guide assumes familiarity with regular singular systems and uses the endpoint and simplicity inputs discussed in section A of the proof. It treats the scalar equation in the original variable for positive lengths. It makes no assertion of simultaneous conjugacy or of two visible logarithmic terms in any one branch.

[![Cover. Two partitions of total length ten balance at five, with different lengths selected on the left.](visual_proof/pages/page-1.png)](visual_proof/loops.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="#user-content-proof-plate-6"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="#user-content-proof-plate-7"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
<a href="#user-content-proof-plate-8"><img src="visual_proof/pages/page-9.png" width="110" alt="Go to proof plate 8"></a>
</p>

<details>
<summary><strong>Show or hide all 8 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. The subsets 1 and 4, and 2 and 3, both sum to five. Increasing the fourth length by one quarter separates their signed sums.](visual_proof/pages/page-2.png)](visual_proof/loops.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. The six chain ends in a sixteen-dimensional system give scalar order ten by the endpoint lemma.](visual_proof/pages/page-3.png)](visual_proof/loops.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Five residue polynomials fail to span the invisible columns. A level-one constant gives the sixth.](visual_proof/pages/page-4.png)](visual_proof/loops.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Flipping one sign leaves the zero eigenspace. The odd exponent gives a half-turn while the even exponent returns to one.](visual_proof/pages/page-5.png)](visual_proof/loops.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The dual recurrence encounters a zero factor at step two. Without a logarithm a pole would give a forbidden solution.](visual_proof/pages/page-6.png)](visual_proof/loops.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Both logarithmic coefficients vanish at zero. Their linear terms are independent, and the polynomial recurrence excludes loss under projection.](visual_proof/pages/page-7.png)](visual_proof/loops.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. The chain into level zero breaks at infinity. Quotient ranks ten, six, two, one and zero yield one block of size four and three of size two.](visual_proof/pages/page-8.png)](visual_proof/loops.pdf)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. The lists 1, 2, 2 and 1, 1, 3 yield identical marked local classes but different second moments.](visual_proof/pages/page-9.png)](visual_proof/loops.pdf)

</details>

## Build

Run `make -C notes/C1489/visual_proof check` from the workspace root to compare the PDF and all nine PNGs with an isolated rebuild. See [the private proof map and checks](guide.org).
