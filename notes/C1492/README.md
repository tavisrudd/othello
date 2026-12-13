# Three missing signs

[Private guide (PDF)](visual_proof/signs.pdf) · [Sign patterns](2026-12-13-patterns.org) · [Binomial algorithm](2026-12-13-binomial.org) · [Worked controls](opus.org) · [Build](#build)

A vibration logger stores three pulses without their signs. The signs were independent with a common unknown bias. Given the same unsigned record each time, which randomization best reproduces the joint distribution?

## Visual companion

The [seven plates](visual_proof/signs.pdf) use total variation to measure the largest error over all biases. A three-row obstruction proves that no decoder can beat 7/12. A fourth test defeats a tempting alternative that passes every row in the obstruction. The last two plates give a lower bound for any number of pulses and show how the decoder works for three. The general sufficiency argument is in the binomial proof.

[![Cover. Two triples of pulses have opposite signs and exactly the same absolute heights.](visual_proof/pages/page-1.png)](visual_proof/signs.pdf)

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

[![Plate 1. Eight patterns group by positive count. The pure negative and fair laws share three of 24 probability units.](visual_proof/pages/page-2.png)](visual_proof/signs.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Multiplying the probabilities of opposite endpoints forces one to be at most one eighth under independent draws.](visual_proof/pages/page-3.png)](visual_proof/signs.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Three laws demand mass in disjoint blocks. At five twelfths overlap the entire decoder budget is used.](visual_proof/pages/page-4.png)](visual_proof/signs.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. A pure outcome supplies enough overlap near the ends. Elsewhere the middle blocks provide the remaining sixth.](visual_proof/pages/page-5.png)](visual_proof/signs.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Shifting one unit in 24 passes three tests but fails at the interior minimum of a cubic.](visual_proof/pages/page-6.png)](visual_proof/signs.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Likelihood ratios order the winning columns. Each count block contributes its maximum mass minus the error.](visual_proof/pages/page-7.png)](visual_proof/signs.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Two changes of the upper envelope give an asymmetric decoder. Reflection and averaging give the symmetric optimum.](visual_proof/pages/page-8.png)](visual_proof/signs.pdf)

</details>

## Build

In visual_proof run `make check` to compare the PDF and its eight 180 dpi pages to a fresh build. Run `make update` to regenerate them. This private draft uses the pinned phasor-moments toolchain. The publication title and landing page remain open.
