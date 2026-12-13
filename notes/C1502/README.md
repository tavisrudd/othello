# Which lines should we read?

[Private guide (PDF)](visual_proof/access.pdf) · [Access proof](access.org) · [Line decoder](patch.org) · [Reconstruction](integration.org) · [Frame and precision](lift.org) · [Build](#build)

One reading is wrong in a 35-block binary array. On a plane with the target line removed, the other six blocks fit a different message perfectly. How do we detect the bad prediction without reading the entire array?

## Visual companion

The [nine plates](visual_proof/access.pdf) prove the first-order access separation using the plane interpolation facts in the private line decoder. The guide is a private research draft, with no public repository destination. At fixed field size, the number of lines grows quadratically in the number of points. A randomized algorithm that chooses a second batch after the first can recover every height with a number of probes linear in the point count. Deterministic adaptive algorithms and randomized fixed lists need a constant fraction of all lines.

Each probe returns a whole indexed block or an erasure. The received array is fixed before the random choices. Twice the number of erroneous blocks plus the number of erasures must be below the distance. Deterministic recovery must be exact, and randomized recovery must succeed with probability at least two thirds on each promised input. The example illustrates one decision. It makes no finite-size savings claim. The guide leaves out the precision lift, index construction, arithmetic cost and certification outside the promise.

[![Cover. The marked binary point ab lies on the base, the circle and the dashed vertical of the Fano plane.](visual_proof/pages/page-01.png)](visual_proof/access.pdf)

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

[![Plate 1. Quotient points count seven lines per point and three planes per line in the 15-point binary example.](visual_proof/pages/page-02.png)](visual_proof/access.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Hiding the base makes one bad circle reading agree exactly with a change of height at ab.](visual_proof/pages/page-03.png)](visual_proof/access.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Only one plane can hide a nonzero target difference in the exterior quotient. The binary star gives one plus one plus two plus two changes.](visual_proof/pages/page-04.png)](visual_proof/access.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Restoring two probed values fools a deterministic transcript. Two noisy inputs require opposite messages while differing in only two columns.](visual_proof/pages/page-05.png)](visual_proof/access.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Coordinate planes agree on the differences of diagonal entries. A triangle gives the sum law that makes the choice global.](visual_proof/pages/page-06.png)](visual_proof/access.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Two joins through abcd give the missing height up to its point direction. The binary example stores 30 message bits in 35 blocks of two bits.](visual_proof/pages/page-07.png)](visual_proof/access.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Two clean planes predict zero while the corrupted plane predicts c modulo the base. Disagreement calls for the complete star.](visual_proof/pages/page-08.png)](visual_proof/access.pdf)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Each of 18 lines meeting a bad binary line loses one of three tests. A random basis makes every target marginally uniform.](visual_proof/pages/page-09.png)](visual_proof/access.pdf)

<a id="proof-plate-9" name="proof-plate-9"></a><a name="user-content-proof-plate-9"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 9. Wrong agreement and excess star requests each cost at most one sixth in failure probability. Two rounds give linear access at fixed field size.](visual_proof/pages/page-10.png)](visual_proof/access.pdf)

</details>

## Build

From this directory run `make -C visual_proof update` to regenerate the PDF and the ten page images. Run `make -C visual_proof check` to rebuild in isolation and compare the PDF and the entire 180 dpi PNG set. Both use the pinned phasor-moments typesetting environment in the private checkout.
