# Reconstructing the Distribution of Sample Skewness at Fixed Sample Size

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25112671-blue.svg)](https://doi.org/10.5281/zenodo.25112671) · Originally published 2026-12-12 ([10.5281/zenodo.25112672](https://doi.org/10.5281/zenodo.25112672))

Tavis Rudd · Working notes · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/skewness-distribution/main.pdf) · [Visual companion (PDF)](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf) · [TeX source](main.tex) · [Build instructions](verification/README.md)

How can we recover the exact density of signed sample skewness from its behaviour at one end of its range? For n ≥ 3 independent observations from a common normal distribution, we give a system of n − 2 differential equations that carries the density across every critical value. On each interval between critical values we determine the least order of a scalar differential equation for the density. Allowing polynomial nonlinearities saves one derivative for odd n and none for even n. We also obtain sharp bounds for recurrences of the even moments. Continuing solutions around the critical values gives a group of transformations called monodromy. For six observations one real hypergeometric integral gives the density. Periods of a K3 surface explain the two exceptional primes in the matrix reductions of the monodromy group. For seven observations the group has infinite index in the integral orthogonal group, yet an integral isometry can be matched by monodromy at every modulus exactly when it can be matched modulo 30. The resulting congruence closure has index 480. Finite quotients of odd order separate the elements of determinant-one monodromy but miss an involution in its integral congruence closure.

## Visual companion

Why does a formula for the density need a correction when it crosses a critical value? The first four plates follow the probability on a sphere and show exactly which part of an integral must be removed. Plates 5 and 6 follow a solution around a loop. The last two plates explain why the matrices at three and five must agree on a permutation and how one modulus tests all the others. The [visual guide](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf) collects all nine pages. The [manuscript](https://tavisrudd.github.io/skewness-distribution/main.pdf) gives the proofs.

[![Cover. Five critical values for six observations, with repeated entries shown at the two roots of a quadratic.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=8"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
<a href="https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=9"><img src="visual_proof/pages/page-9.png" width="110" alt="Go to proof plate 8"></a>
</p>

<details>
<summary><strong>Show or hide all 8 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Centering and rescaling put the sample on a sphere. For three observations, six arcs give a probability of one third.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. A line meets a parabola twice. Choosing the two higher entries of a six-observation sample gives fifteen stationary points.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Continuing around a critical value adds a segment where a squared radius would be negative. Removing it gives the crossing rule.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The six-observation density has a corner and two vertical tangents. A triangular integration region explains how to obtain tail probabilities.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. A loop can change the solution. Projecting a quadratic surface explains the one-derivative saving for odd sample sizes.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Every attainable matrix residue can occur with every value of an odd-order quotient. A path around a cut explains how a sequence of covers separates elements.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. A loop permutes three letters in the same way at three and five. Only three of nine pairs with matching signs agree.](visual_proof/pages/page-8.png)](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=8)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. The square classes at three and five determine the sign at seven. The three factors of the index multiply to 480.](visual_proof/pages/page-9.png)](https://tavisrudd.github.io/skewness-distribution/visual_proof/distribution_visual_proof.pdf#page=9)

</details>

## Reading guide

For six observations, start with Section 4. The density has a corner at zero and a vertical tangent at skewness 1/√2. Section 4.3 gives one real formula for the negative slope on both sides of that tangent. Section 4.2 shows how to integrate it to obtain a density or a tail probability.

For arbitrary sample size, Theorem 1.1 gives the reconstruction. Section 2 derives the equations on the sphere of standardized observations. Section 3 identifies the part of the integral that changes as we cross a critical value.

For moments, go from Sections 2–3 to Section 8. Only the lower bound on coefficient degree needs the linear order theorem.

For minimal orders, start with Theorem 1.2. Sections 5–7 explain why parity matters and how a single interval determines the lower bounds. Section 8 treats moments and the characteristic function. Section 9 gives the integral monodromy group at six observations.

Sections 10–11 explain how the density at zero determines a second integral and how the lattice of periods compares with that of the K3 surface. The absolute evaluation of the density at zero is in [A K3 Period for the Density of Sample Skewness at Zero](https://github.com/tavisrudd/skewness-k3).

Section 12 determines every congruence image. A single cyclic quotient of order ten accounts for both exceptional primes. The obstruction to splitting at the third cusp selects a cyclic isogeny of degree four.

Section 13 treats seven observations. It uses the vanishing cycles in Section 5 and the density of the monodromy group in Section 7. The twelve walls give an explicit reduction procedure and a group presentation.

Sections 14–15 use this presentation and the Gram matrix. Section 14 constructs a tower of surface groups with trivial intersection and identical matrix images at every modulus. Section 15 determines the images at powers of two and the largest nilpotent congruence quotient of the determinant-one subgroup.

Sections 16–17 describe every matrix image at seven observations. To see why checking the primes separately misses a condition, compare the two permutations in Theorem 16.1. Corollary 16.2 shows that three and five suffice for every solvable congruence quotient. Theorem 17.3 gives the index at an arbitrary modulus. Corollary 17.4 exhibits a difference that no matrix reduction can detect.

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
