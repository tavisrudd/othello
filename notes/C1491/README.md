# Which retention readings should we buy?

[Private guide (PDF)](visual_proof/retention.pdf) · [Example and six-node proof](example.org) · [Allocation proof](2026-12-13-allocation.org) · [Build](#build)

A service needs a population forecast for day 500. The dashboard sells accuracy on four earlier dates. Suppose every customer has a fixed daily survival probability, drawn from an unknown distribution. Which readings guarantee absolute error at most 1/256?

## Visual companion

The [seven plates](visual_proof/retention.pdf) start with a forecast using all four dates. A pair of hidden populations explains why spending equally can fail. Then a shift of a Chebyshev polynomial removes the first date. The lower bound proves that no other design with at most 37 accuracy bits meets the uniform guarantee. The precision schedule is fixed in advance. A separate [adaptive result](2026-12-13-variable.org) treats longer histories.

[![Cover. Shifting a Chebyshev curve moves its first interior maximum to zero.](visual_proof/pages/page-1.png)](visual_proof/retention.pdf)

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

[![Plate 1. Two groups retain a half and a quarter every hundred days. Four reported fractions enter a day 500 forecast.](visual_proof/pages/page-2.png)](visual_proof/retention.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. A residual with six alternating extrema leaves one unit for noise. Reallocating 43 bits brings the cost below one.](visual_proof/pages/page-3.png)](visual_proof/retention.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Opposite signed masses become two populations sharing four midpoint readings while their fifth moments differ.](visual_proof/pages/page-4.png)](visual_proof/retention.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The nonnegative product touches both hidden rates. Its one-sided forecast still clears the service threshold.](visual_proof/pages/page-5.png)](visual_proof/retention.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The shifted polynomial has zero slope at zero. Its day 100 coefficient vanishes.](visual_proof/pages/page-6.png)](visual_proof/retention.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Precision tests leave at most five bits for day 100. Five alternating masses hide its first moment within tolerance.](visual_proof/pages/page-7.png)](visual_proof/retention.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Half the longest noise bar is shorter than the shortest bar. Even one exchange pushes the forecast past the error target.](visual_proof/pages/page-8.png)](visual_proof/retention.pdf)

</details>

## Build

In visual_proof run `make check` to compare the eight-page PDF and all 180 dpi pages against an isolated build. Use `make update` to regenerate them. This private draft uses the pinned phasor-moments toolchain. The paper title and public destination remain open.
