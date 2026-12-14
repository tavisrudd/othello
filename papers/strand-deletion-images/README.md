# Symplectic Images of Strand-Deletion Subgroups of Braid Groups

Tavis Rudd · December 2026

[Read the paper](strand_deletion_images.pdf) · [Source](strand_deletion_images.tex)

A pure braid may become trivial whenever any one of several specified
strands is removed. **We determine which integral Burau matrices at
−1 have a single representative passing all those tests.** With at
least five strands we give the exact index, the least principal
congruence level contained in the image and a membership test using
at most three bits per entry after normalization. Four strands give
infinite index as soon as two deletions are required. We determine
the free group images and the integral lifts in that case.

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

## Reading the argument

- [Integral containment](integral.tex) explains how a commutator
  gives a starting level inside the discrete group.
- [Congruence layers](layers.tex) tracks the ends of meridian words.
  Reversal delays diagonal terms. A triangle of commutators recovers
  a missing parity direction.
- [Entry test](recognition.tex) and [successive quotients](steps.tex)
  determine membership and the cost of one more deletion.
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

Run `make` with latexmk and pdfLaTeX to rebuild the PDF. With TeX Live
2025, `make check` rebuilds in a temporary directory, checks the log
and compares the PDF byte for byte. The proofs require no computation.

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
