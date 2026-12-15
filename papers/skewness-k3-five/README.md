# A K3 Period for Sample Skewness with Five Observations

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25156731-blue.svg)](https://doi.org/10.5281/zenodo.25156731) · Originally published 2026-12-13 ([10.5281/zenodo.25156732](https://doi.org/10.5281/zenodo.25156732))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/skewness-k3-five/main.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf) · [TeX source](main.tex) · [Arithmetic replay](verification/README.md) · [Build](#build)

We prove that the density at zero of unadjusted sample skewness for five independent observations from the same nondegenerate normal law is

$$
\frac{\Gamma(1/8)\Gamma(3/8)}{6\pi\,\Gamma(5/8)\Gamma(7/8)}.
$$

The density is a normalized K3 period. To determine its absolute scale without equations for an isomorphism, we mark two conjugate elliptic surfaces and bound the denominator of a rational ratio of squared periods. A short rational enclosure then singles out the value.

## Visual companion

How can a coarse interval determine an exact value? The [visual guide](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf) follows *A K3 Period for Sample Skewness with Five Observations*. The pictures trace the central slice, the two possible grids, a monodromy circuit and the denominator estimate. The [manuscript](https://tavisrudd.github.io/skewness-k3-five/main.pdf) supplies the surface classification, local estimates and [arithmetic replay](verification/README.md).

[![Cover. A negative real interval cuts a circle once in each of the two coordinate planes.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=8"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
<a href="https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=9"><img src="visual_proof/pages/page-9.png" width="110" alt="Go to proof plate 8"></a>
</p>

<details>
<summary><strong>Show or hide all 8 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Five equally spaced readings have zero cubic sum after centering. A horizontal line picks out all five roots of the rescaled quintic.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Each of the 120 orderings shares a triple corner six ways and three other corners four ways, giving Euler characteristic minus ten.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. A real integral period of 240T fits a step of 2T and rules out a step of twice the square root of two times T.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. At the two negative crossings the sphere includes both sheets and the torus takes one, giving one transverse intersection.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. One circuit exchanges the two hypergeometric arguments. The minus and plus models give multiples twelve and six of their respective torus periods.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Negating the square root of six over the rationals exchanges the two models and preserves their squared quotient. At a double root the maximum of two bounds stays above or at minus half the valuation of two.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Rationality rounds the valuation bound at five up to zero. The source factor at two leaves a denominator dividing eight.](visual_proof/pages/page-8.png)](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=8)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Convexity gives midpoint and trapezoid bounds. The interval for eight times the squared ratio contains exactly the integer eight.](visual_proof/pages/page-9.png)](https://tavisrudd.github.io/skewness-k3-five/visual_proof/five.pdf#page=9)

</details>

## From a sample to a period

Use the average of the five centered powers for each moment. The skewness is the third such moment divided by the second to the power 3/2. The direction of the centered sample is uniform on a sphere. At skewness zero, each ordering of the five coordinates gives the same integral T. The density is $20T/\pi^2$.

A torus meets a vanishing sphere once. This identifies the integral cycles used to compare T with the elliptic value $T_*=4kK(k)^2/15$, where the modulus is $k=\sqrt{2}-1$. A local differential estimate forces $8(T/T_*)^2$ to be an integer. The appendix puts it strictly between 7 and 9.

## Build

Run `make verify` with CPython 3.12 or 3.13 to compare the rational calculation with the supplied transcript. The [verification guide](verification/README.md) gives the exact inputs and scope. With Nix and flakes enabled, `make check` also rebuilds both PDFs and all nine guide images in a temporary directory and compares them byte for byte. Use `make update` to regenerate them.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *A K3 Period for Sample Skewness with Five Observations*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
