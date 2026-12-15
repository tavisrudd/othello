# Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25213164-blue.svg)](https://doi.org/10.5281/zenodo.25213164) · Originally published 2026-12-14 ([10.5281/zenodo.25213165](https://doi.org/10.5281/zenodo.25213165))

Tavis Rudd · December 2026

[Working note (PDF)](transversal_survival.pdf) · [TeX source](transversal_survival.tex)

How much of an encoded state can survive a change of logical action by transversal gates? For qubit stabilizer codes with bounded check weight and incidence, every continuous transversal path between distinct exact logical actions has a common time when every input has exponentially small survival in the code distance. The partition into bounded-size sites is fixed. If we observe only the ends of discrete updates, the controlling distance is the fewest extra sites needed to make an allowed update set an uncorrectable erasure. We prove matching exponential bounds for the best choice of endpoints, independently of the number of updates. For a prescribed logical Pauli, we track which targets can be generated at each distance. The bounds match in exponential scale when the distance needed to generate the target does not exceed the code distance. The proof separates the actions on logical observables by approximating products of rotated code projectors. For single-qubit products on cubical tori we determine exact optima for prescribed logical Paulis along continuous paths and for discrete updates satisfying an alignment condition.

## What survives?

Survival is the probability that a test of the original code space accepts. Even if we choose a different input at each instant to maximize that probability, it must become exponentially small at some point. The bound allows degenerate codes and paths of arbitrary length. There is no intermediate recovery.

For continuous paths of single-qubit gates between distinct exact logical actions on a square torus of side L, the best achievable minimum survival is $2^{1-L}$ for odd L and $2^{2-L}$ for even L. A simultaneous rotation along a logical string attains it. The upper bound comes from the requirement that parallel logical measurements agree.

## What can happen between observations?

An update changes the gates on a chosen set of sites at once. On a square torus, a column of horizontal edges can carry a logical operation in one step. A diagonal of the same size also touches every row. Yet even with arbitrarily many diagonal updates and single-qubit changes, every implementation of a nontrivial logical action must pass through a vertex where almost no probability survives on any input as the side length grows.

For a prescribed logical Pauli, start with the logical Paulis supported by one allowed update. Add one extra site to the budget at a time and close the available operations under products. The first budget that generates the target controls the exponential cost up to the code distance. For aligned arrays the exact answer is within a factor of two of the construction even beyond that distance.

## Proofs

- [Local tests, products of projections and the distance bounds](relations.tex)
- [Exact survival from parallel representatives and applications to cubical tori](arrays.tex)
- [Discrete optima, finite attainment and the column versus diagonal example](finite.tex)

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

Tavis Rudd, *Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
