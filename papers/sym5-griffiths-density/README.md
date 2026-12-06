# Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_griffiths_density.pdf) · [TeX source](sym5_griffiths_density.tex) · [Verification guide](verification/README.md)

**For an elliptic curve $`E`$ over $`\mathbf Q`$, let $`\Pi\operatorname{Griff}^3(E^5_{\overline{\mathbf Q}})_\mathbf Q`$ be the summand of the rational Griffiths group of codimension-three cycles on $`E^5`$ cut out by the symmetric fifth power of $`H^1(E)`$. We prove that this summand is infinite-dimensional, over $`\overline{\mathbf Q}`$ and over $`\mathbf C`$, for a set of elliptic curves over $`\mathbf Q`$ of natural density one, ordered by naive height, and for a set of $`j`$-invariants of density one in $`\mathbf Q`$.**

It is infinite-dimensional for every curve over Q whose j-invariant is 23-integral and reduces to 12, 15 or 21 modulo 23; among curves with good reduction at 23 these are the curves with a₂₃ = ±3, a set of density 66·23⁸/(23¹⁰ − 1) ≈ 0.1248, and the j-invariants form a set of density 1/8. The results are computer-assisted and depend on one imported input: the nonvanishing at 23 of a 7-adic Abel–Jacobi localization of a Fano-surface cycle on the fifth power of the curve 176c2, established by exact computer enumeration in *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve*. A local certificate at a prime — a residue with a nonzero specialized class, a periodic path of rational 3-isogenies, and a sign condition at the sibling branches — produces cycles carried along a 3-isogeny tower whose conjugates span absolutely irreducible induced Galois representations of unbounded dimension; a uniform torsion bound replaces any control of the mod-7 image; Chebotarev density and a sieve give density one.

## Verification

| Claim                                                                                    | Status                                                                   | How to check                                    |
|------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|-------------------------------------------------|
| Census over the field of 23 elements; cycle 9, 1, 13; sibling counts; Hensel derivatives | exact computation in this package, with a second route                   | `bash verification/replay.sh`                   |
| Discriminant, Fricke and model identities                                                | exact computation in this package                                        | `bash verification/replay.sh`                   |
| Torsion bound, towers, certificates, Chebotarev step, sieve                              | proved in the manuscript                                                 | reading                                         |
| Certificate at 23 (smoothness at the markings ±3; detector value (0,6))                  | computer-assisted in the cited paper; finite computation recomputed here | cited package (SageMath); `make detector-check` |
| Statement map, import and evidence registries, abstract and README ledes                 | source consistency only, no mathematics                                  | `make check`                                    |
| Committed PDF equals a clean build of the sources                                        | build reproducibility only                                               | `make release-check`                            |

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
