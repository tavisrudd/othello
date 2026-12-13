# Can six power moments identify three paths?

[Private guide (PDF)](visual_proof/radial.pdf) · [Lower bound](lower.org) · [Global proof](upper.org) · [Any path count](uniform.org) · [Exact example](opus.org) · [Inverse](inverse.org) · [Build](#build)

A radio receiver measures power without phase. Three paths arrive with independent uniform directions. Independent centered Gaussian noise can have unequal variances along its two principal axes. Suppose the receiver needs to decide whether even the weakest path contributes more than one power unit on its own.

## Visual companion

Five consecutive population moments can give two fits with opposite answers. In the [eight plates](visual_proof/radial.pdf), hold four observations fixed and follow a curve of fits. The fifth observation turns around. The sixth keeps moving. This separates the two nearby fits. A second argument excludes every distant alternative by counting sign changes and differentiating a quartic.

**Try the decision.** Use the transformed moments from plate 1. Fix the first four at 12, 31/6, 12 and 305/12. These are the values for path powers 1, 2, 3, noise trace 6 and anisotropy 11/12. Raise the fifth from 276/5 by a sufficiently small positive amount. On the two local branches the weakest path falls below one or rises above one. Its side of the threshold agrees with the side of the sixth transformed moment relative to 397/3 − 605/774. This comparison is local to the displayed branches. Global identification from six exact moments does not supply a universal scalar threshold rule.

The [Opus example](opus.org) uses a different threshold of **one half**. Its two exact fits agree through order five. One has a missing path and the other has all three powers above one half. The [inverse procedure](inverse.org) lists candidate fits from exact moments and checks them against the available observations.

The [upper proof](upper.org) includes zero and coincident paths. It determines sorted path powers and unordered noise eigenvalues. The noise orientation is invisible. On bounded sets of these parameters the inverse has a uniform one-sixth Hölder bound for three paths. Uniform sharpness compares **two** fits near zero. The first moment alone bounds the distance to zero itself. No practical sample guarantee follows.

In this private guide “from the paper” refers to the two proof records. For two through seven paths the exact prefix length is the path count plus three. The [separate extension](uniform.org) gives a sufficient prefix for arbitrary path counts. The [lower proof](lower.org) supplies the obstruction for every count from two onward.

[![Cover. An exact quadratic in the local coordinate meets the same fifth-moment level at two opposite points.](visual_proof/pages/page-1.png)](visual_proof/radial.pdf)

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

[![Plate 1. Three vectors and a Gaussian displacement give the squared power H. The trace enters once and anisotropy enters even orders.](visual_proof/pages/page-2.png)](visual_proof/radial.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Path velocities five, minus two and one third preserve the first four observations. The fifth has positive curvature and the sixth has positive slope.](visual_proof/pages/page-3.png)](visual_proof/radial.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Equal fifth moments straddle the minimum. The two weakest path powers lie on opposite sides of one.](visual_proof/pages/page-4.png)](visual_proof/radial.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The signed count of powers above a moving threshold changes sign at most twice. One root per change makes the product nonnegative.](visual_proof/pages/page-5.png)](visual_proof/radial.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The noise contribution alternates signs in even degrees. Two degrees remain for a repeated linear factor.](visual_proof/pages/page-6.png)](visual_proof/radial.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Four real roots give three and then two distinct real roots under directional derivatives, forcing the quadratic to change sign.](visual_proof/pages/page-7.png)](visual_proof/radial.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. A gap in sorted powers forces a positive integral. An eighth-degree sign test extends the proof through seven paths.](visual_proof/pages/page-8.png)](visual_proof/radial.pdf)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Trimming both ends leaves half the gap. Scaling two fits together shrinks the sixth moment difference by the sixth power of the scale.](visual_proof/pages/page-9.png)](visual_proof/radial.pdf)

</details>

## Build

From notes/C1501 run `make -C visual_proof check` to compare the rebuilt PDF and nine PNGs with the checked-in files. Use `make -C visual_proof update` to regenerate them together. The pinned environment comes from papers/phasor-moments. No public landing page exists for this private draft.
