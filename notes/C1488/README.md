# Which frequencies can the recorder see?

[Private guide (PDF)](visual_proof/spectrum.pdf) · [Threshold](2026-12-13-noise.org) · [Selection proof](2026-12-13-selection.org) · [Half-cycle proof](2026-12-13-half-cycle.org) · [Build](#build)

A synthetic vibration recorder keeps power moments of frequency. It forgets which frequencies supplied the power. How accurately can it predict a correlation one millisecond later?

## Visual companion

The [seven-plate guide](visual_proof/spectrum.pdf) follows two spectra from identical readings to opposite predictions. It explains how to choose between moment constraints that tie at the critical error. The final plate proves that for a shorter horizon and a different tolerance, the first power alone is as useful as any finite list. The model permits every probability spectrum on the stated interval.

[![Cover. Two correlation traces start together and end at opposite extremes after one millisecond.](visual_proof/pages/page-1.png)](visual_proof/spectrum.pdf)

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

[![Plate 1. A constant offset and a 1000 Hz mode fit the same noisy moments as a 500 Hz mode.](visual_proof/pages/page-2.png)](visual_proof/spectrum.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Moment boxes first touch on a corner. A third power widens the spread from 12 to 15 units of one sixty-fourth.](visual_proof/pages/page-3.png)](visual_proof/spectrum.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. A quadratic matches three peak labels of the cosine. The coefficient cost is one at tolerance three sixty-fourths.](visual_proof/pages/page-4.png)](visual_proof/spectrum.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The second power allows the site three quarters. The first allows only nine sixteenths, where the residual reaches its minimum.](visual_proof/pages/page-5.png)](visual_proof/spectrum.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Pair neighboring binomial entries to sign the slope. Raising an exponent increases both absolute slopes at the positive sites.](visual_proof/pages/page-6.png)](visual_proof/spectrum.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. The loss of signed peak height is a horizontal distance on the circle. The matching bounds yield a quadratic gain.](visual_proof/pages/page-7.png)](visual_proof/spectrum.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Every higher moment gap shrinks. A shifted tangent using only the first moment reaches half the response difference.](visual_proof/pages/page-8.png)](visual_proof/spectrum.pdf)

</details>

## Build

In visual_proof run `make check` to compare the eight-page PDF and its 180 dpi pages with an isolated build. Run `make update` to regenerate them. This private guide uses the pinned phasor-moments toolchain. The publication title and landing page are open.
