# Can the last reading help choose the next?

[Private guide (PDF)](visual_proof/recovery.pdf) · [Fixed settings](proof.org) · [Adaptive sampling](adaptive.org) · [Long intervals](log-grid.org) · [Build](#build)

An instrument measures a mixture of decaying signals at settings 1 and 16. What can we guarantee about its reading at 4? Two different mixtures force a relative error of at least 9/41. A linear combination of the readings meets that bound.

## Visual companion

The [eight plates](visual_proof/recovery.pdf) ask whether a deterministic instrument can do better by choosing its next setting from earlier answers. The target set is known in advance. Each new setting returns an exact Stieltjes value, and repeat visits return successive signed Taylor coefficients. The guarantee covers every target simultaneously, over positive measures of unrestricted total weight with a finite positive reading at 1. The argument gives no lower bound for noisy or randomized measurements or known mass lists. Private proof draft.

[![Cover. Two mixtures agree at 1 and 16 but predict different readings at 4.](visual_proof/pages/page-1.png)](visual_proof/recovery.pdf)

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

[![Plate 1. Discounting a unit exponential by another unit exponential halves its area.](visual_proof/pages/page-2.png)](visual_proof/recovery.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Splitting rate 4 between zero and a growing rate forces relative error at least 9 over 41.](visual_proof/pages/page-3.png)](visual_proof/recovery.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. The residual for one rate touches the error bounds three times, including its limit at infinity.](visual_proof/pages/page-4.png)](visual_proof/recovery.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Equal distances on the imaginary axis bound the residual for any list of settings.](visual_proof/pages/page-5.png)](visual_proof/recovery.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The reference replies fix one path. Opposite perturbations agree at every visited setting.](visual_proof/pages/page-6.png)](visual_proof/recovery.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. The imaginary diameter of a semicircle gives a positive density realizing each perturbation.](visual_proof/pages/page-7.png)](visual_proof/recovery.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. A fixed copy of the reference path matches the adaptive worst-case guarantee.](visual_proof/pages/page-8.png)](visual_proof/recovery.pdf)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Each reading contributes area pi squared. A padded grid matches the leading count.](visual_proof/pages/page-9.png)](visual_proof/recovery.pdf)

</details>

## Build

Run `make -C notes/C1497/visual_proof check` from the workspace root to reproduce and compare the PDF and all page images. The local build uses the existing manuscript TeX environment. See [the private plan and checks](guide.org).
