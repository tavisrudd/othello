# Symmetric-Fifth Griffiths Groups for Algebraic j-Invariants

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25144270-blue.svg)](https://doi.org/10.5281/zenodo.25144270) · First public deposit 2026-12-13 ([10.5281/zenodo.25144271](https://doi.org/10.5281/zenodo.25144271))

Tavis Rudd · Working notes · December 2026

[Read the paper (PDF)](https://tavisrudd.github.io/sym5-griffiths-certificates/main.pdf) · [Source](main.tex) · [Build](#build)

We prove that if a number field $F$ has a real place or a place of odd
local degree above 3, then for all but finitely many $j$ in $F$ and
every elliptic curve $E$ over a number field with invariant $j$, the
symmetric-fifth summand of the rational Griffiths group of codimension-three
cycles on E⁵ is infinite-dimensional over both $\overline{\mathbf Q}$ and ℂ.
This field condition is necessary and sufficient for all but finitely
many $j$ in $F$ to admit certificates at the roots of the modular
quartic at a positive lower density of rational primes. A conic detects
the obstruction, and ramification forces independent sign choices
above the lines of $E[3]$. We count the obstructed parameters by height.
For rational $j$, the lower and upper densities of certificate primes
tend to 3/16 or 3/8 as height grows, according as the quartic is
irreducible or reducible over $\mathbf Q$.

**Journal plans.** For journal submission, I intend to consolidate the preprints on infinite-dimensional Griffiths groups and the exceptional parameters. See also [the density theorem](https://github.com/tavisrudd/sym5-griffiths-density), [the finite exceptional set](https://github.com/tavisrudd/sym5-griffiths-exceptional), and [the level-three descents](https://github.com/tavisrudd/sym5-griffiths-level3).

## Two imaginary quadratic fields

In ℚ(√−2), 3 splits and only finitely many parameters escape the test.
In ℚ(i), the number that escape up to absolute multiplicative height $B$
has order $B^{2/3}$ among order $B^4$ parameters. A failed test leaves the
dimension of the cycle group open.

For an individual $j$, test in $k=\mathbf Q(j)$. The two obstructions are
that $k$ contains √−3 or that there exist $t,s$ in $k$ with

$$
j=t^3,\qquad (t+6)^2+3s^2=-108.
$$

Either rules out every degree-one certificate at the four roots.
Away from both, a single coefficient prime depending only on $F$ suffices
outside a finite set. The sharper density bounds allow a finite set of
coefficients and a finite exceptional set depending on the desired accuracy.
For general $k$ we first count prime ideals by norm. Passing to rational
primes costs at most a factor of $[k:\mathbf Q]$ in the lower bound.

For the field test start with Theorem 1.2 and §2. The two limiting
fractions come from the choices in §1.3 and the count in §6.
Section 7 explains why the height calculation needs the field generated
by $j$ itself.

## Mathematical inputs

The [certificate theorem](https://github.com/tavisrudd/sym5-griffiths-density)
turns one successful reduction into cycle classes. The
[cofinite theorem over ℚ](https://github.com/tavisrudd/sym5-griffiths-exceptional)
supplies the sheet cover, its inertia and the geometric inputs for the
affine action. The [level-three exceptional curves](https://github.com/tavisrudd/sym5-griffiths-level3)
concern the finer question of individual rational exceptions.

## Build

With GNU Make and Nix flakes enabled, run `make check` to rebuild
the PDF in an empty directory and compare it byte for byte with
`main.pdf`. Use `make update` to regenerate it after changing the source.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Symmetric-Fifth Griffiths Groups for Algebraic j-Invariants*, working notes, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
