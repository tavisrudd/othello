# Integral Monodromy of the Two-Dimensional Sunset Pencil

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25133022-blue.svg)](https://doi.org/10.5281/zenodo.25133022) · Originally published 2026-12-12 ([10.5281/zenodo.25133023](https://doi.org/10.5281/zenodo.25133023))

Tavis Rudd · Working notes · December 2026

[Integral monodromy (PDF)](sunset-monodromy.pdf) · [Congruence images (PDF)](sunset-congruence.pdf) · [First visual guide](visual_proof/integral-guide.pdf) · [Second visual guide](visual_proof/level-guide.pdf) · [Build instructions](#build) · [GitHub repository](https://github.com/tavisrudd/sunset-monodromy)

Keep the masses of a sunset graph fixed and move the squared momentum around its singular values. Which changes of the integration cycles can these loops produce?

For $n\ge3$ positive masses with distinct subset sums, the resulting group has finite index in the integral isometry group of the closed period system. The [first note](sunset-monodromy.pdf) proves this and gives weaker sufficient conditions that allow some repeated masses and threshold collisions. For every positive mass list the complex Zariski closure is the full symplectic or orthogonal group, according to parity.

The [second note](sunset-congruence.pdf) gives an exact membership test for odd $n\ge3$ with distinct subset sums. Both notes concern closed periods. For the order of the equations and the distinction between closed cycles and the uncut integral, see [The Picard–Fuchs Order of the Two-Dimensional Sunset Pencil, v0.2.0](https://doi.org/10.5281/zenodo.25130889).

## Five edges and three different measurements

Take masses 1, 2, 4, 8 and 16. Every subset has a different sum. The period lattice has rank 12.

* **Lattice index 192.** Take one sphere that shrinks at the physical threshold and translate it by winding the mass coordinates. The integer span of these spheres has index 192 in middle homology modulo torsion.
* **Congruence level 48.** Return to fixed masses. To decide whether a given integral symplectic transformation comes from a momentum loop, it suffices to reduce its matrix modulo 48. No smaller modulus suffices.
* **Group index.** The number of cosets in the integral symplectic group is $(3^{12}-1)2^{56}|\operatorname{Sp}_{12}(\mathbb F_2)|$.

## What a vanishing sphere generates

The [first guide](visual_proof/integral-guide.pdf) starts with two cycles meeting once. That crossing fixes the integral scale for every intersection that follows.

[![Cover. A vanishing sphere and its translates.](visual_proof/integral-pages/page-1.png)](visual_proof/integral-guide.pdf)

[![Plate 1. The crossing torus meets the vanishing sphere once.](visual_proof/integral-pages/page-2.png)](visual_proof/integral-guide.pdf)

[![Plate 2. A volume and a finite difference give the factorial.](visual_proof/integral-pages/page-3.png)](visual_proof/integral-guide.pdf)

[![Plate 3. Three exponential terms encode the intersection numbers.](visual_proof/integral-pages/page-4.png)](visual_proof/integral-guide.pdf)

[![Plate 4. Two factors determine the integer span of the translates.](visual_proof/integral-pages/page-5.png)](visual_proof/integral-guide.pdf)

[![Plate 5. The five-edge translate lattice has index 192.](visual_proof/integral-pages/page-6.png)](visual_proof/integral-guide.pdf)

[![Plate 6. A mass loop transports a momentum loop.](visual_proof/integral-pages/page-7.png)](visual_proof/integral-guide.pdf)

[![Plate 7. Three transvections produce a shear for odd edge count.](visual_proof/integral-pages/page-8.png)](visual_proof/integral-guide.pdf)

[![Plate 8. Five reflections give opposite radicals for even edge count.](visual_proof/integral-pages/page-9.png)](visual_proof/integral-guide.pdf)

[![Plate 9. A second turn separates two directions with just two singleton masses.](visual_proof/integral-pages/page-10.png)](visual_proof/integral-guide.pdf)

## Why the level is forty-eight

The [second guide](visual_proof/level-guide.pdf) follows the five-edge calculation from the sphere lattice back to the full lattice. The local tests at two and three require moduli 16 and 3.

[![Cover. Why the level is forty-eight.](visual_proof/level-pages/page-1.png)](visual_proof/level-guide.pdf)

[![Plate 1. The question of membership at fixed masses.](visual_proof/level-pages/page-2.png)](visual_proof/level-guide.pdf)

[![Plate 2. Thirty-two spheres suffice to generate the sphere subgroup.](visual_proof/level-pages/page-3.png)](visual_proof/level-guide.pdf)

[![Plate 3. The group fixes a vector with its sign at three.](visual_proof/level-pages/page-4.png)](visual_proof/level-guide.pdf)

[![Plate 4. The pairing graph splits twelve dimensions in half at two.](visual_proof/level-pages/page-5.png)](visual_proof/level-guide.pdf)

[![Plate 5. Six commutators supply the missing direction.](visual_proof/level-pages/page-6.png)](visual_proof/level-guide.pdf)

[![Plate 6. The diagonal turn contributes eight cosets at two.](visual_proof/level-pages/page-7.png)](visual_proof/level-guide.pdf)

[![Plate 7. Level eight fails for every possible marking of the ambient lattice.](visual_proof/level-pages/page-8.png)](visual_proof/level-guide.pdf)

## Build

With Nix flakes enabled and GNU Make installed, run `make check` in the repository root. The pinned environment rebuilds both manuscripts and both guides and compares the four PDFs and eighteen rendered pages byte for byte with the files here. The proofs are in the manuscripts.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Integral Monodromy of the Two-Dimensional Sunset Pencil*, working notes, December 2026, DOI [10.5281/zenodo.25133022](https://doi.org/10.5281/zenodo.25133022).

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
