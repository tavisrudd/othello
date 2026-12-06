# Induced Galois Representations in the Symmetric-Fifth Griffiths Group of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886193-blue.svg)](https://doi.org/10.5281/zenodo.24886193)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_griffiths_tower.pdf) · [TeX source](sym5_griffiths_tower.tex) · [Verification guide](verification/README.md)

**We prove that the symmetric-fifth summand of the rational Griffiths group of the fifth power of the non-CM elliptic curve $`176\mathrm{c}2`$ over $`\overline{\mathbf Q}`$ contains a subrepresentation of $`\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q)`$ isomorphic to $`\mathbf Q\oplus\bigoplus_{j\ge1}U_{3j}`$, which injects into the corresponding group over $`\mathbf C`$; in particular both are infinite-dimensional.** Here, for $`n`$ divisible by three, $`U_n`$ is induced from a quadratic character of a number field of degree $`3^n`$, and it is absolutely irreducible of dimension $`3^n`$.

The copy of $`U_n`$ is spanned by the conjugates of one codimension-three cycle, a Fano-surface cycle carried along a tower of $`3`$-isogenies to depth $`n`$, and the quadratic extension cut out by the character, of degree $`2\cdot3^n`$, is the field of definition of its Griffiths class. A power of a Frobenius element at 23 fixes every path of the tower but takes opposite signs on the quadratic transport characters of two sibling paths: on a sibling branch the tower curve has 493 points over the field of 529 elements, trace 37 against −37 for its target. This structure is proved for every tower class that is nonzero. The classes are nonzero because the starting cycle has a nonzero 7-adic Abel–Jacobi localization at 23. This value, and the smoothness data at 23 on which it rests, are imported from the companion paper cited below, where their proofs are computer-assisted and rest on exact computations with cubic threefolds and their lines over the field of 23 elements. The main theorem states this nonvanishing as its one hypothesis. Correspondences from $`E^m`$ with $`m\le4`$ carry homologically trivial cycles to classes with zero Abel–Jacobi image in this summand, so the subrepresentation meets the images of such cycles only in zero. Each class also gives a nonzero element of the Bloch–Kato Selmer group $`H^1_f(K_n,\mathrm{Sym}^5V_7(E^{\Delta_n})(-2))`$ of a quadratic twist of $`E`$ over the field $`K_n`$ of degree $`3^n`$, and the square class of $`\Delta_n`$ is an explicit product of one factor per edge of the tower path.

## Arithmetic verification

The checks below give different assurances. Imported inputs come from *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve*, cited at version v0.6.0 (Git tag `v0.6.0`, commit `0fb7435d5fd4ec66cf192887230657c020f235b7`, version DOI [10.5281/zenodo.24851864](https://doi.org/10.5281/zenodo.24851864); concept DOI for all versions [10.5281/zenodo.24802771](https://doi.org/10.5281/zenodo.24802771)); the dependency table of the manuscript lists them.

| Claim                                                                                   | Status                                                         | How to check                                 |
|-----------------------------------------------------------------------------------------|----------------------------------------------------------------|----------------------------------------------|
| Return chain 9, 1, 13, 9; root-model counts 21, 21, 27                                  | exact computation in this package, with a second route         | `bash verification/replay.sh`                |
| Sibling counts over the field of 529 elements: 567 at 1±7i, 493 at 9±6i and 3±7i        | exact computation in this package, with a second route         | `bash verification/replay.sh`                |
| Transport square classes against trace signs; depth-one field and Δ₁                    | exact computation in this package                              | `bash verification/replay.sh`                |
| Finite inputs of the 3-adic image (counts at 7, 13; roots mod 13)                       | exact computation in this package                              | `bash verification/replay.sh`                |
| Mod-seven image, specialization, transport characters, Galois module, Selmer membership | proved in the manuscript                                       | reading                                      |
| Arithmetic from the two raw detector rows to the point (0,6)                            | displayed in the manuscript, not in this package               | by hand                                      |
| Raw rows, detector identity and smoothness modulo 23                                    | exact computation in the cited paper, not replayed here        | that paper's verification package (SageMath) |
| Fano cycle construction and the detector theorem                                        | proved in the cited paper, with the calibration below          | reading that paper                           |
| Detector calibration and model identities of the cited paper                            | computer-assisted in the cited paper, not replayed here        | that paper's verification package            |
| Statement map, import registry, abstract and README ledes                               | source consistency only, no mathematics                        | `make check`                                 |
| Published PDF equals a clean build of the sources                                       | build reproducibility only                                     | `make release-check`                         |

This package does not replay the computation at 23 of the cited paper: it recomputes neither the raw detector rows, nor the detector identity, nor the smoothness checks at 23. That paper's verification package replays those computations with SageMath 10.9 in seconds per marking. Only the nonvanishing of the local class of the original cycle at 23 is used, so unit scalings and sign conventions of the cited paper do not matter.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Induced Galois Representations in the Symmetric-Fifth Griffiths Group of an Elliptic Curve*, December 2026, DOI
[10.5281/zenodo.24886193](https://doi.org/10.5281/zenodo.24886193). The repository
is `tavisrudd/sym5-griffiths-tower` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
