# An Infinite-Dimensional Griffiths Group on the Fifth Power of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886193-blue.svg)](https://doi.org/10.5281/zenodo.24886193)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_griffiths_tower.pdf) · [TeX source](sym5_griffiths_tower.tex) · [Verification guide](verification/README.md)

**We prove that the symmetric-fifth summand of the rational Griffiths group of the fifth power of the non-CM elliptic curve $`176\mathrm{c}2`$ is infinite-dimensional over each of the base fields $`\overline{\mathbf Q}`$ and $`\mathbf C`$.** We construct independent codimension-three cycles at depths $`3,6,9,\ldots`$ in a tower of $`3`$-isogenies. The depth-$`N`$ cycle is defined over a field of degree at most $`2\cdot3^N`$ with solvable Galois closure.

One prime over 23 sees the nonzero integral Abel–Jacobi class of the original Fano cycle. This nonzero value is imported from the companion paper cited below, where it rests on a detector theorem and an exact computer enumeration. At a second prime the root curve has 493 points over the quadratic residue field and the local cohomology group vanishes. A Galois element fixing the earlier cycles exchanges the primes and moves the new class. Correspondences from $`E^m`$ with $`m\le4`$ carry homologically trivial cycles to classes with zero Abel–Jacobi image in this summand, so the span of the new classes meets the images of homologically trivial cycles on lower powers of the curve only in zero.

## Arithmetic verification

The four kinds of check below give different assurances. Imported inputs come from [Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve](https://doi.org/10.5281/zenodo.24802771), cited at version v0.6.0; the dependency table of the manuscript lists them.

| Claim                                                                     | Status                                                  | How to check                                 |
|---------------------------------------------------------------------------|---------------------------------------------------------|----------------------------------------------|
| Return chain 9, 1, 13, 9; root-model counts 21, 21, 27                    | exact computation in this package, with a second route  | `bash verification/replay.sh`                |
| Sibling count 493 over the field of 529 elements; no invariants mod 7     | exact computation in this package, with a second route  | `bash verification/replay.sh`                |
| Finite inputs of the 3-adic image (counts at 7, 13; roots mod 13)         | exact computation in this package                       | `bash verification/replay.sh`                |
| Mod-seven image, specialization, local, tower, independence, lower powers | proved in the manuscript                                | reading                                      |
| Arithmetic from the two raw detector rows to the point (0,6)              | displayed in the manuscript, not in this package        | by hand                                      |
| Raw rows, detector identity and smoothness modulo 23                      | exact computation in the cited paper, not replayed here | that paper's verification package (SageMath) |
| Fano cycle construction and the detector theorem                          | proved in the cited paper, with the calibration below   | reading that paper                           |
| Detector calibration and model identities of the cited paper              | computer-assisted in the cited paper, not replayed here | that paper's verification package            |
| Statement map, import registry, abstract and README ledes                 | source consistency only, no mathematics                 | `make check`                                 |
| Published PDF equals a clean build of the sources                         | build reproducibility only                              | `make release-check`                         |

This package does not replay the computation at 23 of the cited paper: it recomputes neither the raw detector rows, nor the detector identity, nor the smoothness checks at 23. That paper's verification package replays those computations with SageMath 10.9 in seconds per marking. Only the nonvanishing of the local class of the original cycle at 23 is used, so unit scalings and sign conventions of the cited paper do not matter.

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
