# Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over ℚ

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24909205-blue.svg)](https://doi.org/10.5281/zenodo.24909205)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_griffiths_density.pdf) · [TeX source](sym5_griffiths_density.tex) · [Verification guide](verification/README.md)

**We prove that the symmetric-fifth summand of the rational Griffiths group of codimension-three cycles on E⁵ is infinite-dimensional, both over $`\overline{\mathbb Q}`$ and over ℂ, for almost all elliptic curves E/ℚ.**

This holds with natural density one both among elliptic curves ordered by naive height and among rational j-invariants ordered by height. Explicitly, the conclusion holds for every elliptic curve over ℚ whose j-invariant is integral at 23 and reduces to 12, 15 or 21 modulo 23; these j-invariants have density 1/8, and among curves with good reduction at 23 the condition is a₂₃ = ±3. The same holds for six residues modulo 47, through a second certificate, also proved with computer assistance, whose Fano cycle is built from a pair of cubic threefolds conjugate over the field of 47² elements. This second certificate reaches the curves with j = 1728 − 3v² for rational v, integral at 47, in twelve classes modulo 47; with a certificate whose residue is a square, the method cannot reach any curve of that family. Chebotarev's theorem carries this certificate to a set of primes of positive density, and the conclusion follows for j = 1728 − 3v² with v in a set of natural density one in ℚ, and likewise for j = 1728 − dv² whenever −d is a nonzero square modulo 23 or a non-square modulo 47.

The proof starts from one local nonvanishing: the integral 7-adic Abel–Jacobi class of a Fano-surface cycle on the fifth power of the curve 176c2 has nonzero localization at 23, which we prove with computer assistance through an exact enumeration of lines on two cubic threefolds over 𝔽₂₃. A local amplification criterion, built from periodic paths of rational 3-isogenies and quadratic descent characters, turns such a nonvanishing into cycles whose conjugates span absolutely irreducible induced Galois representations of unbounded dimension, after a finite base extension. The criterion is a Frobenius condition in a finite Galois extension, so Chebotarev's density theorem carries the single certificate to a set of primes of positive density, and a sieve gives density one. The Chebotarev step is nonexplicit but requires no further geometric computation.

## Verification

| Claim                                                                                     | Status                                                                            | How to check                  |
|-------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|-------------------------------|
| Census over the field of 23 elements; cycle 9, 1, 13; sibling counts; Hensel derivatives  | exact computation in this package, with a second route                            | `bash verification/replay.sh` |
| Discriminant, Fricke, model and sibling-sign identities; the isogeny φₜ (Vélu) and J₃, J₁ | exact computation in this package                                                 | `bash verification/replay.sh` |
| Closed form of the sibling sign                                                           | proved in the manuscript; checked against point counts for 11 ≤ p ≤ 199           | `bash verification/replay.sh` |
| Sibling condition at 653 around both cycles                                               | exact computation in this package                                                 | `bash verification/replay.sh` |
| Lift −1323 of 40 and its invariants; residue criteria for j = 1728 − dv²                  | exact computation in this package, with a second route (PARI/GP)                  | `bash verification/replay.sh` |
| Fano cycles, edge maps and projector (construction of the cited Selmer paper)             | proved in the manuscript (Appendix B)                                             | reading                       |
| Certificate at 23                                                                         | proved in the manuscript (Appendix C); its finite statements checked here         | `make detector-check`         |
| Certificate (47, 40) with conjugate markings; swap relation; arithmetic at 47             | proved in the manuscript (Appendix C, §5); finite statements by two programs each | `make detector-check`         |
| The value N of both certificates from the printed tables; the two markings at 23 compared | third implementation, standard library                                            | `bash verification/replay.sh` |
| Fixed lines at 23, the sums over them, Φₛ and the linear algebra over 𝔽₇                  | second implementation sharing only the formulas, with controls                    | `bash verification/replay.sh` |
| Smoothness of the reduced cubics at 23                                                    | second implementation (Singular)                                                  | `make detector-check`         |
| Value Λ₂₃(cl B) = (0,6) of the cited paper                                                | recomputed here as a corroboration; not used                                      | `make detector-check`         |
| Torsion bound, towers, certificates, Chebotarev step and propagation, sieve               | proved in the manuscript                                                          | reading                       |
| Statement map, import and evidence registries, abstract and README ledes                  | source consistency only, no mathematics                                           | `make check`                  |
| Committed PDF equals a clean build of the sources                                         | build reproducibility only                                                        | `make release-check`          |

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over ℚ*, December 2026, DOI
[10.5281/zenodo.24909205](https://doi.org/10.5281/zenodo.24909205). The repository
is `tavisrudd/sym5-griffiths-density` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
