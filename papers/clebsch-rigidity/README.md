# Reconstructing the Clebsch Code from Its Deep-Hole Syndrome Locus

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21652792-blue.svg)](https://doi.org/10.5281/zenodo.21652792) · Originally published 2026-07-28 ([10.5281/zenodo.21652793](https://doi.org/10.5281/zenodo.21652793))

[**Open the manuscript (PDF) →**](clebsch_rigidity.pdf) · [Computational companion (PDF)](clebsch_rigidity_computational_companion.pdf) · [Verification guide](verification/README.md)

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
  (Zenodo concept DOI
  [`10.5281/zenodo.21650878`](https://doi.org/10.5281/zenodo.21650878))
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
