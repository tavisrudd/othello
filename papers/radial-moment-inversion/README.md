# Sharp Radial Moment Counts for Planar Random Walks with Unknown Gaussian Noise

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25167016-blue.svg)](https://doi.org/10.5281/zenodo.25167016) · Originally published 2026-12-13 ([10.5281/zenodo.25167017](https://doi.org/10.5281/zenodo.25167017))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/radial-moment-inversion/main.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf) · [TeX source](main.tex) · [Build](#building-the-paper)

Can the distance from the origin determine both the steps of a
random walk and the noise added to its endpoint?
We consider Pearson's planar random walk with at most $n$ steps of fixed
unknown lengths and independent uniform directions, perturbed by
independent centered Gaussian noise of unknown covariance. For
$2\le n\le 7$ the first $n+3$
moments of squared distance determine the squared lengths and
covariance eigenvalues, including zeros and repetitions. One fewer
moment leaves two regular solutions on an open set. On bounded
boxes the inverse is uniformly Hölder with exponent $1/(n+3)$.
The same count suffices for suitably chosen bounded Stieltjes
readings. On boxes containing a relative neighborhood of zero
the exponent is sharp and deterministic adaptive queries cannot
reduce the count when each query chooses a positive Stieltjes
setting or requests the next moment starting at order one.
On these boxes the minimax expected parameter error from $N$
independent squared distances has order $N^{-1/(2(n+3))}$.
For every $n\ge 2$ a univariate algorithm lists all candidates
from $n+3$ moments. A prefix of $n+O(\log n)$ moments suffices
for uniqueness.

## Visual companion

Can a receiver tell whether its weakest path exceeds a power threshold from measurements that discard phase? The [visual guide](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf) starts with three paths. Follow the two nearby fits that agree through five moments and see why a sixth rules out every competing triple. The last three plates treat longer walks, bounded readings, adaptive queries and the cost of estimating the parameters from a sample.

**Two different thresholds.** The guide compares three strictly positive path powers with a threshold of **one**. The [pair in Section 2.1](coordinates.tex) of the paper uses **one half**. One of those walks has a missing step and the other has all three powers above one half. A single bounded statistic can distinguish this prescribed pair at population precision. Identifying an unknown walk requires the general argument.

**Try the decision.** Use the transformed moments from plate 1. Fix the first four at 12, 31/6, 12 and 305/12. These are the values for path powers 1, 2, 3, noise trace 6 and anisotropy 11/12. Raise the fifth from 276/5 by a sufficiently small positive amount. On the two local branches the weakest path falls below one or rises above one. Its side of the threshold agrees with the side of the sixth transformed moment relative to 397/3 − 605/774. This comparison is local to the displayed branches. Global identification from six exact moments does not supply a universal scalar threshold rule.

[![Cover. An exact quadratic in the local coordinate meets the same fifth-moment level at two opposite points.](visual_proof/pages/page-01.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=2"><img src="visual_proof/pages/page-02.png" width="70" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=3"><img src="visual_proof/pages/page-03.png" width="70" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=4"><img src="visual_proof/pages/page-04.png" width="70" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=5"><img src="visual_proof/pages/page-05.png" width="70" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=6"><img src="visual_proof/pages/page-06.png" width="70" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=7"><img src="visual_proof/pages/page-07.png" width="70" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=8"><img src="visual_proof/pages/page-08.png" width="70" alt="Go to proof plate 7"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=9"><img src="visual_proof/pages/page-09.png" width="70" alt="Go to proof plate 8"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=10"><img src="visual_proof/pages/page-10.png" width="70" alt="Go to proof plate 9"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=11"><img src="visual_proof/pages/page-11.png" width="70" alt="Go to proof plate 10"></a>
<a href="https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=12"><img src="visual_proof/pages/page-12.png" width="70" alt="Go to proof plate 11"></a>
</p>

<details>
<summary><strong>Show or hide all 11 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Three vectors and a Gaussian displacement give the squared power H. The trace enters once and anisotropy enters even orders.](visual_proof/pages/page-02.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Path velocities five, minus two and one third preserve the first four observations. The fifth has positive curvature and the sixth has positive slope.](visual_proof/pages/page-03.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Equal fifth moments straddle the minimum. The two weakest path powers lie on opposite sides of one.](visual_proof/pages/page-04.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The signed count of powers above a moving threshold changes sign at most twice. One root per change makes the product nonnegative.](visual_proof/pages/page-05.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The noise contribution alternates signs in even degrees. Two degrees remain for a repeated linear factor.](visual_proof/pages/page-06.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Four real roots give three and then two distinct real roots under directional derivatives, forcing the quadratic to change sign.](visual_proof/pages/page-07.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. A gap in sorted powers forces a positive integral. An eighth-degree sign test extends the proof through seven paths.](visual_proof/pages/page-08.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=8)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Trimming both ends leaves half the gap. Scaling two fits together shrinks the sixth moment difference by the sixth power of the scale.](visual_proof/pages/page-09.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=9)

<a id="proof-plate-9" name="proof-plate-9"></a><a name="user-content-proof-plate-9"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 9. Increasing the trial power sum fills the missing coefficients with alternating signs. At eight steps eleven moments give a finite list and fifteen suffice for uniqueness.](visual_proof/pages/page-10.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=10)

<a id="proof-plate-10" name="proof-plate-10"></a><a name="user-content-proof-plate-10"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 10. Distinct positive settings form an invertible scaled Vandermonde matrix. A pair giving identical replies forces the same choices by a deterministic rule.](visual_proof/pages/page-11.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=11)

<a id="proof-plate-11" name="proof-plate-11"></a><a name="user-content-proof-plate-11"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 11. With three steps the inverse exponent one sixth converts the reading error rate into a parameter error exponent of one twelfth. Matching early moments gives the lower bound.](visual_proof/pages/page-12.png)](https://tavisrudd.github.io/radial-moment-inversion/visual_proof/radial.pdf#page=12)

</details>

## Building the paper

With Nix flakes enabled, run `make check` in this directory to rebuild
in a temporary directory and compare the PDF byte for byte. Run
`make update` to regenerate the tracked PDF.

Run `make -C visual_proof check` to verify the guide and all twelve page
images. Run `make -C visual_proof update` to regenerate them.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Sharp Radial Moment Counts for Planar Random Walks with Unknown Gaussian Noise*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
