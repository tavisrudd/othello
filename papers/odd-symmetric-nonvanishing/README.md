# Simultaneous Nonvanishing of Odd Symmetric Power L-Functions in Abelian Extensions

Tavis Rudd · December 2026

[Manuscript (PDF)](odd_symmetric_nonvanishing.pdf) · [TeX source](odd_symmetric_nonvanishing.tex) · [References](refs.bib)

We prove simultaneous central nonvanishing for twists of a finite list of odd symmetric powers of non-CM elliptic curves over ℚ. The list may include quadratic twists. **Assume that every initial central value is nonzero.** We construct one totally real, tamely ramified abelian extension over which every finite-order character preserves simultaneous nonvanishing.

Every finite abelian group whose order has only sufficiently large prime divisors occurs as a quotient of the Galois group. We can arrange that all decomposition groups are cyclic and the field contains only finitely many elements of bounded height. For each nontrivial finite abelian group whose order has only sufficiently large prime divisors, we give a lower bound for the number of fields with that group and absolute discriminant at most X for which simultaneous nonvanishing holds.

## Which characters work?

For a single sufficiently large prime ℓ, we select a positive-density set of conductor primes. Every finite product of local characters of ℓ-power order on this set works, even when their orders differ.

When several order primes occur, the proof retains a nonzero period for each old character. For each representation we evaluate a fixed complex cohomology class on integral cycles. The resulting component pairings lie in a fixed finitely generated additive group as the conductor varies. Fourier inversion allows us to adjust the new characters at finitely many auxiliary primes so that all the required twists work together.

## Checking the PDF

With GNU Make and Nix flakes enabled, run `make release-check` from this directory. This compares the PDF byte for byte with a clean build using the pinned toolchain. The mathematical argument uses no numerical certificates.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and Anthropic Claude. Under the author's direction, the systems assisted with proof exploration, literature research, exact computation, verification, and manuscript drafting and revision. The author checked the resulting arguments, computations, code, and cited sources, reviewed and edited all AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Simultaneous Nonvanishing of Odd Symmetric Power L-Functions in Abelian Extensions*, December 2026.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
