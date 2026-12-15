# Symplectic Images of Strand-Deletion Subgroups of Braid Groups

Tavis Rudd · December 2026

[Read the paper](strand_deletion_images.pdf) · [Source](strand_deletion_images.tex)

Which integral Burau matrices at −1 have a pure braid representative that becomes trivial upon deletion of any one of a prescribed set of strands? For at least five strands we determine the images, indices and least contained principal congruence levels. The first and last letters of meridian words control which classes lift. After dividing the matrix increment by its initial power of two, membership uses at most three bits per entry in suitable coordinates. We compute intersection indices using only requests of maximum size or one smaller. For sets of at least five strands a graph describes all feasible choices. With the size as input, existence is NP-complete and counting is #P-complete, even for pure braid words with commuting images. For every matrix in the reduction the shortest lift has quadratic length in the number of strands. On four strands two or more deletion conditions give infinite index. We describe the images by their free group projections and integral lifts.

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
by this reduction has a pure word of quadratic length in the number
of strands. Even if purity is dropped, a shorter order is impossible
because every wire contributes to a large determinant.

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

[Brendle and Margalit’s correction](https://doi.org/10.1515/crelle-2023-0093)
explains the distinction between individual representatives and a
common one. [Lupini’s Theorem 1.1](https://doi.org/10.5281/zenodo.25124246)
establishes the level-four obstruction and finite index of the
intersection with level four for at least five strands, and the sharp
outer depth for at least three deletions. Section 3 recovers these
conclusions from the full layer calculation.

## Build

With Nix flakes enabled, run `make check` to rebuild in a temporary directory, check the log and compare the PDF byte for byte. Use `make update` to regenerate it. The proofs require no computation.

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
