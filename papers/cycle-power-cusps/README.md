# Rational Cusps of Lovász Theta for Powers of Cycles

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25221680-blue.svg)](https://doi.org/10.5281/zenodo.25221680) · Originally published 2026-12-15 ([10.5281/zenodo.25221681](https://doi.org/10.5281/zenodo.25221681))

Tavis Rudd · December 2026

[Read the paper](https://tavisrudd.github.io/cycle-power-cusps/main.pdf) · [Source](main.tex) · [Visual guide](https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf)

Join two distinct vertices of a cycle of length $p$ when their cyclic distance is less than $b$. We prove that the Lovász number, as a function of $p/b$, has a vertical left tangent and a horizontal right tangent at every reduced rational $a/c>2$. The changes from the left and right have respective powers $1-2/a$ and $1+2/a$, with explicit positive magnitudes. The two powers come from the displacement of one progression of zeros in the exact formula for theta. On the circle with closed adjacency radius $c/a$, we determine the optimal finite sampling error. The best value eventually stays constant for exactly $a$ consecutive sample sizes at a time.

## Visual companion

Why does one more point sometimes buy nothing? Follow a pentagon through the two lists of zeros and the Fourier integral, then use a ruler to decide which regular grid is optimal. The five plates trace both one-sided laws for Lovász theta. [Open the illustrated proof guide](https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf).

[![Cover. The pentagon gains all five chords when distance two is included.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="150" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="150" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="150" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="150" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="150" alt="Go to proof plate 5"></a>
</p>

<details>
<summary><strong>Show or hide all 5 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Ring the first grid point past two fifths on grids of five, seven and twelve points.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Reflect the two lists of zeros and see one progression move by a signed fifth.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Slide a unit window off a sine power and integrate the lost mass.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Dividing the left and right powers by the change in ratio gives infinite and zero limiting slopes.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. At most sixteen points are available. Cross multiplication rules out any improvement over the twelve-point grid.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/cycle-power-cusps/visual_proof/guide.pdf#page=6)

</details>

Run `make guide-update` to regenerate the guide and page images. Run `make guide-check` to rebuild in isolation and compare the PDF and every page byte for byte. This check also runs in `make check`.

## Why the direction matters

Near the pentagon ratio 5/2, halving a small change in the ratio multiplies the loss from below by about $2^{-3/5}$ and the gain from above by about $2^{-7/5}$. For closed adjacency radius 2/5, the best large regular samples have sizes 2 modulo 5. Even placing points freely cannot beat the last such grid within budget.

Section 1 relates theta to the periodic Turán constant. Section 2 derives the two powers. Sections 3 and 4 treat sampling and the small-support limit. The estimates concern theta alone and give no corresponding rate for Shannon capacity.

## Build

Run `make check` with Nix flakes enabled to compare a clean build with the included PDF.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Rational Cusps of Lovász Theta for Powers of Cycles*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
