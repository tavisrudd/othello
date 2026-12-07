# Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over ℚ

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24909205-blue.svg)](https://doi.org/10.5281/zenodo.24909205)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_griffiths_density.pdf) · [TeX source](sym5_griffiths_density.tex) · [Verification guide](verification/README.md)

**We prove that the symmetric-fifth summand of the rational Griffiths group of codimension-three cycles on E⁵ is infinite-dimensional, both over $`\overline{\mathbb Q}`$ and over ℂ, for almost all elliptic curves E/ℚ.**

This holds with natural density one both among elliptic curves ordered by naive height and among rational j-invariants ordered by height, and in particular for every curve with good reduction at 23 and a₂₃(E) = ±3. The proof turns one local nonvanishing of a 7-adic Abel–Jacobi class of a Fano-surface cycle, proved with computer assistance, into absolutely irreducible induced Galois representations of unbounded dimension along towers of 3-isogenies, and carries it by Chebotarev's theorem to a set of primes of positive density. The method also reaches thin families: if a rational function f takes the value 12 modulo 23 with multiplicity one at a point where it is regular, the conclusion holds for j = f(v) with v ∈ ℚ in a set of density one.

## Verification

| Claim                                                                                                                  | Status                                                                            | How to check                  |
|------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|-------------------------------|
| Census over the field of 23 elements; cycle 9, 1, 13; sibling counts; Hensel derivatives                               | exact computation in this package, with a second route                            | `bash verification/replay.sh` |
| Discriminant, Fricke, model and sibling-sign identities; the isogeny φₜ (Vélu) and J₃, J₁                              | exact computation in this package                                                 | `bash verification/replay.sh` |
| Closed form of the sibling sign                                                                                        | proved in the manuscript; checked against point counts for 11 ≤ p ≤ 199           | `bash verification/replay.sh` |
| Sibling condition at 653 around both cycles                                                                            | exact computation in this package                                                 | `bash verification/replay.sh` |
| Lift −1323 of 40 and its invariants; residue criteria for j = 1728 − dv²                                               | exact computation in this package, with a second route (PARI/GP)                  | `bash verification/replay.sh` |
| Fano cycles, edge maps and projector (construction of the cited Selmer paper)                                          | proved in the manuscript (Appendix B)                                             | reading                       |
| Modular coordinate on X₀(3); specialization of Fano cycle classes                                                      | proved in the manuscript (§§2–3)                                                  | reading                       |
| Certificate at 23                                                                                                      | proved in the manuscript (Appendix C); its finite statements checked here         | `make detector-check`         |
| Certificate (47, 40) with conjugate markings; swap relation; arithmetic at 47                                          | proved in the manuscript (Appendix C, §5); finite statements by two programs each | `make detector-check`         |
| The value N of both certificates from the printed tables; the two markings at 23 compared; N under convention variants | third implementation, standard library                                            | `bash verification/replay.sh` |
| Fixed lines at 23, the sums over them, Φₛ and the linear algebra over 𝔽₇                                               | second implementation sharing only the formulas, with controls                    | `bash verification/replay.sh` |
| Smoothness of the reduced cubics at 23                                                                                 | second implementation (Singular)                                                  | `make detector-check`         |
| Value Λ₂₃(cl B) = (0,6) of the cited paper                                                                             | recomputed here as a corroboration; not used                                      | `make detector-check`         |
| Torsion bound, towers, certificates, Chebotarev step and propagation, sieve                                            | proved in the manuscript                                                          | reading                       |
| Statement map, import and evidence registries, abstract and README ledes                                               | source consistency only, no mathematics                                           | `make check`                  |
| Committed PDF equals a clean build of the sources                                                                      | build reproducibility only                                                        | `make release-check`          |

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
