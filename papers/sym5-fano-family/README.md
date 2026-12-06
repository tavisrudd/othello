# Selmer Rank in a Symmetric Fifth-Power Family

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24882643-blue.svg)](https://doi.org/10.5281/zenodo.24882643)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_fano_family.pdf) · [TeX source](sym5_fano_family.tex) · [Verification and replay](verification/README.md)

**This paper proves that the symmetric fifth power of almost every elliptic curve in a one-parameter family has Bloch–Kato Selmer rank at least two.** Two Fano surface cycles supply the classes, and they are also independent in the Griffiths group. "Almost every" means all but $`O(H^{3/2}\log H)`$ parameters of height at most $`H`$, and every smooth parameter in the progression $`7+11155\mathbb Z`$.

## The family and the theorem

Put $`z=(5u^2-729)/(u^2-5)`$ and $`d=z-5`$, and let $`E_u`$ be the elliptic curve

```math
y^2=x^3-27d^2(z+27)(z+243)x+54d^3(z+27)(z^2-486z-19683)
```

over the rational parameter line. The reciprocal parameters $`z`$ and $`729/z`$ supply two Fano surface cycles $`A_u,B_u`$ on $`E_u^5`$, whose Abel–Jacobi classes lie in the seven-adic Bloch–Kato Selmer group of $`\mathrm{Sym}^5 T_7(E_u)(-2)\otimes\mathbb Q_7`$. For a reduced parameter $`u=a/b`$ with $`b>0`$ the height is $`\max(|a|,b)`$; the exceptional set includes the finitely many parameters outside the open of the construction.

The two classes are independent in that Selmer group for density one of the parameters. Two graph evaluations on the fibre $`u=7`$ detect the cycles after reduction modulo seven. They persist in congruence disks at 23 and 97 because the graph evaluation is a formula in the reduced marked cubics, which are constant on each disk; a third disk at five lifts residual independence to rational independence. Quantitative Hilbert irreducibility then applies to a finite cover recording the elliptic representation and both residual cycle classes. The parameter $`z`$ is the Hauptmodul of $`X_0(3)`$, the reciprocal parameter $`729/z`$ is its Fricke image, and the parameter line is the double cover of $`X_0(3)`$ branched over the Fricke pair $`z=5,729/5`$. The cycles and the graph theorem come from [Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve](https://doi.org/10.5281/zenodo.24802771).

## Independence modulo algebraic equivalence

On every fibre where the Selmer independence holds and the curve has no complex multiplication, no nontrivial rational combination of the two cycles is algebraically equivalent to zero, over $`\overline{\mathbb Q}`$ or over $`\mathbb C`$. The Griffiths group of codimension-three cycles on $`E_u^5`$ over $`\mathbb C`$ therefore has rank at least two on the smooth locus of the progression $`7+11155\mathbb Z`$, at $`u=3/2`$, and for all but $`O(H^{3/2}\log H)`$ parameters of height at most $`H`$. No fibre of the progression has complex multiplication, and only finitely many fibres do in all. The two cycles are also independent modulo algebraic equivalence on the geometric generic fibre. The proof runs the argument for the fibre at $`u=7`$ (Proposition 5.3 of the companion paper) on each fibre.

## A fibre outside the progression

At $`u=3/2`$ the curve has equation $`y^2=x^3-3024x-26136`$. The graph rows at 167 and 223 are $`(4,3)`$ and $`(0,5)`$; their determinant is 6 modulo seven. The two named cycles are therefore independent on this fibre as well. [Graph computations](verification/family-graphs/README.md)

The rank statement is a lower bound. The Bloch–Kato conjecture predicts a central zero of order at least two for the corresponding symmetric fifth-power $`L`$-function on these fibres. Exact rank and exact analytic order remain open in the general family.

## Reproducing the results

From this directory, with GNU Make and Nix available, run:

```sh
make manuscript
make release-check
```

The release check compares a freshly built PDF with the tracked file and replays the finite checks in the pinned development environment. The compact graph check assembles the rows from the retained marked sums. The supplement also supplies commands to regenerate those sums. [Verification guide](verification/README.md)

## Citation

Tavis Rudd, *Selmer Rank in a Symmetric Fifth-Power Family*, December 2026, DOI
[10.5281/zenodo.24882643](https://doi.org/10.5281/zenodo.24882643). The repository
is `tavisrudd/sym5-fano-family` on GitHub.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
