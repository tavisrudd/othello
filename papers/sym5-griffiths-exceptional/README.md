# Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants

Tavis Rudd · December 2026

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24942644-blue.svg)](https://doi.org/10.5281/zenodo.24942644) · Originally published 2026-12-07 ([10.5281/zenodo.24942645](https://doi.org/10.5281/zenodo.24942645))

[Manuscript (PDF)](https://tavisrudd.github.io/sym5-griffiths-exceptional/sym5_griffiths_exceptional.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf) · [TeX source](sym5_griffiths_exceptional.tex) · [Verification guide](verification/README.md)

**We prove that for all but finitely many rational numbers j, and for every elliptic curve E over a number field with j-invariant j, the symmetric-fifth summand of the rational Griffiths group of codimension-three cycles on E⁵ is infinite-dimensional, both over $`\overline{\mathbb Q}`$ and over ℂ.**

The finite exceptional set is not effective. The Abel–Jacobi classes of a family of Fano-surface cycles over an open subset of the modular curve X₀(3) define torsors modulo primes ℓ, whose geometric monodromy is the full affine group once the torsor is nontrivial. A gonality bound for affine covers leaves only finitely many trivial specializations of degree at most four, and a Galois-image criterion turns a nontrivial specialization into local certificates outside finitely many j. At the prime 7 alone, the method reaches every rational j outside a finite set and the images of three modular curves of level 7. An integral Betti class carries a single nonvanishing modulo 7 to all but finitely many coefficient primes, so changing the prime removes these infinite families without further geometric computation.

**Journal plans.** For journal submission, I intend to consolidate the preprints on infinite-dimensional Griffiths groups and the exceptional parameters. See also [the density theorem](https://github.com/tavisrudd/sym5-griffiths-density), [the field criterion](https://github.com/tavisrudd/sym5-griffiths-certificates), and [the level-three descents](https://github.com/tavisrudd/sym5-griffiths-level3).

## Visual companion

Why can changing one prime remove three infinite families of possible exceptions? The [six-plate guide](https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf) follows the quartic parameters to a cover of gonality at least ten. A loop around 5 then explains why the same family of cycles works at larger coefficient primes. The manuscript supplies the specialization theorem, the group calculations and the genus bounds. The finite exceptional set remains ineffective.

The [height comparison](https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=2) measures this same cycle B on 176c2. Here the proof uses its nonzero class at 23 and needs no height estimate.

[![Cover. Transport around the puncture at 5 reverses a vector in the symmetric fifth power.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="128" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="128" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="128" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="128" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="128" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="128" alt="Go to proof plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Four opposite pairs in the 3-torsion plane give four cyclic subgroups. A class modulo 7 has nonzero localization at 23.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Six monomials give the translation space. A nonzero translation modulo 7 moves every point in an orbit of length seven.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. The two bounds at 7 both exceed nine squared. Gonality at least ten rules out infinitely many points of degree at most four by Faltings–Frey.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. A four-cycle exchanges diagonals. A translation of order seven has trivial image in a common quotient of order divisible only by two and three.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The sign change kills invariant sections modulo odd primes. The example of eleven times a primitive vector survives modulo seven and vanishes modulo eleven.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. At a suitable larger prime, the modular curves have genus at least two. Four finite sets account for all possible rational exceptions.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=7)

</details>

## Method

The cycles are the Fano-surface cycles Xₜ of *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over ℚ* (the companion paper), attached to a parameter t on X₀(3) with j = J₃(t). That paper shows that one local certificate, a prime p with a residue satisfying five local conditions, makes the symmetric-fifth summand infinite-dimensional for every curve whose j-invariant reduces into the certificate's cycle. The results here are proved relative to that paper: they use its certificate machinery for a general coefficient prime and its computer-assisted certificate at 23.

1. **The torsor.** For every prime ℓ not dividing 30, the mod-ℓ Abel–Jacobi classes of all Xₜ are the specializations of one class on the open curve U = ℙ¹ ∖ {0, ∞, 5, −27}, constructed from a relative cycle class and the Leray filtration. Its torsor has affine monodromy 𝒜 ⋊ SL₂(𝔽ℓ) as soon as the class is nonzero, with branch orders ℓ, ℓ, 6, 2 over the four punctures. The class is nonzero at ℓ = 7 because of the certificate at 23 of the companion paper, and an integral Betti class of the family transports this to all but finitely many ℓ.
2. **The Galois-image criterion.** Every condition of a certificate at a place of ℚ(w), for a root w of (X+27)(X+3)³ − jX, is a Frobenius condition in one finite Galois extension. When the mod-ℓ image contains SL₂(𝔽ℓ) and the torsor fibre over w is nonzero, Goursat's lemma decouples the coefficient prime from the level-3 conditions (for ℓ ≡ 3 mod 4).
3. **Level three.** An exact subgroup search in a group of order 165888 shows that the level-9 and sibling-sign image of the Galois group of every rational j outside a finite set meets the certificate set; the obstructions are eight curves of genus 99 to 2965.
4. **Finiteness.** Translating a function on the torsor curve by its monodromy group and comparing genera through the branch datum shows that the torsor has gonality at least 10 for every ℓ, so only finitely many parameters of degree at most four have vanishing fibre (Faltings–Frey). For ℓ ≡ 3 mod 4 with ℓ ≥ 23 every modular curve of a maximal non-surjective mod-ℓ image has genus at least two (Serre's classification and Riemann–Hurwitz), so only finitely many rational j have non-surjective image.

Theorem 1.2, at the prime 7, is the same chain with the surjectivity of the mod-7 image as a hypothesis. Section 2 of the manuscript, the proof map, names the statement that carries each step.

## Verification

Run `make visual` to rebuild the guide in isolation and compare the PDF and all seven page images byte for byte. Run `make visual-update` to refresh them.

| Claim                                                                                      | Status                                                                                                                                                          | How to check                    |
| ------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Family class, specialization, monodromy, integral class, criterion, gonality, genus bounds | proved in the manuscript                                                                                                                                        | reading                         |
| Certificate machinery for a general coefficient prime; certificate at 23                   | imported from the companion paper (the latter computer-assisted)                                                                                                | the companion paper             |
| Singular members of the pencil; identities in ℚ(s)[v] and on X₀(9); Kodaira types          | exact computation (Singular, PARI/GP, Python); identities twice                                                                                                 | `make check`                    |
| Monodromy tuples at 7; local orders and signature bound of the torsor; gonality thresholds | exact enumeration and arithmetic, checks of hand proofs; an optional second program for the tuples needs an external library                                    | `make check`                    |
| P₈, sheets and branch data; level-9 and S₄ facts; local classes in Γ                       | exact computation (PARI/GP, Python, GAP)                                                                                                                        | `make check`                    |
| The eight maximal avoiding subgroups and their genera                                      | exact subgroup search (GAP), unpruned second search with the same GAP routines, so completeness rests on GAP; each group rechecked from its generators (Python) | `make check`, `make full-check` |
| Genera of X₀(ℓ), X_s⁺(ℓ), X_ns⁺(ℓ) for 5 ≤ ℓ ≤ 61; thresholds; the example ℓ = 17; split determinant fibres for 7 ≤ ℓ < 300 | exact computation, checked against the closed formulas; an optional second program needs an external library | `make check` |
| Statement map, import and evidence registries, ledes, disclosures, vocabulary              | source consistency only, no mathematics                                                                                                                         | `make check`                    |
| Committed PDF equals a clean build of the sources                                          | build reproducibility only                                                                                                                                      | `make release-check`            |

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content. Exact
computations used Python, PARI/GP, GAP and Singular.

## Citation

Tavis Rudd, *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants*, December 2026, DOI
[10.5281/zenodo.24942644](https://doi.org/10.5281/zenodo.24942644).

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
