# Sharp Mean Leakage Costs for Transversal Logical Gates

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25219786-blue.svg)](https://doi.org/10.5281/zenodo.25219786) · Originally published 2026-12-15 ([10.5281/zenodo.25219787](https://doi.org/10.5281/zenodo.25219787))

Tavis Rudd · December 2026

[Preprint (PDF)](https://tavisrudd.github.io/transversal-leakage-cost/main.pdf) · [TeX source](main.tex) · [Visual guide (PDF)](https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf)

A fixed sum of one-site Hamiltonians implements a logical Pauli $Z$ in unit time. How small can the mean leakage be under a bound on its peak? We optimize over codes of distance at least $d$ and generators of half spectral width at most $L$. As $d$ and $L/d$ tend to infinity, the minimum worst-input mean is asymptotic to $\pi d/L$. Achieving it forces a peak twice as large. Minimizing the peak instead makes both costs asymptotic to $\pi^2d/(2L)$. We prove that the full limiting tradeoff is a linear optimization problem for measures on a circle. Its boundary touches a smooth lower bound at every regular polygon and has a periodic fourth-order correction near the minimum peak. We also determine the second term of the minimum mean uniformly over the relative growth rates.

## Visual companion

Why does a test at the worst time cost more than a test at a random time?
The [six-plate guide](https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf) starts with a distance-two code,
follows the two optimal measures around the circle and magnifies the gap
between polygon contacts on the limiting budget curve. The last plate returns
to the charge grid to recover the second term of the minimum mean.

[![Cover. A distance-two code has mean leakage one half and peak one for a particular logical state.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="128" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="128" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="128" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="128" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="128" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="128" alt="Go to proof plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Equal masses at charges zero and two match the first moment of charge one but cancel at the midpoint of the gate.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Folding the tails modulo pi preserves cosine tests and the squared sinc lift interpolates their deficits linearly.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. The minimum mean forces alternating deficits two and zero while the minimum peak requires a constant pi over two in the joint limit.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Two nonzero triangle weights attain the product bound and the limiting budget curve meets its smooth lower bound at integer polygons.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Rounding a frequency to its two neighbours gives a variance whose phase survives fourth-order magnification after the joint limit.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Unfolding the alternating tails restores the collision squares and yields a correction of minus eleven twelfths times the squared leakage scale.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/transversal-leakage-cost/visual_proof/leakage.pdf#page=7)

</details>

## What the test time costs

A gate can act exactly on the code at the end while leaving the code almost entirely halfway through. If a test time is chosen uniformly and the input is fixed in advance, the mean is the chance that the test fails. We optimize that chance over the code design too. In the joint limit, a mean-optimal design has peak leakage asymptotic to twice its mean. Its peak is therefore $4/\pi$ times the smallest achievable peak to leading order. A designer who must tolerate either test can use the budget curve to decide which pairs of bounds are possible.

## Reading the proof

- [The spectral reduction](laws.tex) turns the two logical signs into even and odd charges. Encoded labels let a physical code realize both distributions even when their largest atoms occupy adjacent charges.
- [The sharp cost](cost.tex) comes from balancing those two atoms with small tails. A polynomial separates the atoms. A linear program shows how cheaply the tails can compensate.
- [The circle criterion](circle.tex) lifts a measure back to a code, correcting all the required moments and controlling every test time.
- [Finite bounds](frontier.tex) certify the limiting cost at intermediate budgets. [The fourth-order term](oscillation.tex) describes the gap between regular polygons.
- [The second term of the mean](second.tex) comes from the distribution of the small atoms. [Rounding the contacts](contacts.tex) treats grids fine enough to resolve the pointwise derivative constant.
- At the minimum feasible budget, the distributions are forced by finite differences. As both $d$ and $L/d$ tend to infinity, asymptotically mean-optimal laws concentrate at neighbouring charges near the middle of the rescaled grid.

## Related work

[Sharp Product Bounds under Limited Independence and a Distance-Five Threshold for Quantum Codes](https://github.com/tavisrudd/limited-independence-leakage) develops the encoded labels used here for pure codes. [Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes](https://github.com/tavisrudd/transversal-survival) asks what happens at the worst instant on a fixed code. Here the generator stays constant in time, and the code can vary with the budget.

## Build

With Nix flakes enabled, run `make check` to rebuild and compare the PDF byte for byte.

Run `make guide-update` to regenerate the guide and its page images.
Run `make guide-check` to rebuild them in isolation and compare the PDF and all PNGs byte for byte.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Sharp Mean Leakage Costs for Transversal Logical Gates*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
