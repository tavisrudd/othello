# Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over Q

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24909205-blue.svg)](https://doi.org/10.5281/zenodo.24909205)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_griffiths_density.pdf) · [TeX source](sym5_griffiths_density.tex) · [Verification guide](verification/README.md)

**For an elliptic curve $`E`$ over $`\mathbf Q`$, let $`\Pi\mathrm{Griff}^3(E^5_{\overline{\mathbf Q}})_{\mathbf Q}`$ be the summand of the rational Griffiths group of codimension-three cycles on $`E^5`$ cut out by the symmetric fifth power of $`H^1(E)`$. We prove that this summand is infinite-dimensional, over $`\overline{\mathbf Q}`$ and over $`\mathbf C`$, for a set of elliptic curves over $`\mathbf Q`$ of natural density one, ordered by naive height, and for a set of $`j`$-invariants of density one in $`\mathbf Q`$.**

It is infinite-dimensional for every curve over Q whose j-invariant is 23-integral and reduces to 12, 15 or 21 modulo 23, whatever its reduction at 23; among curves with good reduction at 23 these are the curves with a₂₃ = ±3, a set of density 66·23⁸/(23¹⁰ − 1) ≈ 0.1248, and the j-invariants form a set of density 1/8. A local certificate at a prime — a residue with a nonzero specialized class, a periodic path of rational 3-isogenies, and a sign condition at the sibling branches, evaluated as a Legendre symbol — produces cycles carried along a 3-isogeny tower whose conjugates span absolutely irreducible induced Galois representations of unbounded dimension; a uniform torsion bound replaces any control of the mod-7 image. The certificate at 23 is proved in the paper for a cycle on the fifth power of 176c2 constructed in *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve*, with a computer-checked enumeration of lines on two cubic threefolds over the field of 23 elements; Chebotarev density and a sieve give density one. That step is not effective: no certificate at a second prime is exhibited, and the excluded primes and the Chebotarev density are not computed.

## Verification

| Claim                                                                                    | Status                                                                        | How to check                                    |
|------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|-------------------------------------------------|
| Census over the field of 23 elements; cycle 9, 1, 13; sibling counts; Hensel derivatives | exact computation in this package, with a second route                        | `bash verification/replay.sh`                   |
| Discriminant, Fricke, model and sibling-sign identities                                  | exact computation in this package                                             | `bash verification/replay.sh`                   |
| Closed form of the sibling sign                                                          | proved in the manuscript; checked against point counts for all p ≤ 199        | `bash verification/replay.sh`                   |
| Sibling condition fails at 653                                                           | exact computation in this package                                             | `bash verification/replay.sh`                   |
| Certificate at 23                                                                        | proved in the manuscript (Appendix B); its finite statements checked here     | `make detector-check`                           |
| Value Λ₂₃(cl B) = (0,6) of the cited paper                                               | recomputed here as a corroboration; not used                                  | `make detector-check`                           |
| Torsion bound, towers, certificates, Chebotarev step, sieve                              | proved in the manuscript                                                      | reading                                         |
| Statement map, import and evidence registries, abstract and README ledes                 | source consistency only, no mathematics                                       | `make check`                                    |
| Committed PDF equals a clean build of the sources                                        | build reproducibility only                                                    | `make release-check`                            |

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over Q*, December 2026, DOI
[10.5281/zenodo.24909205](https://doi.org/10.5281/zenodo.24909205). The repository
is `tavisrudd/sym5-griffiths-density` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
