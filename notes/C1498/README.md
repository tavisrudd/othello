# How much can four moments hide?

[Private visual guide (PDF)](visual_proof/recovery.pdf) · [Sharp bounds](sharp.org) · [Proofs](proof.org) · [Exact controls](opus.org) · [Build](#build)

Take four independent Gaussian readings, subtract the mean, double each residual and average the cubes. To evaluate the mean cosine of this signal we can replace an oscillating integral by an average of reciprocals. The new input is bounded. Two atoms can match its first four moments, including total mass, and still give a different answer.

## Visual companion

How quickly does that ambiguity shrink? The [seven plates](visual_proof/recovery.pdf) compare positive laws on the unit interval with identical initial moments. One polynomial controls the disagreement for every matching law. A second polynomial exhibits a gap of the same leading logarithmic order. The comparison assumes exact integration over the mixing variable and allows atomic competitors. Methods given the full distribution have additional information.

This private guide covers the real quadrature theorem in sharp.org §1. Plate 4 uses the Gaussian rule construction in proof.org §G. The interval on plate 7 gives outer bounds using only normalization and the first two powers. Plates 3 and 4 establish a positive gap after matching all four moments. The separate modular algorithm is documented in proof.org §§B–E and sharp.org §2.

[![Cover. A cubic touches a reciprocal at two nodes and lies below it elsewhere.](visual_proof/pages/page-1.png)](visual_proof/recovery.pdf)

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

[![Plate 1. Four patterns of signs cancel repeated-index terms in a Gaussian cubic and leave six times a product of three normals.](visual_proof/pages/page-2.png)](visual_proof/recovery.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Two masses match moments of orders zero through three. Division by the quadratic with those roots explains the two higher matches.](visual_proof/pages/page-3.png)](visual_proof/recovery.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Two quartics both equal one at the pole. Subtracting either from one cancels the denominator, leaving a cubic with a different residual.](visual_proof/pages/page-4.png)](visual_proof/recovery.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The Chebyshev residual gives a uniform upper bound. Squaring the polynomial with the quadrature nodes as roots gives a positive lower witness.](visual_proof/pages/page-5.png)](visual_proof/recovery.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. A slope bound protects mass near a peak while Chebyshev growth outside the interval controls the divisor.](visual_proof/pages/page-6.png)](visual_proof/recovery.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. The scaled sum of two opposing costs has minimum three. One unit interval supplies the lower bound for the exponential mixture.](visual_proof/pages/page-7.png)](visual_proof/recovery.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. The arcsine product density dominates a uniform density. At s equal to one hundredth the outer bounds are 50 over 59 and 163 over 181. The exact four-moment ambiguity remains unknown here.](visual_proof/pages/page-8.png)](visual_proof/recovery.pdf)

</details>

## Build

From notes/C1498 use `make -C visual_proof check` to compare the rebuilt PDF and eight page images with the checked-in files. Use `make -C visual_proof update` to regenerate them together after a source change. The build draws its pinned environment from papers/phasor-moments. This private draft has no public landing page.
