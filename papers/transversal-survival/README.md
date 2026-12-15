# Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25213164-blue.svg)](https://doi.org/10.5281/zenodo.25213164) · Originally published 2026-12-14 ([10.5281/zenodo.25213165](https://doi.org/10.5281/zenodo.25213165))

Tavis Rudd · December 2026

[Working note (PDF)](transversal_survival.pdf) · [TeX source](transversal_survival.tex)

How much of a quantum code survives a transversal implementation of a logical gate? We prove that every continuous path of products on fixed bounded sites between distinct exact logical actions on a qubit stabilizer LDPC code has a common time of exponentially small survival in the code distance for all inputs. For a prescribed logical Pauli the distance needed to generate it can be much larger. We prove matching exponential bounds at this larger scale when survival is required on every input at every observed step, for arbitrary families of allowed updates. If each site is correctable, a positive fraction of the logical dimensions must be lost together. Yet a fixed encoded qubit can fare exponentially better, even on codes with the same distances for generating every logical Pauli. The proof compares products of rotated code projections that differ in one gate.

## What survives?

Survival is the probability that a test of the original code space accepts. Even if we choose a different input at each instant to maximize that probability, it must become exponentially small at some point. The bound allows degenerate codes and paths of arbitrary length. There is no intermediate recovery.

For continuous paths of single-qubit gates between distinct exact logical actions on a square torus of side L, the best achievable minimum survival is $2^{1-L}$ for odd L and $2^{2-L}$ for even L. A simultaneous rotation along a logical string attains it. The upper bound comes from the requirement that parallel logical measurements agree.

## What can happen between observations?

An update changes the gates on a chosen set of sites at once. On a square torus, a column of horizontal edges can carry a logical operation in one step. A diagonal of the same size also touches every row. Yet even with arbitrarily many diagonal updates and single-qubit changes, every implementation of a nontrivial logical action must pass through a vertex where almost no probability survives on any input as the side length grows.

For a prescribed logical Pauli, start with the logical Paulis supported by one allowed update. Add one extra site to the budget at a time and close the available operations under products. The first budget that generates the target controls the exponential cost up to the code distance. For aligned arrays the exact answer is within a factor of two of the construction even beyond that distance.

## A prescribed target

If every input must have a good chance of passing at every observation, the full target budget controls the exponential cost even beyond the code distance. If we can choose the input, two codes with identical budgets for every logical Pauli can have exponentially different costs. The distinction persists when one fixed two-dimensional input space has to survive the entire implementation.

## Proofs

- [Local tests, products of projections and the distance bounds](relations.tex)
- [Prescribed targets and uniform survival](targets.tex)
- [How many dimensions are lost together](fractions.tex)
- [One logical qubit and localized spectator qubits](spectators.tex)
- [Equal Pauli budgets and different survival probabilities](cylinders.tex)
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
