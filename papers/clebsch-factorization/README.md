# Quadratic Trade Rigidity and Cubic Orientation in Conic Matching Quotients

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21682217-blue.svg)](https://doi.org/10.5281/zenodo.21682217) · Originally published 2026-07-29 ([10.5281/zenodo.21682218](https://doi.org/10.5281/zenodo.21682218))

This directory contains the manuscript
*Quadratic Trade Rigidity and Cubic Orientation in Conic Matching Quotients*.

[Read the paper (PDF).](https://tavisrudd.github.io/clebsch-factorization/clebsch_factorization.pdf) · [Visual companion (PDF)](https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf)

Restriction to a conic forgets how its marked points were paired into
secants.  The paper classifies the full projective matching orbits whose
conic-quotient evaluation space has a two-valued strength-two trade: exactly
the balanced `B_3/F_7` and `H_3/F_11` orbits survive.  The trade reconstructs
their two unordered sheets, and the first signed tensor moment is the cubic
that orients them and generates the Gorenstein duality of the associated
Artinian reduction.

The matching hypothesis is sharp.  On the ambient fixed line, the matching
point is the only completely reducible Chow point, while `q-2` nonmatching
orbits retain the same trade.  Complete reducibility therefore restores the
faithfulness lost off the matching carrier.  A uniform modular argument
excludes every other matching orbit without a field census.

## Visual companion

Conic restriction, matching trades and the cubic that orients their sheets. Read the [print guide](https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf).

[![Cover. Pairing marked conic points in two ways with the same restriction.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="128" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="128" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="128" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="128" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="128" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="128" alt="Go to proof plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Switching pairs changes secant products but preserves their conic restriction.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Equal low-degree moments give a signed relation among evaluation columns.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Matching orbits over F₇ and F₁₁ yield two sheets with identical quadratic data.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. The first nonzero signed moment is a translation-invariant cubic.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The determinant character constrains the classification of two-valued trades.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Quadratic balance persists along a conic-fibre direction after factorization is lost.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/clebsch-factorization/visual_proof/guide.pdf#page=7)

</details>

## Files

- `clebsch_factorization.tex`: manuscript source.
- `clebsch_factorization.pdf`: paper PDF.
- `verification/statement_identity.json`: exact identity of every
  theorem-like statement.
- `verification/trust_manifest.json`: proof-mode and evidence mapping.
- `verification/evidence_fingerprint.json`: normalized review-source and
  environment fingerprint.
- `verification/verify_release.py`: aggregate local verification entry point.
- `verification/check_release_boundary.py`: adversarial checks for the pinned
  source, terminal, and displayed-digest boundary.

## Verification

From the repository root, run:

```text
python3 verification/verify_release.py
```

The aggregate checks statement identity, exact trust-ledger coverage,
checksum manifests, primary certificates and independent replays, the
generic first-wall and shared-radial bundles, the arithmetic-gluing and
hyperplane-square, Hilbert-symmetry, and Paper-II-structural Lean gates, the
PDF build, and a manuscript-warning scan.
The formal and computational trust boundaries are described in the manuscript
and in `verification/README.md`.

The separately distributed formal companion is
[`finitegeom`](https://github.com/tavisrudd/finitegeom).

## Clebsch: Rigidity from Sparse Shadows

This is Paper II of the six-paper series *Clebsch: Rigidity from Sparse Shadows*. The order is expository: each paper is logically independent of the others.

- **I.** [*Reconstructing the Clebsch Code from Its Deep-Hole Syndrome Locus*](https://github.com/tavisrudd/clebsch-rigidity)
- **II.** *Quadratic Trade Rigidity and Cubic Orientation in Conic Matching Quotients* (this paper)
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
