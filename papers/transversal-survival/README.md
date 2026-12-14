# Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25213164-blue.svg)](https://doi.org/10.5281/zenodo.25213164) · Originally published 2026-12-14 ([10.5281/zenodo.25213165](https://doi.org/10.5281/zenodo.25213165))

Tavis Rudd · December 2026

[Working note (PDF)](transversal_survival.pdf) · [TeX source](transversal_survival.tex)

Can a continuous transversal implementation keep some encoded input close to the code at each instant, even if the input may change? We prove that for qubit stabilizer codes with bounded check weight and incidence, every continuous transversal path between distinct exact logical actions has a common time when the survival probability of every input is exponentially small in the code distance. The partition into bounded-size sites is fixed. We approximate products of rotated code projectors to show that short physical identities still give nearly scalar products after compression. The exponential scale is optimal. For products of single-qubit gates we determine the exact optimum for each logical Pauli on cubical tori.

## What survives?

Survival is the probability that a test of the original code space accepts. Even if we choose a different input at each instant to maximize that probability, it must become exponentially small at some point. The bound allows degenerate codes and paths of arbitrary length. There is no intermediate recovery.

On a square torus of side L with one-qubit gates, the best achievable minimum survival is $2^{1-L}$ for odd L and $2^{2-L}$ for even L. A simultaneous rotation along a logical string attains it. The upper bound comes from the requirement that parallel logical measurements agree.

## Proofs

- [Local tests, products of projections and the distance bound](relations.tex)
- [Exact survival from parallel representatives and applications to cubical tori](arrays.tex)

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
