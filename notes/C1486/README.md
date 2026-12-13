# What can a collision hide?

[Private visual guide (PDF)](visual_proof/attention.pdf) · [Analytic proof](proof.org) · [Three scalar comparisons](opus.org) · [Build](#build)

How much more data do we need when the keys in a softmax average move twice as close together? With independent Gaussian noise, the answer depends on which two caches we want to tell apart. Against the origin, one triple needs about 16 times as many replies. Against its reflection, the same triple needs about 64 times as many. Both factors are limits at fixed testing error as the spacing tends to zero.

## Visual companion

The [seven plates](visual_proof/attention.pdf) follow a collision from the first moment that differs to the cost of detecting it. The keys also serve as values. Plate 6 compares two known candidates at five fixed queries. Plate 7 asks how well we can estimate an unknown cache over a whole neighborhood. The panels marked “from the paper” refer to the private proof in proof.org. The comparisons are analytic and assume the stated noise model.

[![Cover. Two reflected triples have zero mean and equal mean square, leaving a cubic difference in their replies at a fixed nonzero query.](visual_proof/pages/page-1.png)](visual_proof/attention.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="#user-content-proof-plate-6"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="#user-content-proof-plate-7"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
</p>

<details>
<summary><strong>Show or hide all 7 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. A positive query increases the weight of the rightmost key. The first two moments agree across the reflected triples and the third changes sign.](visual_proof/pages/page-2.png)](visual_proof/attention.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Sixteen equal chips move one step each between alternating masses. The binomial cancellation leaves a fifth-order reply gap.](visual_proof/pages/page-3.png)](visual_proof/attention.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Four of five probes see the limiting quartic. A triangular evaluation matrix shows why six planar sites detect every nonzero quadratic.](visual_proof/pages/page-4.png)](visual_proof/attention.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. A fourth planar probe forces a third projected level for free masses. Equal weights let the probe at zero recover the midpoint.](visual_proof/pages/page-5.png)](visual_proof/attention.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Overlapping disks keep three roots together and a fourth apart. For free masses the two bounds on cost across a gap meet at the worst scale.](visual_proof/pages/page-6.png)](visual_proof/attention.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. The shaded normal tail beyond the midpoint gives the testing error. Halving the spacing costs factors tending to 16, 64 or 1024 as the first differing order rises.](visual_proof/pages/page-7.png)](visual_proof/attention.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Two moving triples approach the center while their middle keys stay two steps apart. Neighborhood estimation rates at three coincident keys have exponents one sixth for matching and one tenth for transport.](visual_proof/pages/page-8.png)](visual_proof/attention.pdf)

</details>

## Build

From notes/C1486, run `make -C visual_proof check` to rebuild and compare the PDF and page images. After editing the source, run `make -C visual_proof update` to refresh both. The build uses the pinned tools in papers/phasor-moments. This private draft has no public landing page.
