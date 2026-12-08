# Ramification and Integral Products of Divisors on Abelian Varieties

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24785809-blue.svg)](https://doi.org/10.5281/zenodo.24785809) · Originally published 2026-12-03 ([10.5281/zenodo.24785810](https://doi.org/10.5281/zenodo.24785810))

Tavis Rudd — December 2026.

Revision **v0.3.0**.

## Read the paper

[Open the paper (PDF)](cm_divisor_threshold.pdf)

A point on a complex abelian variety has degree one. The intersection of as many divisors as the dimension can have degree divisible by a fixed prime for *every* choice of the divisors. Which primes occur, and how much of the integral Hodge lattice do divisors generate on powers?

## Main results

1. For maximal-order real or complex multiplication with the full Hodge group, divided powers of divisors generate the integral Hodge lattice on one variety in every degree. In codimension `k`, the ordinary divisor-product index is divisible by `p` exactly when `k ≥ p` and some ramification index of the real field above `p` is at least `p`.
2. In top degree the index is the content of the polarized field norm. The paper gives valuation bounds that coincide below ramification index `2p`. On powers of simple sextic CM threefolds, six residue-algebra models determine the odd-prime rank losses in codimensions two and three.
3. On every power of the Jacobian of `y² = x⁷ − 1`, divisor products generate the integral Hodge classes of codimension two and three. A computer-assisted calculation of the remaining rank-288 block and integral Fourier duality give algebraicity in every degree on its cube.

## How the proof works

The local divisor forms act on exterior powers of the real order. Their divided powers give the symmetric-tensor action, while ordinary products come from the symmetric-group transfer. A residue point contributes a prime to the index when its stabilizer order is divisible by that prime.

## Proof and evidence

The all-degree threshold, its top-degree bounds and the single-threefold index have proofs in the text. The computations use exact arithmetic. The Jacobian-cube rank is checked both by graded exterior products in the Eisenstein basis and by Pfaffians in the cyclotomic basis. The [verification guide](verification/README.md) gives the replay commands and expected outputs.

The algebraicity of the minimal curve class on the very general principally polarized fourfold with real multiplication by the maximal real subfield of the sixteenth cyclotomic field remains open.

## Verification

With Nix and flakes enabled, run from the repository root:

```sh
nix develop .#manuscript -c make check
nix develop .#manuscript -c ./verification/check.sh --full
```

The first command builds the manuscript, checks its references and replays the short verification. The second reproduces the complete numerical supplement using PARI/GP. The verification guide specifies the resource requirements and expected outputs.

## Files

- [Manuscript source](cm_divisor_threshold.tex) and [sections](sections/)
- [Bibliography](refs.bib)
- [Verification programs and expected results](verification/)
- [Pinned build environment](flake.nix) and [Makefile](Makefile)

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with proof
exploration, literature research, exact computation, verification, and
manuscript drafting and revision. The author checked the resulting arguments,
computations, code, and cited sources, reviewed and edited all AI-assisted
material, and assumes responsibility for all content. The accompanying programs
identify the finite calculations used in the proofs.

## Citation

Tavis Rudd, *Ramification and Integral Products of Divisors on Abelian Varieties*, v0.3.0, December 2026. DOI [10.5281/zenodo.24785809](https://doi.org/10.5281/zenodo.24785809). Cite the revision used for a computation. · Originally published 2026-12-06 ([10.5281/zenodo.24884925](https://doi.org/10.5281/zenodo.24884925))

## License

[Creative Commons Attribution 4.0 International](LICENSE).
