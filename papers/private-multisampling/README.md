# Private Simulation of Product Laws from a Known Law or an Observed Sample

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25167005-blue.svg)](https://doi.org/10.5281/zenodo.25167005) · Originally published 2026-12-13 ([10.5281/zenodo.25167006](https://doi.org/10.5281/zenodo.25167006))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/private-multisampling/main.pdf) · [Visual guide](https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf) · [TeX source](main.tex) · [Build](#building-the-paper)

How much privacy budget does it cost to simulate a product law
when the simulator learns its parameter from a sample?
We require the release probabilities under any two inputs to agree
within a factor $e^\epsilon$ and measure total variation on the
entire release. For $N$ categorical outputs on a fixed alphabet of
$d+1$ letters, we determine the constant following
$(d/2)\log N$ in the minimum budget for fixed error, both for a
known law and for $n$ observations with $n/N\to C\ge 1$ finite.
In the sample model a density bound applies before Gaussian
smoothing by the observation error. The unique optimal local
component is constant on a ball at $C=1$. For every $C>1$ its
support has infinitely many radial shells. The extra budget over
knowing the law decreases strictly with $C$ and is of order
$1/C$ as $C$ grows after the proportional limit.

## Visual companion

Why does one ball break into shells? The [visual guide](https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf) follows the cap on the local density through Gaussian smoothing. For a fixed alphabet, as input and output lengths grow at a fixed ratio, the optimum changes shape as soon as that ratio exceeds one. The final bounds concern this limit.

[![Cover. A ball and a schematic set of rings represent local noise before smoothing at input ratios one and above one.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=8"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
</p>

<details>
<summary><strong>Show or hide all 7 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. A common privacy floor and cap permit 89 percent overlap for a two-draw example.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. The simulator pays for the height before smoothing and earns overlap afterward.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Filling to the cap above the threshold and leaving the rest empty eliminates both shaded losses.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. A proposed last radius would leave the entire distant tail underfilled, forcing positive density beyond the cutoff.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The two translated strips bound the integral of the middle strip across the corner.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. The horizontal distance between equal-overlap crossings measures the extra log budget.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Successive column sums of the Gaussian transition table test centered balls on a fixed grid.](visual_proof/pages/page-8.png)](https://tavisrudd.github.io/private-multisampling/visual_proof/simulation.pdf#page=8)

</details>

## Building the paper

With Nix flakes enabled, run `make check` in this directory to rebuild
in a temporary directory and compare the PDF byte for byte. Run
`make update` to regenerate the tracked PDF.

Run `make -C visual_proof check` to verify the guide and all eight page
images. Run `make -C visual_proof update` to regenerate them.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Private Simulation of Product Laws from a Known Law or an Observed Sample*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
