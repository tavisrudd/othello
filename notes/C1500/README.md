# Where should the extra bits go?

[Private guide (PDF)](visual_proof/precision.pdf) · [Sampling model and common precision](proof.org) · [Variable precision](variable.org) · [Endpoint cost](endpoint.org) · [Control for Opus](control.org) · [Build](#build)

You choose where to measure a positive Stieltjes transform and how precise each reply must be. You can revise both choices after every reading. Could one exceptionally precise reading buy the accuracy of many smaller upgrades?

## Visual companion

The [nine plates](visual_proof/precision.pdf) follow the lower bound on total requested bits. With 33 low Fourier modes and 34 retained readings, which eight pairs of frequencies expose the shortage of dimensions? This is a private supplemental guide to a proof draft. The analytic constructions in V1–V2, E1 and the matching upper estimate U are used as inputs. No public landing page exists for this draft.

The charge covers deterministic simultaneous relative prediction with adversarial errors, free scale and unrestricted total mass. It leaves out arithmetic and setting precision. The endpoint term is bounded above and below by constant multiples of the square of the requested output precision, up to an additive error of order the leading sample count.

[![Cover. Eight readings receive one extra bit each or a single reading receives all eight.](visual_proof/pages/page-01.png)](visual_proof/precision.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-02.png" width="80" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-03.png" width="80" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-04.png" width="80" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-05.png" width="80" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-06.png" width="80" alt="Go to proof plate 5"></a>
<a href="#user-content-proof-plate-6"><img src="visual_proof/pages/page-07.png" width="80" alt="Go to proof plate 6"></a>
<a href="#user-content-proof-plate-7"><img src="visual_proof/pages/page-08.png" width="80" alt="Go to proof plate 7"></a>
<a href="#user-content-proof-plate-8"><img src="visual_proof/pages/page-09.png" width="80" alt="Go to proof plate 8"></a>
<a href="#user-content-proof-plate-9"><img src="visual_proof/pages/page-10.png" width="80" alt="Go to proof plate 9"></a>
</p>

<details>
<summary><strong>Show or hide all 9 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. A common sequence of replies defeats any deterministic choice of precisions if two admissible target intervals are disjoint.](visual_proof/pages/page-02.png)](visual_proof/precision.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. One log window covers the whole circle. A reading below the requested output precision cannot detect the hidden unit ripple.](visual_proof/pages/page-03.png)](visual_proof/precision.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Removing the 33 forced low modes leaves at most one independent high direction from 34 retained readings.](visual_proof/pages/page-04.png)](visual_proof/precision.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Reversing and conjugating the coefficients moves the leading one into the constant term and preserves modulus at every reading.](visual_proof/pages/page-05.png)](visual_proof/precision.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The inverse corner controls the omitted pivots so a weighted average can price all inputs at once.](visual_proof/pages/page-06.png)](visual_proof/precision.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Starting at seven and shifting down by at most 23 leaves every frequency inside the band from minus 16 to 16.](visual_proof/pages/page-07.png)](visual_proof/precision.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Reflected phases give a sine sum. The weighted high trace stays bounded while the low harmonic sum grows.](visual_proof/pages/page-08.png)](visual_proof/precision.pdf)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Taking the geometric mean as cutoff forces extra bits unless the extra readings already pay that cost.](visual_proof/pages/page-09.png)](visual_proof/precision.pdf)

<a id="proof-plate-9" name="proof-plate-9"></a><a name="user-content-proof-plate-9"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 9. A taper suppresses readings outside the window and disjoint costs reserve a portion of the bill for endpoints.](visual_proof/pages/page-10.png)](visual_proof/precision.pdf)

</details>

## Build

From this directory run `make -C visual_proof update` to regenerate the PDF and 180 dpi PNGs. Run `make -C visual_proof check` to rebuild in isolation and compare the PDF and the entire page set. Both use the pinned phasor-moments typesetting environment in the private checkout.
