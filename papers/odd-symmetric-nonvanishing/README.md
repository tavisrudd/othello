# Universal Continuation of Nonvanishing for Odd Symmetric Power L-Functions

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25253629-blue.svg)](https://doi.org/10.5281/zenodo.25253629) · Originally published 2026-12-15 ([10.5281/zenodo.25253630](https://doi.org/10.5281/zenodo.25253630))

Tavis Rudd · December 2026

[Manuscript (PDF)](odd_symmetric_nonvanishing.pdf) · [TeX source](odd_symmetric_nonvanishing.tex) · [References](refs.bib)

We prove a simultaneous nonvanishing theorem for all odd symmetric powers of a fixed finite family of non-CM elliptic curves over ℚ. We construct one sequence of cyclic fields. Given any Dirichlet twist with nonzero central value, we can discard finitely many initial fields so that every finite-order character of the remaining compositum preserves nonvanishing. Each prime-power degree with sufficiently large underlying prime occurs infinitely often.

For a finite list of such twists we count cyclic fields of degree $p^m$ that can precede a tail common to the list but depending on the field. The logarithmic exponent in our discriminant lower bound lies within $O(p^{-2})$ of the unrestricted exponent as $p$ grows. Adding a conductor prime multiplies an indexed linear period by a local factor, and the rank of multiplication in a finite group algebra bounds the number of nonzero character evaluations.

## Which fields can be used together?

The sequence is chosen before the powers and twists. The number of fields to discard can depend on the starting value. For a finite list, take the largest of the required indices. The trivial character explains why the argument needs each starting value to be nonzero.

For each sufficiently large prime $p$ depending on the list and each $m\ge 1$, put $Y=X^{1/(p^{m-1}(p-1))}$. Among cyclic fields of degree $p^m$ unramified at $p$ with absolute discriminant at most $X$, at least a constant times $Y/(\log Y)^{\Delta_p}$ work with a suitable tail, where $0\le\Delta_p=O(p^{-2})$. Every product of a character of the field and a character of that tail preserves the listed nonzeros. Each prime ramifying on one side splits completely on the other.

Fixing the tail in advance gives a smaller upper bound even if one asks only that the compositum have cyclic decomposition groups. The obstruction comes from local splitting.

## Checking the PDF

With GNU Make and Nix flakes enabled, run `make release-check` from this directory. This compares the PDF byte for byte with a clean build using the pinned toolchain. The mathematical argument uses no numerical certificates.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and Anthropic Claude. Under the author's direction, the systems assisted with proof exploration, literature research, exact computation, verification, and manuscript drafting and revision. The author checked the resulting arguments, computations, code, and cited sources, reviewed and edited all AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Universal Continuation of Nonvanishing for Odd Symmetric Power L-Functions*, December 2026.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
