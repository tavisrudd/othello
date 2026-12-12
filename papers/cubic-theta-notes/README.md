# Theta Reconstruction of Cubic Threefolds and Their Degenerations

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25111797-blue.svg)](https://doi.org/10.5281/zenodo.25111797) · Originally published 2026-12-12 ([10.5281/zenodo.25111798](https://doi.org/10.5281/zenodo.25111798))

Tavis Rudd · Working notes · December 2026

[Manuscript (PDF)](main.pdf) · [TeX source](main.tex) · [Verification guide](verification/README.md)

On a smooth cubic threefold, a triple point of the theta divisor remembers
the equation of the cubic. At a singular limit even the meaning of the
Taylor coefficients depends on the choice of coordinates. The notes start
by pairing a node with a boundary direction in the period space.

## Abstract

How much of a singular cubic threefold can one recover from a limit
of intermediate Jacobians? We study the cubic Taylor term of a theta
function after rescaling it at the boundary. We give working arguments
for an open immersion on the nodal locus and describe how to recover
cubics with one or two cusps and additional nodes. For two labelled
elliptic tails and a general smooth plane quartic, the calculation gives
56 marked local branches, one for each choice of a bitangent and one of its
two contacts. We track the choices as the quartic acquires nodes.
Near the Segre cubic we give an isogeny criterion in seven period
directions and an argument for stable birational rigidity of a very
general member of a specific nine-dimensional family among smooth
cubic threefolds. Other sections treat minimal curve classes and a
tangent cone at a product of five elliptic curves.

## Reading guide

These working arguments are provisional. The theorem labels identify
the statements to check. The finite computations have a narrower scope
than the geometric arguments.

| Sections | Question | Scope |
| --- | --- | --- |
| 1–2 | What identifies the cubic after smoothing the nodes? | Nodal open immersion and the one-cusp modification, including the full elliptic tail. |
| 3–4 | How do two elliptic tails distinguish the contacts of a bitangent? | Proposed normalization on the stated plane quartic strata. The count of 56 is in a marked chart. Automorphisms can identify choices. |
| 5–6 | How much period variation suffices for reconstruction? | The marked Segre calculation, seven directions for the isogeny test and a stable birational argument for a very general member of one nine-dimensional family. |
| 7 | When can one construct a minimal curve class? | The cyclic transfer is conditional on a fourfold result. |
| 8–10 | What do the equations retain in small examples? | The all-odd tangent cone at five elliptic factors, the binary code of ten rays and a five-mode suppression calculation. |

## Verification

Run `make check` with Nix, uv and GNU Make. This checks the finite
certificates and compares a fresh build with the tracked PDF.
`make verify` runs the finite checks alone. See the
[verification guide](verification/README.md) for the inputs, exact
domains and limits of those checks.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Theta Reconstruction of Cubic Threefolds and Their Degenerations*, working notes, December 2026, DOI [10.5281/zenodo.25111797](https://doi.org/10.5281/zenodo.25111797).

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
