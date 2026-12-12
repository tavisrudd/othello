# Reconstructing the Distribution of Sample Skewness at Fixed Sample Size

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25112671-blue.svg)](https://doi.org/10.5281/zenodo.25112671) · Originally published 2026-12-12 ([10.5281/zenodo.25112672](https://doi.org/10.5281/zenodo.25112672))

Tavis Rudd · Working notes · December 2026

[Manuscript (PDF)](main.pdf) · [Visual companion (PDF)](visual_proof/distribution_visual_proof.pdf) · [TeX source](main.tex) · [Build instructions](verification/README.md)

We prove that a system of n − 2 differential equations reconstructs the density of signed sample skewness from its upper endpoint for n ≥ 3 independent observations from a common normal distribution. How many derivatives does the density alone require? On every interval between critical values we determine the least order of a linear differential equation and of a polynomial differential equation. Allowing nonlinear terms saves exactly one derivative for odd n and none for even n. The proof follows the density around the critical values and computes how its continuations transform. We also obtain sharp bounds for recurrences of the even moments. For six observations the density has order three, its derivative has order two and one real hypergeometric integral gives the density. We evaluate a second period in terms of the density at zero. For this sample size the integral monodromy group is thin. Its image modulo N has index gcd(N, 10)² in the reduction of the integral isometries fixing the radical pointwise. The two exceptional primes come from an index-two inclusion of K3 periods and divisibility by five in the K3 intersection pairing. For seven observations we give a presentation of the monodromy group and prove thinness in signature (1, 4) by reduction across twelve walls. An integral isometry can be matched by monodromy at every modulus exactly when it can be matched modulo 30. This congruence closure has index 480. In its determinant-one subgroup, matrix residues and finite quotients of odd order each separate elements. Every attainable residue occurs with every value in every such quotient.

## Visual companion

Why does a formula for the density need a correction when it crosses a critical value? The first four plates follow the probability on a sphere and show exactly which part of an integral must be removed. Plates 5 and 6 follow a solution around a loop. The last two plates explain why the matrices at three and five must agree on a permutation and how one modulus tests all the others. The [visual guide](visual_proof/distribution_visual_proof.pdf) collects all nine pages. The [manuscript](main.pdf) gives the proofs.

![Cover. Five critical values for six observations, with repeated entries shown at the two roots of a quadratic.](visual_proof/pages/page-1.png)

![Plate 1. Centering and rescaling put the sample on a sphere. For three observations, six arcs give a probability of one third.](visual_proof/pages/page-2.png)

![Plate 2. A line meets a parabola twice. Choosing the two higher entries of a six-observation sample gives fifteen stationary points.](visual_proof/pages/page-3.png)

![Plate 3. Continuing around a critical value adds a segment where a squared radius would be negative. Removing it gives the crossing rule.](visual_proof/pages/page-4.png)

![Plate 4. The six-observation density has a corner and two vertical tangents. A triangular integration region explains how to obtain tail probabilities.](visual_proof/pages/page-5.png)

![Plate 5. A loop can change the solution. Projecting a quadratic surface explains the one-derivative saving for odd sample sizes.](visual_proof/pages/page-6.png)

![Plate 6. Every attainable matrix residue can occur with every value of an odd-order quotient. A path around a cut explains how a sequence of covers separates elements.](visual_proof/pages/page-7.png)

![Plate 7. A loop permutes three letters in the same way at three and five. Only three of nine pairs with matching signs agree.](visual_proof/pages/page-8.png)

![Plate 8. The square classes at three and five determine the sign at seven. The three factors of the index multiply to 480.](visual_proof/pages/page-9.png)

## Reading guide

For six observations, start with Section 4. The density has a corner at zero and a vertical tangent at skewness 1/√2. Section 4.3 gives one real formula for the negative slope on both sides of that tangent. Section 4.2 shows how to integrate it to obtain a density or a tail probability.

For arbitrary sample size, Theorem 1.1 gives the reconstruction. Section 2 derives the equations on the sphere of standardized observations. Section 3 identifies the part of the integral that changes as we cross a critical value.

For moments, go from Sections 2–3 to Section 8. Only the lower bound on coefficient degree needs the linear order theorem.

For minimal orders, start with Theorem 1.2. Sections 5–7 explain why parity matters and how a single interval determines the lower bounds. Section 8 treats moments and the characteristic function. Section 9 gives the integral monodromy group at six observations.

Sections 10–11 explain how the density at zero determines a second integral and how the lattice of periods compares with that of the K3 surface. The absolute evaluation of the density at zero is in [A K3 Period for the Density of Sample Skewness at Zero](https://doi.org/10.5281/zenodo.25111166).

Section 12 determines every congruence image. A single cyclic quotient of order ten accounts for both exceptional primes. The obstruction to splitting at the third cusp selects a cyclic isogeny of degree four.

Section 13 treats seven observations. It uses the vanishing cycles in Section 5 and the density of the monodromy group in Section 7. The twelve walls give an explicit reduction procedure and a group presentation.

Sections 14–15 use this presentation and the Gram matrix. Section 14 constructs a tower of surface groups with trivial intersection and identical matrix images at every modulus. Section 15 determines the images at powers of two and the largest nilpotent congruence quotient of the determinant-one subgroup.

Sections 16–17 describe every matrix image at seven observations. To see why checking the primes separately misses a condition, compare the two permutations in Theorem 16.1. Corollary 16.2 shows that three and five suffice for every solvable congruence quotient. Theorem 17.3 gives the index at an arbitrary modulus.

## Verification

With Nix flakes enabled, run `make check` to rebuild the manuscript, visual companion and seven embedded images and compare each file byte for byte. The mathematical arguments are in the text.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Reconstructing the Distribution of Sample Skewness at Fixed Sample Size*, working notes, December 2026, DOI [10.5281/zenodo.25112671](https://doi.org/10.5281/zenodo.25112671).

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
