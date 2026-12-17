# Reconstructing the Clebsch Code from Its Deep-Hole Syndrome Locus

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21652792-blue.svg)](https://doi.org/10.5281/zenodo.21652792) · Originally published 2026-07-28 ([10.5281/zenodo.21652793](https://doi.org/10.5281/zenodo.21652793))

[**Open the manuscript (PDF) →**](https://tavisrudd.github.io/clebsch-rigidity/clebsch_rigidity.pdf) · [Computational companion (PDF)](https://tavisrudd.github.io/clebsch-rigidity/clebsch_rigidity_computational_companion.pdf) · [Verification guide](verification/README.md) · [A conic of missed points determines the six-point configuration (PDF)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf) · [Golden ratio proof (PDF)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf)

## Summary

For a six-arc *A* ⊂ PG(2, 11), its uncovered points are the projective
deep-hole syndromes of the associated [6, 3, 4]₁₁ MDS code. The paper proves
that this locus lies on a conic if and only if *A* is the Clebsch hexagon, in
which case it is the entire conic. Nearest-codeword data therefore reconstruct
the non-GRS code up to monomial equivalence, including its parity-check
geometry and *A*₅ stabilizer.

Coset-leader ambiguity then recovers a conference matrix *B* on six axes up to
switching and global negation. Either representative satisfies *B*² = 5*I*,
and its triangle products recover the support cubic and the integral order
ℤ[*B*] ≃ ℤ[√5]. The proof combines a universal chord-defect identity with
decoder ambiguity and the orbital pentagon. Uniformly, any *k*-arc whose
uncovered locus is a nonsingular conic satisfies
2*k* − 3 ≤ *q* ≤ (*k*(*k* − 1) + 3)/3, reducing each fixed-*k* existence
problem to finitely many fields.

## Visual companions

### A conic of missed points determines the six-point configuration

Reconstructing the Clebsch code from its deep-hole syndrome locus. Read the [print guide](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf).

[![Cover. Six marked points and the geometry forced by their missing directions.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf)

<p>
<a id="geometry-thumbnails" name="geometry-thumbnails"></a><a name="user-content-geometry-thumbnails"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="80" alt="Go to geometry plate 1"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="80" alt="Go to geometry plate 2"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="80" alt="Go to geometry plate 3"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="80" alt="Go to geometry plate 4"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="80" alt="Go to geometry plate 5"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="80" alt="Go to geometry plate 6"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=8"><img src="visual_proof/pages/page-8.png" width="80" alt="Go to geometry plate 7"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=9"><img src="visual_proof/pages/page-9.png" width="80" alt="Go to geometry plate 8"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=10"><img src="visual_proof/pages/page-10.png" width="80" alt="Go to geometry plate 9"></a>
</p>

<details>
<summary><strong>Show or hide all 9 plates</strong></summary>

<a id="geometry-plate-1" name="geometry-plate-1"></a><a name="user-content-geometry-plate-1"></a>[↑ Thumbnails](#user-content-geometry-thumbnails)

[![Plate 1. Nearest-word decoding and its translation into projective geometry.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=2)

<a id="geometry-plate-2" name="geometry-plate-2"></a><a name="user-content-geometry-plate-2"></a>[↑ Thumbnails](#user-content-geometry-thumbnails)

[![Plate 2. Six points, fifteen chords and twelve uncovered directions.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=3)

<a id="geometry-plate-3" name="geometry-plate-3"></a><a name="user-content-geometry-plate-3"></a>[↑ Thumbnails](#user-content-geometry-thumbnails)

[![Plate 3. Triple chord intersections and the secant coverage count.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=4)

<a id="geometry-plate-4" name="geometry-plate-4"></a><a name="user-content-geometry-plate-4"></a>[↑ Thumbnails](#user-content-geometry-thumbnails)

[![Plate 4. Pairings of six vertices bound triple concurrences along each chord.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=5)

<a id="geometry-plate-5" name="geometry-plate-5"></a><a name="user-content-geometry-plate-5"></a>[↑ Thumbnails](#user-content-geometry-thumbnails)

[![Plate 5. A quadratic containing the holes forces an extremal concurrence pattern.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=6)

<a id="geometry-plate-6" name="geometry-plate-6"></a><a name="user-content-geometry-plate-6"></a>[↑ Thumbnails](#user-content-geometry-thumbnails)

[![Plate 6. A projective frame and three concurrences determine the coordinates.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=7)

<a id="geometry-plate-7" name="geometry-plate-7"></a><a name="user-content-geometry-plate-7"></a>[↑ Thumbnails](#user-content-geometry-thumbnails)

[![Plate 7. The golden quadratic fixes the configuration over F₁₁.](visual_proof/pages/page-8.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=8)

<a id="geometry-plate-8" name="geometry-plate-8"></a><a name="user-content-geometry-plate-8"></a>[↑ Thumbnails](#user-content-geometry-thumbnails)

[![Plate 8. Nearest-error supports recover matchings and hexagon combinatorics.](visual_proof/pages/page-9.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=9)

<a id="geometry-plate-9" name="geometry-plate-9"></a><a name="user-content-geometry-plate-9"></a>[↑ Thumbnails](#user-content-geometry-thumbnails)

[![Plate 9. Paired conic directions recover the signs of the conference operator.](visual_proof/pages/page-10.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/guide.pdf#page=10)

</details>

### Why Fifteen Lines Force the Golden Ratio

The [second guide](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf) follows the incidence argument in six plates. How do ten triple concurrences force a quadratic equation? The last two plates trace the consequence for decoder ambiguity and the conference matrix.

[![Cover. Twelve missed directions constrain the six points that drew the chords.](visual_proof/golden-ratio/pages/page-1.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf)

<p>
<a id="golden-ratio-thumbnails" name="golden-ratio-thumbnails"></a><a name="user-content-golden-ratio-thumbnails"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=2"><img src="visual_proof/golden-ratio/pages/page-2.png" width="128" alt="Go to golden ratio plate 1"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=3"><img src="visual_proof/golden-ratio/pages/page-3.png" width="128" alt="Go to golden ratio plate 2"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=4"><img src="visual_proof/golden-ratio/pages/page-4.png" width="128" alt="Go to golden ratio plate 3"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=5"><img src="visual_proof/golden-ratio/pages/page-5.png" width="128" alt="Go to golden ratio plate 4"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=6"><img src="visual_proof/golden-ratio/pages/page-6.png" width="128" alt="Go to golden ratio plate 5"></a>
<a href="https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=7"><img src="visual_proof/golden-ratio/pages/page-7.png" width="128" alt="Go to golden ratio plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="golden-ratio-plate-1" name="golden-ratio-plate-1"></a><a name="user-content-golden-ratio-plate-1"></a>[↑ Thumbnails](#user-content-golden-ratio-thumbnails)

[![Plate 1. Syndromes outside the chords correspond to the hardest decoding errors.](visual_proof/golden-ratio/pages/page-2.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=2)

<a id="golden-ratio-plate-2" name="golden-ratio-plate-2"></a><a name="user-content-golden-ratio-plate-2"></a>[↑ Thumbnails](#user-content-golden-ratio-thumbnails)

[![Plate 2. A triple concurrence changes how many points the fifteen chords cover.](visual_proof/golden-ratio/pages/page-3.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=3)

<a id="golden-ratio-plate-3" name="golden-ratio-plate-3"></a><a name="user-content-golden-ratio-plate-3"></a>[↑ Thumbnails](#user-content-golden-ratio-thumbnails)

[![Plate 3. Twelve holes force ten triple concurrences.](visual_proof/golden-ratio/pages/page-4.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=4)

<a id="golden-ratio-plate-4" name="golden-ratio-plate-4"></a><a name="user-content-golden-ratio-plate-4"></a>[↑ Thumbnails](#user-content-golden-ratio-thumbnails)

[![Plate 4. The five unused matchings force the golden quadratic in a projective normal form.](visual_proof/golden-ratio/pages/page-5.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=5)

<a id="golden-ratio-plate-5" name="golden-ratio-plate-5"></a><a name="user-content-golden-ratio-plate-5"></a>[↑ Thumbnails](#user-content-golden-ratio-thumbnails)

[![Plate 5. Two matchings join to form a hexagon.](visual_proof/golden-ratio/pages/page-6.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=6)

<a id="golden-ratio-plate-6" name="golden-ratio-plate-6"></a><a name="user-content-golden-ratio-plate-6"></a>[↑ Thumbnails](#user-content-golden-ratio-thumbnails)

[![Plate 6. A signed pentagon makes distinct rows of the conference matrix orthogonal.](visual_proof/golden-ratio/pages/page-7.png)](https://tavisrudd.github.io/clebsch-rigidity/visual_proof/golden-ratio/guide.pdf#page=7)

</details>

## Verification and formal companion

The [`verification/`](verification/) directory holds the claim map, trust
manifest, deterministic checker transcripts, validators, and unit tests. The
commutant terminals are unconditional: the `finitegeom` library proves the
reverse containment from explicit five-cycle and three-cycle commutation
equations, while equivariance of the conference operator and integral descent
are kernel-checked.

The main paper's *q* = 11 orbit decomposition has an explicit two-generator
finite certificate, independently checked by the formal gate and the
paper-owned automorphism replay. Its decoding oracle is a structural proof from
chord-incidence identities. Generated *q* = 11 tables are retained only as a
redundant formal cross-check and as evidence for the companion's sharper finite
census claims.

Formal artifacts (exact revisions pinned in
[`FORMAL_COMPANION.json`](FORMAL_COMPANION.json)):

- **Shared library:** [`finitegeom`](https://github.com/tavisrudd/finitegeom)
- **Frozen *q* = 11 certificate:**
  [`finitegeom-clebsch-q11-certificates`](https://github.com/tavisrudd/finitegeom-clebsch-q11-certificates)
- **Compatibility bridge:**
  [`finitegeom-clebsch-rigidity-bridge`](https://github.com/tavisrudd/finitegeom-clebsch-rigidity-bridge)

From this directory, supply clean checkouts at those revisions, the sealed
*q* = 11 Lake pack, and the `finitegeom` human-gate receipt:

```text
nix run .#verify -- \
  --certificate-root /absolute/path/to/finitegeom-clebsch-q11-certificates \
  --finitegeom-root /absolute/path/to/finitegeom \
  --bridge-root /absolute/path/to/finitegeom-clebsch-rigidity-bridge \
  --certificate-pack /absolute/path/to/q11.lake-pack.tar.gz \
  --guarded-finitegeom-run /absolute/path/to/successful/run
```

This verifies sealed certificate evidence and hashes without rebuilding the
*q* = 11 certificate. See [`verification/README.md`](verification/README.md)
for the trust boundary and the separate `nix run .#regenerate` command used
after intentional source changes.

## Build

Rebuild the manuscript and compare the tracked PDF against a deterministic
build:

```text
nix develop .#manuscript --command \
  python3 verification/check_manuscript_build.py
```

## Clebsch: Rigidity from Sparse Shadows

This is Paper I of the six-paper series *Clebsch: Rigidity from Sparse Shadows*. The order is expository: each paper is logically independent of the others.

- **I.** *Reconstructing the Clebsch Code from Its Deep-Hole Syndrome Locus* (this paper)
- **II.** [*Quadratic Trade Rigidity and Cubic Orientation in Conic Matching Quotients*](https://github.com/tavisrudd/clebsch-factorization)
- **III.** [*The Clebsch Cubic: Hitchin's Icosahedral Double Cover and Conference-Matrix Rigidity*](https://github.com/tavisrudd/clebsch-passages)
- **IV.** [*Reconstructing PG(2,13), Its Conic, and Polarity from the Minimum Words of a Binary Conic Code*](https://github.com/tavisrudd/q13-passant-code)
- **V.** [*Chordal and Conference Cubics: Golden Frame Determinants of the Icosahedral Pencil*](https://github.com/tavisrudd/chordal-conference-reconstruction)
- **VI.** [*Equivariant Pfaffian Presentations of the Icosahedral Cubic Pencil*](https://github.com/tavisrudd/icosahedral-cubic-pencil)

Related unnumbered companions: [*Exact Transversal Logical Groups of Quantum MDS–CSS Codes*](https://github.com/tavisrudd/mds-css-transversal-groups) and [*Balanced Cuts of Conference Matrices: Squared-Spectrum Rigidity and Hermitian Holonomy*](https://github.com/tavisrudd/conference-cut-spectra).

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted
with proof exploration, literature research, symbolic and finite computation,
code and formal-proof development, verification, and manuscript drafting and
revision. The author checked the resulting arguments, computations, code, and
cited sources, reviewed and edited all AI-assisted material, and assumes
responsibility for all content.
