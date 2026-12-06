# Selmer Rank in a Symmetric Fifth-Power Family

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24882643-blue.svg)](https://doi.org/10.5281/zenodo.24882643)

**Two Fano surface cycles give a seven-adic Bloch–Kato Selmer rank of at least two on a density-one set of rational parameters.** For parameters of height at most $H$, the number of exceptions is $O(H^{3/2}\log H)$. The cycles are also independent at every smooth parameter in the progression $7+11155\mathbb Z$ where the marked construction is defined.

Tavis Rudd, December 2026. [Manuscript (PDF)](sym5_fano_family.pdf) · [TeX source](sym5_fano_family.tex)

The representation is $\mathrm{Sym}^5 T_7(E_u)(-2)\otimes\mathbb Q_7$. For a reduced parameter $u=a/b$ with $b>0$, the height is $\max(|a|,b)$. The density counts parameters on the rational line. Its exceptional set includes the finitely many parameters outside the open of the construction.

Two graph evaluations on the fibre $u=7$ detect the cycles after reduction modulo seven. They persist in congruence disks at 23 and 97. A third disk at five ensures that residual independence lifts to rational independence. Quantitative Hilbert irreducibility then applies to a finite cover that records the elliptic representation and both residual cycle classes. The definition of the cycles and the graph theorem come from [Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve](https://doi.org/10.5281/zenodo.24802771).

### Independence modulo algebraic equivalence

On every fibre where the Selmer independence holds and the curve has no complex multiplication, no nontrivial rational combination of the two cycles is algebraically equivalent to zero, over $\overline{\mathbb Q}$ or over $\mathbb C$. The Griffiths group of codimension-three cycles on $E_u^5$ over $\mathbb C$ therefore has rank at least two on the smooth locus of the progression $7+11155\mathbb Z$, at $u=3/2$, and for all but $O(H^{3/2}\log H)$ parameters of height at most $H$. No fibre of the progression has complex multiplication, and only finitely many fibres do in all. The two cycles are also independent modulo algebraic equivalence on the geometric generic fibre. The proof runs the argument for the fibre at $u=7$ (Proposition 5.3 of the earlier paper) on each fibre.

### A fibre outside the progression

At $u=3/2$ the curve has equation $y^2=x^3-3024x-26136$. The graph rows at 167 and 223 are $(4,3)$ and $(0,5)$; their determinant is 6 modulo seven. The two named cycles are therefore independent on this fibre as well. [Graph computations](verification/family-graphs/README.md)

The rank statement is a lower bound. The Bloch–Kato conjecture predicts a central zero of order at least two for the corresponding symmetric fifth-power $L$-function on these fibres. Exact rank and exact analytic order remain open in the general family.

### Verification

From this directory, with GNU Make and Nix available, run:

```sh
make manuscript
make release-check
```

The release check compares a freshly built PDF with the tracked file and replays the finite checks in the pinned development environment. The compact graph check assembles the rows from the retained marked sums. The supplement also supplies commands to regenerate those sums. [Verification guide](verification/README.md)

## Citation

Tavis Rudd, *Selmer Rank in a Symmetric Fifth-Power Family*, draft, December 2026, DOI
[10.5281/zenodo.24882643](https://doi.org/10.5281/zenodo.24882643). The repository
is `tavisrudd/sym5-fano-family` on GitHub.
