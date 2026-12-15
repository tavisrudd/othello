# Symplectic Images of Strand-Deletion Subgroups of Braid Groups

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25222179-blue.svg)](https://doi.org/10.5281/zenodo.25222179) · Originally published 2026-12-15 ([10.5281/zenodo.25222180](https://doi.org/10.5281/zenodo.25222180))

Tavis Rudd · December 2026

[Read the paper](https://tavisrudd.github.io/strand-deletion-images/strand_deletion_images.pdf) · [Source](strand_deletion_images.tex) · [Visual guide](https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf)

Which integral Burau matrices at −1 admit a single pure braid that becomes trivial upon deletion of any one of several prescribed strands? For at least five strands we determine the images, their indices and least contained principal congruence levels. We prove that after dividing the matrix increment by the initial power of two, at most three bits per entry in suitable coordinates suffice for recognition. The endpoints of monomials in the meridian expansion govern these conditions. For five or more requested deletions a congruence test and a vertex cover condition describe all feasible label sets. When the size varies, existence is NP-complete and counting is #P-complete even for commuting images. Every matrix in the reduction has a shortest pure lift of length quadratic in the number of strands. On four strands two or more deletion conditions give infinite index. We determine the integral lifts from a free group quotient.

## Visual companion

How can four and five deletion tests give the same least congruence level, yet leave a factor of 32 between their images? The [four-plate guide](https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf) follows monomial endpoints to a recognition test, then shows why choosing labels can be hard and how long a lift of a circuit image must be.

[![Cover. Five rows erase one strand at a time from the same five-strand braid.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="150" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="150" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="150" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="150" alt="Go to proof plate 4"></a>
</p>

<details>
<summary><strong>Show or hide all 4 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Reversing a shortest term with two outside endpoints and three required letters pairs its contribution and forces an extra factor of two.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. With five strands the least level stays at 64 while the index exponent rises from 34 to 39.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. One selected strand at each end of a doubled edge leaves a connection uncovered. A cover must contain one complete pair.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Pair swaps gather a row in one sweep. A wire matching gives a determinant bound forcing quadratic signed Artin length for every circuit image.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/strand-deletion-images/visual_proof/guide.pdf#page=5)

</details>

## What a level can miss

Take five strands. Require the braid to become trivial upon deleting
any one of the first four strands. Now add the fifth test. The least
contained principal level stays at 64, but the fifth condition keeps
only one coset in 32. Section 4 identifies the five binary characters
that distinguish the cosets.

To test a matrix, use the ordered fan basis in Section 2. The entries
are tensor coefficients formed with the ambient pairing. In even
degree keep the full lattice. The symplectic quotient alone loses
information about integral lifts.

## What changes when the labels are unknown?

Imagine receiving a braid word and a number of strands to choose.
For each choice, one representative of the matrix must pass all
the requested deletions. The supplied word need not be that representative.
A graph records which pairs of strands cannot both be left out.
Checking a proposed set is fast. Finding one of a specified size can
encode the accepting inputs of a Boolean circuit. Every matrix obtained
by this reduction admits a pure word of quadratic length in the
number of strands. Even an arbitrary braid realizing the same matrix
needs that order of length because every wire contributes to a large
determinant.

There is a different question when several sets are given in advance.
Each set may have its own representative. Only the largest requests
and those one size smaller can affect the index of the intersection.

## Reading the argument

- [Integral containment](integral.tex) explains how a commutator
  gives a starting level inside the discrete group.
- [Congruence layers](layers.tex) tracks the ends of meridian words.
  Reversal delays diagonal terms. A triangle of commutators recovers
  a missing parity direction.
- [Entry test](recognition.tex) and [successive quotients](steps.tex)
  determine membership and the cost of one more deletion.
- [Strand labels](labels.tex) removes the choice of the moving strand.
- [Families of requests](families.tex) computes the index from cycle ranks and odd cycles.
- [Choosing strands](selection.tex) turns accepting inputs into feasible strand sets.
- [Shortest lifts](words.tex) constructs words for the reduction and proves the matching lower bound.
- [Three and four strands](rank-one.tex) uses the free quotient and
  computes the remaining translation and central coordinates.

[Brendle and Margalit’s correction](https://www.degruyterbrill.com/document/doi/10.1515/crelle-2023-0093/html)
explains the distinction between individual representatives and a
common one. [Lupini’s Theorem 1.1](https://zenodo.org/records/25124246)
establishes the level-four obstruction and finite index of the
intersection with level four for at least five strands, and the sharp
outer depth for at least three deletions. Section 3 recovers these
conclusions from the full layer calculation.

## Build

With Nix flakes enabled, run `make check` to rebuild in a temporary directory, check the log and compare the PDF byte for byte. Use `make update` to regenerate it. The proofs require no computation.

Use `make visual-update` to regenerate the guide and its page images.
Run `make visual-check` to rebuild in isolation and compare the PDF and
complete set of PNGs byte for byte.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Symplectic Images of Strand-Deletion Subgroups of Braid Groups*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
