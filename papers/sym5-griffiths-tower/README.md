# An Infinite-Dimensional Griffiths Group on the Fifth Power of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886193-blue.svg)](https://doi.org/10.5281/zenodo.24886193)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_griffiths_tower.pdf) · [TeX source](sym5_griffiths_tower.tex) · [Verification guide](verification/README.md)

**We prove that the symmetric-fifth summand of the rational Griffiths group of the fifth power of the elliptic curve $`176\mathrm{c}2`$ is infinite-dimensional over each of the base fields $`\overline{\mathbf Q}`$ and $`\mathbf C`$.** We construct independent codimension-three cycles at depths $`3,6,9,\ldots`$ in a tower of $`3`$-isogenies. The depth-$`N`$ cycle is defined over a field of degree at most $`2\cdot3^N`$ with solvable Galois closure.

One prime over 23 sees the nonzero integral Abel–Jacobi class of the original Fano cycle. At a second prime the root curve has 493 points over the quadratic residue field and the local cohomology group vanishes. A Galois element fixing the earlier cycles exchanges the primes and moves the new class. Products of homologically trivial cycles on $`E^3`$ with divisors have zero Abel–Jacobi image in this summand, so the classes do not arise from cycles on $`E^3`$ in this way.

## Arithmetic verification

The four kinds of check below give different assurances. Imported inputs come from [Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve](https://doi.org/10.5281/zenodo.24802771), cited at version v0.6.0; the dependency table of the manuscript lists them.

| Claim                                                                  | Status                                                     | How to check                                     |
|------------------------------------------------------------------------|------------------------------------------------------------|--------------------------------------------------|
| Return chain 9, 1, 13, 9; root-model counts 21, 21, 27                 | exact computation in this package, with a second route     | `bash verification/replay.sh`                    |
| Sibling count 493 over the field of 529 elements; no invariants mod 7  | exact computation in this package, with a second route     | `bash verification/replay.sh`                    |
| Finite inputs of the 3-adic image (counts at 7, 13; roots mod 13)      | exact computation in this package                          | `bash verification/replay.sh`                    |
| Mod-seven image of 176c2; local, tower and independence arguments      | proved in the manuscript                                   | reading                                          |
| Arithmetic from the two raw detector rows to the point (0,6)           | displayed in the manuscript, not in this package           | by hand                                          |
| Raw detector rows and smoothness at the markings modulo 23             | exact computer enumeration in the cited paper              | that paper's verification package                |
| Fano cycle construction and the detector theorem                       | proved in the cited paper                                  | reading that paper                               |
| Statement map, import registry, abstract and README ledes              | source consistency only, no mathematics                    | `make check`                                     |
| Published PDF equals a clean build of the sources                      | build reproducibility only                                 | `make release-check`                             |

The replay re-enumerates nothing from the cited paper: it neither recomputes the raw detector rows nor proves the detector identity.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *An Infinite-Dimensional Griffiths Group on the Fifth Power of an Elliptic Curve*, December 2026, DOI
[10.5281/zenodo.24886193](https://doi.org/10.5281/zenodo.24886193). The repository
is `tavisrudd/sym5-griffiths-tower` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
