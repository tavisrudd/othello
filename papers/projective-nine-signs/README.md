# When Do Square Roots over Projective 9-Division Fields Retain Full Degree?

Tavis Rudd · Working notes · December 2026

[Read the paper (PDF)](main.pdf) · [Source](main.tex) · [Geometric argument](geometry.tex) · [Build](#build)

Take the twelve roots of $x^3(x^3-24)^3=j(x^3-27)$ and form their
splitting field over the rationals. At each root adjoin a square root of

$$
(x^2+x+1)(x^2+bx+b^2).
$$

The roots come in four triples. Within each triple the three values
multiply to a square, so two choices of sign suffice. That leaves
eight independent choices at most, for a relative degree of at most 256.

Change a single mark and the exceptions look quite different.

| Mark | As the rational parameter $j$ varies |
|---|---|
| $b=2$ | The degree drops to 128 or less infinitely often. |
| $b=-1$ | The degree is 256 outside a finite set. |

A rational root where the product is a square accounts for the first
answer. For the second we have to rule out infinitely many relations
among radicals at roots that need never be rational individually.

## Which products work?

Choose nonzero rational marks with distinct finite images under the
displayed map to $j$, avoiding 0 and 1728. Form products of the
quadratics $x^2+ax+a^2$ for those marks. Multiply any selection of
the products and cancel squares. Theorem 1.1 gives two tests for
maximal relative degree outside finitely many rational specializations.

- No selection may leave a single quadratic.
- Whenever two survive, their marks must have ratio $-1$, $-3$ or $-1/3$.

For positive marks the test reduces to minimum distance at least three
in a binary code. The paper explains how this distance controls the
genus of the curves detecting a loss of degree. The finiteness proof
does not list the exceptional parameters.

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

Tavis Rudd, *When Do Square Roots over Projective 9-Division Fields Retain Full Degree?*, working notes, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
