# An Infinite-Dimensional Griffiths Group on the Fifth Power of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886193-blue.svg)](https://doi.org/10.5281/zenodo.24886193)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_griffiths_tower.pdf) · [TeX source](sym5_griffiths_tower.tex) · [Verification guide](verification/README.md)

**We prove that the symmetric-fifth summand of the rational Griffiths group of the fifth power of the elliptic curve $`176\mathrm{c}2`$ is infinite-dimensional over each of the base fields $`\overline{\mathbf Q}`$ and $`\mathbf C`$.** We construct independent codimension-three cycles at depths $`3,6,9,\ldots`$ in a tower of $`3`$-isogenies. The depth-$`N`$ cycle is defined over a field of degree at most $`2\cdot3^N`$ with solvable Galois closure.

One prime over 23 sees the nonzero integral Abel–Jacobi class of the original Fano cycle. At a second prime the root curve has 493 points over the quadratic residue field and the local cohomology group vanishes. A Galois element fixing the earlier cycles exchanges the primes and moves the new class. Products of homologically trivial cycles on $`E^3`$ with divisors have zero Abel–Jacobi image in this summand, so the classes do not arise from cycles on $`E^3`$ in this way.

## Arithmetic verification

From the paper root, run `bash verification/replay.sh` to reproduce the finite computations at 7, 13 and 23. Run `make release-check` for those computations, the statement and source checks, and a byte-for-byte reconstruction of the PDF. The marked Fano construction, the mod-seven image of 176c2, and the original graph detector at 23 are imported and restated in the manuscript. [Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve](https://doi.org/10.5281/zenodo.24802771)

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *An Infinite-Dimensional Griffiths Group on the Fifth Power of an Elliptic Curve*, draft, December 2026, DOI
[10.5281/zenodo.24886193](https://doi.org/10.5281/zenodo.24886193). The repository
is `tavisrudd/sym5-griffiths-tower` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
