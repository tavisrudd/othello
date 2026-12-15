# Forced Frobenius Ratios in Conjugate-Orthogonal Weil Representations

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25196853-blue.svg)](https://doi.org/10.5281/zenodo.25196853) · Originally published 2026-12-14 ([10.5281/zenodo.25196854](https://doi.org/10.5281/zenodo.25196854))

Tavis Rudd · December 2026

[Read the paper](https://tavisrudd.github.io/frobenius-avoidance/frobenius_avoidance.pdf) · [Source](frobenius_avoidance.tex) · [Verification](verification/README.md)

**We determine which finite sets of residual Frobenius ratios can
be avoided for every finite list of forbidden eigenvalues in
an irreducible conjugate-orthogonal Weil representation.**
We fix an unramified
quadratic extension of a $p$-adic field, with $p$ odd, and an
even dimension $n$. The eigenvalues themselves can always avoid
any finite set. Arbitrary simultaneous exclusions of eigenvalues and
ratios are possible exactly when twice the prime-to-$p$ part of
$n$ divides $q^2-1$, where $q$ is the residue cardinality of
the ground field. For a given ratio set, the obstruction comes from
one Frobenius cycle on the blocks obtained by decomposing each
inertia constituent over wild inertia.
We realize the permitted cycle lengths by induction and vary the
products around paired cycles by changing the Frobenius lift.
For a single forbidden ratio, at most two irreducible summands suffice
on a common lift, and sometimes both are necessary.

## Why simultaneous exclusions matter

Take dimension ten, residue cardinality three and coefficient prime
seven. Forbid as eigenvalues all roots of $X^{2j}=1$ for $1\le j\le10$.
One can exclude −1 as a ratio. One can also exclude a primitive
fifth root. Requiring both exclusions rules out every irreducible
choice. The difference is visible in a single Frobenius
cycle, whose roots have ratios that survive changing its scalar.

The [obstruction](obstruction.tex) applies to either conjugate sign.
The [construction](construction.tex) has positive Weil sign, finite
image and absolutely irreducible reduction for every coefficient
prime different from $p$. The [choice theorems](choices.tex)
distinguish preparing several representations to choose from and
using several summands at once. The [application](application.tex)
treats the supercuspidal question in Peng's Appendix A.

## Checking the paper

All proofs are in the text. The commands below use the pinned Nix
environment. The source checks compare statements, imports and
metadata. The release check also rebuilds the PDF byte for byte.

```sh
make check
make release-check
```

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Forced Frobenius Ratios in Conjugate-Orthogonal Weil Representations*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
