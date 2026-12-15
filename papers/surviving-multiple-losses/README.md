# Minimum-Cost Spanning Families under Multiple Subspace Failures

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25171746-blue.svg)](https://doi.org/10.5281/zenodo.25171746) · Originally published 2026-12-14 ([10.5281/zenodo.25171747](https://doi.org/10.5281/zenodo.25171747))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/surviving-multiple-losses/main.pdf) · [TeX source](main.tex)

A purchase supplies a subspace of a finite vector space. We prove
that a cheapest spanning family surviving up to $k$ vulnerable purchase
failures can be found deterministically in
$m\,2^{O(kr\log(r+1))}$ operations for $m$ purchases in rank $r$,
at fixed field size and bounded vulnerable dimension, after input
reduction. Safe purchases may have arbitrary dimension.
A single polynomial evaluation per certificate encodes relations
for all permitted losses. At most $r$ column coefficients
need to be stored individually.

## Building the paper

With Nix flakes enabled, run `make check` to rebuild and compare the PDF byte for byte.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Minimum-Cost Spanning Families under Multiple Subspace Failures*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
