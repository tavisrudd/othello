# The Picard–Fuchs Order of the Two-Dimensional Sunset Pencil

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25128649-blue.svg)](https://doi.org/10.5281/zenodo.25128649) · Originally published 2026-12-12 ([10.5281/zenodo.25128650](https://doi.org/10.5281/zenodo.25128650))

Tavis Rudd · Working notes · December 2026

[Manuscript (PDF)](sunset-order.pdf) · [Visual companion (PDF)](visual_proof/sunset-guide.pdf) · [TeX source](sunset-order.tex) · [Build instructions](#build)

We prove the order formula conjectured by Lairez and Vanhove for the two-dimensional sunset pencil with unit propagator powers. For n ≥ 2 edges with distinct positive masses, the least order of a nonzero differential operator in the external momentum squared that makes the projective form exact is $2^n-\binom{n+1}{\lfloor(n+1)/2\rfloor}$. The primitive has no additional spatial poles. We give the order for every pattern of repeated positive masses. Coincident signed sums can merge thresholds without lowering the order. Two Laplace transforms give the minimal order for one torus period by shortening each surviving Jordan chain one place at a time. The holomorphic residue on a resolution of the pencil shows that its minimal equation holds for all closed periods. For a planar random walk with these masses as step lengths, the same order is the least possible maximum degree of the polynomial coefficients in a recurrence for the moments of the squared displacement. We allow any finite width and require the recurrence only for sufficiently large indices.

## Visual companion

Why do the four lengths 1, 2, 3, 4 give the same order as 1, 2, 3, 5, while 1, 1, 3, 5 gives a smaller one? The [visual guide](visual_proof/sunset-guide.pdf) follows a four-step walk through the count and shows why the equation found from one integral applies to the whole pencil.

![Cover. Two successive image operations on the Jordan chains for four distinct masses reduce sixteen dimensions to six.](visual_proof/pages/page-1.png)

![Plate 1. A four-edge sunset graph and four steps of a planar walk give the same torus integral as an expectation.](visual_proof/pages/page-2.png)

![Plate 2. Grouping equal masses changes the count of product coordinates from sixteen to twelve.](visual_proof/pages/page-3.png)

![Plate 3. Frequency shifts separate coordinates even when different signed sums vanish together.](visual_proof/pages/page-4.png)

![Plate 4. The jump of a logarithm across a ray detects which terms disappear at the endpoint of a Laplace transform.](visual_proof/pages/page-5.png)

![Plate 5. Two Laplace transforms shorten Jordan chains and reduce sixteen dimensions first to ten and then to six.](visual_proof/pages/page-6.png)

![Plate 6. Two charts of a blowup show how to remove a singular factor while preserving the differential form.](visual_proof/pages/page-7.png)

![Plate 7. A residue line and the comparison of cohomology groups explain how one torus cycle detects a relation for every closed period.](visual_proof/pages/page-8.png)

## Scope

The sunset graph has two vertices joined by n parallel edges. The result concerns the homogeneous equation for closed periods in two dimensions, the order prediction in [Lairez and Vanhove, equation (4.6)](https://arxiv.org/abs/2209.10962). Integrating over a chain with boundary can introduce a boundary term.

## Build

With Nix flakes enabled and GNU Make installed, run `make check` in the repository root. The pinned environment rebuilds the manuscript and guide and compares both PDFs and the eight rendered pages byte for byte with the files here. The mathematical proofs are in the manuscript.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *The Picard–Fuchs Order of the Two-Dimensional Sunset Pencil*, working notes, December 2026, DOI [10.5281/zenodo.25128649](https://doi.org/10.5281/zenodo.25128649).

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
