# Can we stop at five percent?

[Private guide (PDF)](visual_proof/decision.pdf) · [Proof record](2026-12-13-proof.org) · [Whole-assignment bound](2026-12-13-packing.org) · [Exact input and replay](replay/2026-12-13-paired.org) · [Build](#build)

Six paired blocks give 64 equally likely signs under independent fair swaps. Can a reader decide whether the upper tail contains at most three assignments without reconstructing every score?

## Visual companion

This private [eight-plate guide](visual_proof/decision.pdf) explains a proposed research note on conditional moment bounds. The small example is exact. The 256-block replay uses synthetic data and a deliberately constructed sign vector. It demonstrates a stopping rule and carries no claim about a real ranker.

[![Cover. The range interval crosses 5 percent while the conditional moment interval lies below it.](visual_proof/pages/page-1.png)](visual_proof/decision.pdf)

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

[![Plate 1. The observed score of 413 counts as a tie. One group of six signs remains unresolved by its range.](visual_proof/pages/page-2.png)](visual_proof/decision.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. A quadratic nonnegative at every integer leaves room for at most one more success.](visual_proof/pages/page-3.png)](visual_proof/decision.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Translating a group preserves its spacing, while merging two offset groups can halve it.](visual_proof/pages/page-4.png)](visual_proof/decision.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The moment point lies in the triangle of sites one, two and four. Its barycentric weights attain the relaxed upper bound.](visual_proof/pages/page-5.png)](visual_proof/decision.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. On four lattice sites the moment constraints leave one direction. Only its zero multiple is integral and feasible here.](visual_proof/pages/page-6.png)](visual_proof/decision.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. A fractional mass of three elevenths at site 11 carries the excess second moment. The floored count still permits six successes overall.](visual_proof/pages/page-7.png)](visual_proof/decision.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Packing four units into one stack gives at most twenty. Five units are needed for thirty, leaving only two possible successes among seven.](visual_proof/pages/page-8.png)](visual_proof/decision.pdf)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. The same conditional interval is conclusive at 5 percent and undecided at 3.5 percent.](visual_proof/pages/page-9.png)](visual_proof/decision.pdf)

</details>

## Build

In visual_proof run `make check` to compare the PDF and nine 180 dpi pages with an isolated build. Use `make update` to regenerate them. This private draft borrows the pinned phasor-moments toolchain. A public title, evidence registry and destination remain open.
