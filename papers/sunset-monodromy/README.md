# Integral Monodromy of the Two-Dimensional Sunset Pencil

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25133022-blue.svg)](https://doi.org/10.5281/zenodo.25133022) · Originally published 2026-12-12 ([10.5281/zenodo.25133023](https://doi.org/10.5281/zenodo.25133023))

Tavis Rudd · Working notes · December 2026

[Integral monodromy (PDF)](https://tavisrudd.github.io/sunset-monodromy/sunset-monodromy.pdf) · [Congruence images (PDF)](https://tavisrudd.github.io/sunset-monodromy/sunset-congruence.pdf) · [First visual guide](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf) · [Second visual guide](https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf) · [Build instructions](#build) · [GitHub repository](https://github.com/tavisrudd/sunset-monodromy)

Keep the masses of a sunset graph fixed and move the squared momentum around its singular values. Which changes of the integration cycles can these loops produce?

For $n\ge3$ positive masses with distinct subset sums, the resulting group has finite index in the integral isometry group of the closed period system. The [first note](https://tavisrudd.github.io/sunset-monodromy/sunset-monodromy.pdf) proves this and gives weaker sufficient conditions that allow some repeated masses and threshold collisions. For every positive mass list the complex Zariski closure is the full symplectic or orthogonal group, according to parity.

The [second note](https://tavisrudd.github.io/sunset-monodromy/sunset-congruence.pdf) gives an exact membership test for odd $n\ge3$ with distinct subset sums. Both notes concern closed periods. For the order of the equations and the distinction between closed cycles and the uncut integral, see [The Picard–Fuchs Order of the Two-Dimensional Sunset Pencil, v0.2.0](https://github.com/tavisrudd/sunset-order).

## Five edges and three different measurements

Take masses 1, 2, 4, 8 and 16. Every subset has a different sum. The period lattice has rank 12.

* **Lattice index 192.** Take one sphere that shrinks at the physical threshold and translate it by winding the mass coordinates. The integer span of these spheres has index 192 in middle homology modulo torsion.
* **Congruence level 48.** Return to fixed masses. To decide whether a given integral symplectic transformation comes from a momentum loop, it suffices to reduce its matrix modulo 48. No smaller modulus suffices.
* **Group index.** The number of cosets in the integral symplectic group is $(3^{12}-1)2^{56}|\operatorname{Sp}_{12}(\mathbb F_2)|$.

## What a vanishing sphere generates

The [first guide](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf) starts with two cycles meeting once. That crossing fixes the integral scale for every intersection that follows.

[![Cover. A vanishing sphere and its translates.](visual_proof/integral-pages/page-1.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf)

<p>
<a id="integral-thumbnails" name="integral-thumbnails"></a><a name="user-content-integral-thumbnails"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=2"><img src="visual_proof/integral-pages/page-2.png" width="80" alt="Go to integral plate 1"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=3"><img src="visual_proof/integral-pages/page-3.png" width="80" alt="Go to integral plate 2"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=4"><img src="visual_proof/integral-pages/page-4.png" width="80" alt="Go to integral plate 3"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=5"><img src="visual_proof/integral-pages/page-5.png" width="80" alt="Go to integral plate 4"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=6"><img src="visual_proof/integral-pages/page-6.png" width="80" alt="Go to integral plate 5"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=7"><img src="visual_proof/integral-pages/page-7.png" width="80" alt="Go to integral plate 6"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=8"><img src="visual_proof/integral-pages/page-8.png" width="80" alt="Go to integral plate 7"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=9"><img src="visual_proof/integral-pages/page-9.png" width="80" alt="Go to integral plate 8"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=10"><img src="visual_proof/integral-pages/page-10.png" width="80" alt="Go to integral plate 9"></a>
</p>

<details>
<summary><strong>Show or hide all 9 plates</strong></summary>

<a id="integral-plate-1" name="integral-plate-1"></a><a name="user-content-integral-plate-1"></a>[↑ Thumbnails](#user-content-integral-thumbnails)

[![Plate 1. The crossing torus meets the vanishing sphere once.](visual_proof/integral-pages/page-2.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=2)

<a id="integral-plate-2" name="integral-plate-2"></a><a name="user-content-integral-plate-2"></a>[↑ Thumbnails](#user-content-integral-thumbnails)

[![Plate 2. A volume and a finite difference give the factorial.](visual_proof/integral-pages/page-3.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=3)

<a id="integral-plate-3" name="integral-plate-3"></a><a name="user-content-integral-plate-3"></a>[↑ Thumbnails](#user-content-integral-thumbnails)

[![Plate 3. Three exponential terms encode the intersection numbers.](visual_proof/integral-pages/page-4.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=4)

<a id="integral-plate-4" name="integral-plate-4"></a><a name="user-content-integral-plate-4"></a>[↑ Thumbnails](#user-content-integral-thumbnails)

[![Plate 4. Two factors determine the integer span of the translates.](visual_proof/integral-pages/page-5.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=5)

<a id="integral-plate-5" name="integral-plate-5"></a><a name="user-content-integral-plate-5"></a>[↑ Thumbnails](#user-content-integral-thumbnails)

[![Plate 5. The five-edge translate lattice has index 192.](visual_proof/integral-pages/page-6.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=6)

<a id="integral-plate-6" name="integral-plate-6"></a><a name="user-content-integral-plate-6"></a>[↑ Thumbnails](#user-content-integral-thumbnails)

[![Plate 6. A mass loop transports a momentum loop.](visual_proof/integral-pages/page-7.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=7)

<a id="integral-plate-7" name="integral-plate-7"></a><a name="user-content-integral-plate-7"></a>[↑ Thumbnails](#user-content-integral-thumbnails)

[![Plate 7. Three transvections produce a shear for odd edge count.](visual_proof/integral-pages/page-8.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=8)

<a id="integral-plate-8" name="integral-plate-8"></a><a name="user-content-integral-plate-8"></a>[↑ Thumbnails](#user-content-integral-thumbnails)

[![Plate 8. Five reflections give opposite radicals for even edge count.](visual_proof/integral-pages/page-9.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=9)

<a id="integral-plate-9" name="integral-plate-9"></a><a name="user-content-integral-plate-9"></a>[↑ Thumbnails](#user-content-integral-thumbnails)

[![Plate 9. A second turn separates two directions with just two singleton masses.](visual_proof/integral-pages/page-10.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/integral-guide.pdf#page=10)

</details>

## The fixed-mass sunset group has level 48

The [second guide](https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf) follows the five-edge calculation from the sphere lattice back to the full lattice. The local tests at two and three require moduli 16 and 3.

[![Cover. The fixed-mass sunset group has level 48.](visual_proof/level-pages/page-1.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf)

<p>
<a id="level-thumbnails" name="level-thumbnails"></a><a name="user-content-level-thumbnails"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=2"><img src="visual_proof/level-pages/page-2.png" width="110" alt="Go to level plate 1"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=3"><img src="visual_proof/level-pages/page-3.png" width="110" alt="Go to level plate 2"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=4"><img src="visual_proof/level-pages/page-4.png" width="110" alt="Go to level plate 3"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=5"><img src="visual_proof/level-pages/page-5.png" width="110" alt="Go to level plate 4"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=6"><img src="visual_proof/level-pages/page-6.png" width="110" alt="Go to level plate 5"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=7"><img src="visual_proof/level-pages/page-7.png" width="110" alt="Go to level plate 6"></a>
<a href="https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=8"><img src="visual_proof/level-pages/page-8.png" width="110" alt="Go to level plate 7"></a>
</p>

<details>
<summary><strong>Show or hide all 7 plates</strong></summary>

<a id="level-plate-1" name="level-plate-1"></a><a name="user-content-level-plate-1"></a>[↑ Thumbnails](#user-content-level-thumbnails)

[![Plate 1. The question of membership at fixed masses.](visual_proof/level-pages/page-2.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=2)

<a id="level-plate-2" name="level-plate-2"></a><a name="user-content-level-plate-2"></a>[↑ Thumbnails](#user-content-level-thumbnails)

[![Plate 2. Thirty-two spheres suffice to generate the sphere subgroup.](visual_proof/level-pages/page-3.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=3)

<a id="level-plate-3" name="level-plate-3"></a><a name="user-content-level-plate-3"></a>[↑ Thumbnails](#user-content-level-thumbnails)

[![Plate 3. The group fixes a vector with its sign at three.](visual_proof/level-pages/page-4.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=4)

<a id="level-plate-4" name="level-plate-4"></a><a name="user-content-level-plate-4"></a>[↑ Thumbnails](#user-content-level-thumbnails)

[![Plate 4. The pairing graph splits twelve dimensions in half at two.](visual_proof/level-pages/page-5.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=5)

<a id="level-plate-5" name="level-plate-5"></a><a name="user-content-level-plate-5"></a>[↑ Thumbnails](#user-content-level-thumbnails)

[![Plate 5. Six commutators supply the missing direction.](visual_proof/level-pages/page-6.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=6)

<a id="level-plate-6" name="level-plate-6"></a><a name="user-content-level-plate-6"></a>[↑ Thumbnails](#user-content-level-thumbnails)

[![Plate 6. The diagonal turn contributes eight cosets at two.](visual_proof/level-pages/page-7.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=7)

<a id="level-plate-7" name="level-plate-7"></a><a name="user-content-level-plate-7"></a>[↑ Thumbnails](#user-content-level-thumbnails)

[![Plate 7. Level eight fails for every possible marking of the ambient lattice.](visual_proof/level-pages/page-8.png)](https://tavisrudd.github.io/sunset-monodromy/visual_proof/level-guide.pdf#page=8)

</details>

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
