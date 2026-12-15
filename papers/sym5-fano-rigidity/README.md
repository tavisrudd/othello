# Two Fano Classes Generate the Generic Symmetric Fifth-Power Cohomology

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25248139-blue.svg)](https://doi.org/10.5281/zenodo.25248139) · Originally published 2026-12-15 ([10.5281/zenodo.25248140](https://doi.org/10.5281/zenodo.25248140))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/sym5-fano-rigidity/sym5_fano_rigidity.pdf) · [TeX source](sym5_fano_rigidity.tex) · [References](refs.bib)

Two Fano surface cycles are known to give independent Selmer classes on all but finitely many rational fibres of an elliptic family over a double cover of X₀(3) for each fixed prime ℓ ≥ 7. **We prove that after normalization they generate the entire first Galois cohomology of the twisted symmetric fifth Tate module over L(u), for every number field L and every prime ℓ ≥ 7.** At five, two punctures coalesce. The cup product identifies the inertia invariants with parabolic cohomology on the special fibre. Two short counts determine the line of vectors with finite local Galois orbit in the direct parabolic space. Its primitive norm generates (19) over ℤ[1/30].

We also prove simultaneous specialization for a growing set of coefficient primes. For any fixed 0 < α < 1/7 and height bound H, we can omit a bounded number of primes from $`[H^\alpha,2H^\alpha]`$, all congruent to one modulo five, independently of the parameter. For a proportion tending to one of rational parameters of height at most H, the joint affine image at the remaining primes is full.

**Journal plans.** For journal submission, I intend to consolidate the preprints on the Fano cycles over the function field and their specializations. See also [specialization in the family](https://github.com/tavisrudd/sym5-fano-family).

## What the basis controls

Theorem 1.1 computes the whole group over the function field. Extending the field of constants never supplies a third direction. On an individual fibre the argument gives a lower bound for Selmer rank. Theorem 1.2 explains why the primitive vector becomes isotropic modulo nineteen while still spanning the fixed space at five.

Theorem 1.3 treats a fixed finite list of primes over any fixed number field. Theorem 1.4 lets the primes grow over ℚ. At scale $`H^{1/8}`$ at most $`O(H^{7/4})`$ rational parameters fail the simultaneous conclusion.

## Inputs and verification

[Selmer Rank in a Symmetric Fifth-Power Family](https://github.com/tavisrudd/sym5-fano-family/tree/v0.10.0) supplies the construction, nonvanishing, normalization and transport of the classes. Its nonvanishing argument uses computer-assisted calculations on one fibre. Section 4 of this paper derives the two additional traces over 𝔽₅ and 𝔽₂₅ by hand.

With Nix flakes enabled, run `make release-check` from this directory. This compares the PDF byte for byte with a clean build using the pinned toolchain. It checks typesetting and reproducibility. The mathematical argument and the companion's computations require separate review.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and Anthropic Claude. Under the author's direction, the systems assisted with proof exploration, literature research, exact computation, verification, and manuscript drafting and revision. The author checked the resulting arguments, computations, code, and cited sources, reviewed and edited all AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Two Fano Classes Generate the Generic Symmetric Fifth-Power Cohomology*, December 2026, repository `tavisrudd/sym5-fano-rigidity`.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
