# Sharp Mean Leakage Costs for Transversal Logical Gates

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25219786-blue.svg)](https://doi.org/10.5281/zenodo.25219786) · Originally published 2026-12-15 ([10.5281/zenodo.25219787](https://doi.org/10.5281/zenodo.25219787))

Tavis Rudd · December 2026

[Preprint (PDF)](main.pdf) · [TeX source](main.tex)

A fixed sum of one-site Hamiltonians implements a logical Pauli $Z$ in unit time. How small can the mean leakage be under a bound on its peak? We optimize over codes of distance at least $d$ and generators of half spectral width at most $L$. As $d$ and $L/d$ tend to infinity, the minimum worst-input mean is asymptotic to $\pi d/L$. Achieving it forces a peak twice as large. Minimizing the peak instead makes both costs asymptotic to $\pi^2d/(2L)$. We prove that the full limiting tradeoff is a linear optimization problem for measures on a circle. Its boundary touches a smooth lower bound at every regular polygon and has a periodic fourth-order correction near the minimum peak. We also determine the second term of the minimum mean uniformly over the relative growth rates.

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
