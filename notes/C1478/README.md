# What fixes the scale?

[Visual guide (PDF)](visual_proof/five.pdf) · [Manuscript (PDF)](../../papers/skewness-k3-five/main.pdf) · [Build](#build)

A torus meets a sphere once. That intersection identifies the cycles used to measure the density at zero of sample skewness. The eight plates follow the calculation for five independent readings from the same normal law of positive variance.

## Visual companion

How can a coarse interval determine an exact value? This private [visual guide](visual_proof/five.pdf) follows *A K3 Period for Sample Skewness with Five Observations*. The pictures trace the central slice, the two possible grids, a monodromy circuit and the denominator estimate. The [manuscript](../../papers/skewness-k3-five/main.pdf) supplies the surface classification, local estimates and [arithmetic replay](../../papers/skewness-k3-five/verification/README.md).

[![Cover. A negative real interval cuts a circle once in each of the two coordinate planes.](visual_proof/pages/page-1.png)](visual_proof/five.pdf)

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

[![Plate 1. Five equally spaced readings have zero cubic sum after centering. A horizontal line picks out all five roots of the rescaled quintic.](visual_proof/pages/page-2.png)](visual_proof/five.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Each of the 120 orderings shares a triple corner six ways and three other corners four ways, giving Euler characteristic minus ten.](visual_proof/pages/page-3.png)](visual_proof/five.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. A real integral period of 240T fits a step of 2T and rules out a step of twice the square root of two times T.](visual_proof/pages/page-4.png)](visual_proof/five.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. At the two negative crossings the sphere includes both sheets and the torus takes one, giving one transverse intersection.](visual_proof/pages/page-5.png)](visual_proof/five.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. One circuit exchanges the two hypergeometric arguments. The minus and plus models give multiples twelve and six of their respective torus periods.](visual_proof/pages/page-6.png)](visual_proof/five.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Negating the square root of six over the rationals exchanges the two models and preserves their squared quotient. At a double root the maximum of two bounds stays above or at minus half the valuation of two.](visual_proof/pages/page-7.png)](visual_proof/five.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Rationality rounds the valuation bound at five up to zero. The source factor at two leaves a denominator dividing eight.](visual_proof/pages/page-8.png)](visual_proof/five.pdf)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Convexity gives midpoint and trapezoid bounds. The interval for eight times the squared ratio contains exactly the integer eight.](visual_proof/pages/page-9.png)](visual_proof/five.pdf)

</details>

## Build

With Nix and flakes enabled, run `make check` in this directory. This compares the PDF bytes and every 180 dpi page with a clean build using the paper's pinned tools. Use `make update` to regenerate the guide and images. Public repository links await a verified destination.
