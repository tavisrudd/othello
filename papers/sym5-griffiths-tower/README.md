# Induced Galois Representations in the Symmetric-Fifth Griffiths Group of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886193-blue.svg)](https://doi.org/10.5281/zenodo.24886193) · Originally published 2026-12-06 ([10.5281/zenodo.24886194](https://doi.org/10.5281/zenodo.24886194))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/sym5-griffiths-tower/sym5_griffiths_tower.pdf) · [TeX source](sym5_griffiths_tower.tex) · [Verification guide](verification/README.md)

**The symmetric-fifth Griffiths group of an elliptic curve $`E`$ is the summand of the rational Griffiths group of $`E^5`$ cut out by the symmetric fifth power of $`H^1(E)`$. For the non-CM curve $`E=176\mathrm{c}2`$ over $`\overline{\mathbf Q}`$ we prove, under one hypothesis, that this group contains a subrepresentation of $`\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q)`$ isomorphic to $`\mathbf Q\oplus\bigoplus_{j\ge1}U_{3j}`$, which injects into the corresponding group over $`\mathbf C`$; in particular both are infinite-dimensional.**

The hypothesis is that the starting cycle of the construction has a nonzero 7-adic Abel–Jacobi localization at 23. The companion paper cited below proves it with computer assistance, by exact computations with cubic threefolds and their lines over the field of 23 elements, and the verification package here recomputes those finite computations by an independent implementation (optional replay, about four minutes). Here, for $`n`$ divisible by three, $`U_n`$ is induced from a quadratic character of a number field of degree $`3^n`$, and it is absolutely irreducible of dimension $`3^n`$.

The copy of $`U_n`$ is spanned by the conjugates of one codimension-three cycle, a Fano-surface cycle carried along a tower of $`3`$-isogenies to depth $`n`$, and the quadratic extension cut out by the character, of degree $`2\cdot3^n`$, is the field of definition of its Griffiths class. A power of a Frobenius element at 23 fixes every path of the tower but takes opposite signs on the quadratic transport characters of two sibling paths: on a sibling branch the tower curve has 493 points over the field of 529 elements, trace 37 against −37 for its target. This structure holds without the hypothesis for every tower class that is nonzero. Correspondences from $`E^m`$ with $`m\le4`$ carry homologically trivial cycles to classes with zero Abel–Jacobi image in this summand, so the subrepresentation meets the images of such cycles only in zero. Each class also gives a nonzero element of the Bloch–Kato Selmer group $`H^1_f(K_n,\mathrm{Sym}^5V_7(E^{\Delta_n})(-2))`$ of a quadratic twist of $`E`$ over the field $`K_n`$ of degree $`3^n`$, and the square class of $`\Delta_n`$ is an explicit product of one factor per edge of the tower path.

**Journal plans.** For journal submission, I intend to consolidate the preprints on the Galois representations arising from the 3-isogeny tower. See also [the extension to every depth](https://github.com/tavisrudd/sym5-griffiths-all-depth).

## Arithmetic verification

The checks below give different assurances. Imported inputs come from [*Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve*](https://github.com/tavisrudd/sym5-fano-selmer), cited at version v0.6.0 (Git tag `v0.6.0`, commit `0fb7435d5fd4ec66cf192887230657c020f235b7`, version DOI `10.5281/zenodo.24851864`; concept DOI for all versions `10.5281/zenodo.24802771`); the dependency table of the manuscript lists them.

| Claim                                                                                   | Status                                                                  | How to check                        |
|-----------------------------------------------------------------------------------------|-------------------------------------------------------------------------|-------------------------------------|
| Return chain 9, 1, 13, 9; root-model counts 21, 21, 27                                  | exact computation in this package, with a second route                  | `bash verification/replay.sh`       |
| Sibling counts over the field of 529 elements: 567 at 1±7i, 493 at 9±6i and 3±7i        | exact computation in this package, with a second route                  | `bash verification/replay.sh`       |
| Transport square classes against trace signs; depth-one field and Δ₁                    | exact computation in this package                                       | `bash verification/replay.sh`       |
| Finite inputs of the 3-adic image (counts at 7, 13; roots mod 13)                       | exact computation in this package                                       | `bash verification/replay.sh`       |
| Mod-seven image, specialization, transport characters, Galois module, Selmer membership | proved in the manuscript                                                | reading                             |
| Arithmetic from the two raw detector rows to the point (0,6)                            | displayed in the manuscript                                             | a short independent computation     |
| Incidence identities (Φ_s coefficients and discriminant, residual conic, ρ_s); κ models | symbolic computation in this package                                    | `bash verification/replay.sh`       |
| Raw rows, detector vector, smoothness mod 23, value Λ₂₃(cl B) = (0,6)                   | exact computation in the cited paper; independent reimplementation here | `make detector-check` (about 4 min) |
| Fano cycle construction and the detector theorem                                        | proved in the cited paper, with the calibration below                   | reading that paper                  |
| Detector calibration of the cited paper                                                 | computer-assisted in the cited paper, not replayed here                 | that paper's verification package   |
| Statement map, import registry, abstract and README ledes                               | source consistency only, no mathematics                                 | `make check`                        |
| Published PDF equals a clean build of the sources                                       | build reproducibility only                                              | `make release-check`                |

The default replay is fast and uses the Python standard library only. The optional replay `make detector-check` (or `bash verification/replay.sh --detector` in the flake's `detector` shell, Python with NumPy and SymPy) runs an independent implementation of the computation at 23, written from the published formulas; it checks the finite computation, not the detector theorem or the calibration of the cited paper. The cited paper's own programs replay with SageMath 10.9 from its `verification/` folder; at 23 they are `sage -python detector_rows.py | cmp - detector_rows.json`, `sage -python twist_fixed_lines.py | cmp - twist_fixed_lines.json`, and its control K1, `sage -python k1_marked_sums.py 23 w 3 --enumerator k1 --chords --cross-check | cmp - marked-sums-k1/23-w-3.json` and the same with `-3`. Only the nonvanishing of the local class of the original cycle at 23 is used, so unit scalings and sign conventions of the cited paper do not matter.

SHA-256 of the checksum manifests, also printed in the manuscript's appendix: `verification/arithmetic/SHA256SUMS` `bdd6314a4afd1828234397c690adddf3cf8f882e217819ffc5e39c47b228e899`, `verification/detector-23/SHA256SUMS` `aa5778efff9460a7854b2d0c505f38d597fb9133e9c9eb365745b8decef7e231`.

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
