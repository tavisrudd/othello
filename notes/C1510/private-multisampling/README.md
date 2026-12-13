# Private Simulation of Product Laws from a Known Law or an Observed Sample

[Manuscript](../private-multisampling.pdf) · [Visual guide](visual_proof/simulation.pdf)

How much privacy budget does a simulator need when it has to learn the law it must reproduce? The sampler protects its whole input. The error measures the joint distribution of the entire release after averaging over observations.

## Visual companion

Why does one ball break into shells? The [private guide](visual_proof/simulation.pdf) follows the cap on the local density through Gaussian smoothing. For a fixed alphabet, as input and output lengths grow at a fixed ratio, the optimum changes shape as soon as that ratio exceeds one. The final bounds concern this limit.

[![Cover. A ball and a schematic set of rings represent local noise before smoothing at input ratios one and above one.](visual_proof/pages/page-1.png)](visual_proof/simulation.pdf)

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

[![Plate 1. A common privacy floor and cap permit 89 percent overlap for a two-draw example.](visual_proof/pages/page-2.png)](visual_proof/simulation.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. The simulator pays for the height before smoothing and earns overlap afterward.](visual_proof/pages/page-3.png)](visual_proof/simulation.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Filling to the cap above the threshold and leaving the rest empty eliminates both shaded losses.](visual_proof/pages/page-4.png)](visual_proof/simulation.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. A proposed last radius would leave the entire distant tail underfilled, forcing positive density beyond the cutoff.](visual_proof/pages/page-5.png)](visual_proof/simulation.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The two translated strips bound the integral of the middle strip across the corner.](visual_proof/pages/page-6.png)](visual_proof/simulation.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. The horizontal distance between equal-overlap crossings measures the extra log budget.](visual_proof/pages/page-7.png)](visual_proof/simulation.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Successive column sums of the Gaussian transition table test centered balls on a fixed grid.](visual_proof/pages/page-8.png)](visual_proof/simulation.pdf)

</details>

## Private build

From notes/C1510/private-multisampling run `make -C visual_proof check` to rebuild and compare the PDF and eight pages. Use `make -C visual_proof update` after editing.
