# Local-Unitary Equivalence and Canonical Forms for CSS Codes in Prime Dimension

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25218211-blue.svg)](https://doi.org/10.5281/zenodo.25218211) · Originally published 2026-12-15 ([10.5281/zenodo.25218212](https://doi.org/10.5281/zenodo.25218212))

Tavis Rudd · December 2026

[Preprint (PDF)](https://tavisrudd.github.io/css-local-equivalence/main.pdf) · [TeX source](main.tex)

When do two quantum codes differ only by a change of basis at each site? We prove that for CSS codes on labelled sites of prime dimension, every local-unitary equivalence can be replaced by a local Clifford equivalence. On each common indecomposable block, the two check spaces may be exchanged and their coordinates rescaled by reciprocal factors. Comparing conditional states separates the sites where both Pauli axes mix. On the remaining sites, phases cancel across four coordinate sets. We construct a canonical representative and a conversion in a cubic number of field operations. For a code encoding one qudit, products of single-site Clifford gates realize every logical Clifford exactly when the two check spaces on the block encoding that qudit are diagonally equivalent.

## Reading the proof

- [Replacing a local unitary](conversion.tex) explains why the converting gates can be chosen from a finite group even if the original gates lie outside it.
- [Canonical representatives](canonical.tex) shows how to compare two codes without searching over local bases. The site labels stay fixed.
- [Symmetries and logical control](symmetry.tex) explains when the two orders of the check spaces give the same representative and what this means for logical gates. Section 5 factors a prescribed conversion into simpler gates and gives sharp bounds on the number of shear layers.
- [Extension fields](boundary.tex) gives two examples showing where the proof uses prime dimension.

## Related work

[Robust Local-Unitary Rigidity of Stabilizer AME States](https://github.com/tavisrudd/ame-lu) recovers local Pauli axes from reduced states. Here the same method on smaller operator spaces helps construct a replacement for a given local unitary. The replacement preserves the conversion between code spaces and may change the logical action.

## Build

With Nix flakes enabled, run `make check` to rebuild and compare the PDF byte for byte.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Local-Unitary Equivalence and Canonical Forms for CSS Codes in Prime Dimension*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
