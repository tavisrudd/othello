# Selmer Rank in a Symmetric Fifth-Power Family

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24882643-blue.svg)](https://doi.org/10.5281/zenodo.24882643) · Originally published 2026-12-06 ([10.5281/zenodo.24882644](https://doi.org/10.5281/zenodo.24882644))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/sym5-fano-family/sym5_fano_family.pdf) · [TeX source](sym5_fano_family.tex) · [Verification and replay](verification/README.md)

**For each fixed prime $`\ell\ge7`$, two Fano surface cycles give independent Bloch–Kato Selmer classes over $`\mathbb Q`$ for the symmetric fifth power of $`E_u`$ at all but finitely many rational parameters $`u`$.** The family comes from the pencil of $`A_5`$-invariant cubic threefolds over a double cover of $`X_0(3)`$. After a common normalization the classes span a saturated lattice. An enlargement of index $`s`$ becomes integral over a number field of degree $`s^6`$, and every field realizing that enlargement has degree divisible by $`s^6`$. The exceptional set is ineffective and may depend on the prime. On $`X_0(3)`$ itself we prove that a positive lower proportion of rational parameters by height have symmetric fifth root number +1 and central vanishing order at least two.

**Journal plans.** For journal submission, I intend to consolidate the preprints on the Fano cycles over the function field and their specializations. See also [generation over the function field](https://github.com/tavisrudd/sym5-fano-rigidity).

## The family and the theorem

Put $`z=(5u^2-729)/(u^2-5)`$ and $`d=z-5`$, and let $`E_u`$ be the elliptic curve

```math
y^2=x^3-27d^2(z+27)(z+243)x+54d^3(z+27)(z^2-486z-19683)
```

over the rational parameter line. The reciprocal parameters $`z`$ and $`729/z`$ supply two Fano surface cycles $`A_u,B_u`$ on $`E_u^5`$, whose Abel–Jacobi classes lie in the seven-adic Bloch–Kato Selmer group of $`\mathrm{Sym}^5 T_7(E_u)(-2)\otimes\mathbb Q_7`$. For a reduced parameter $`u=a/b`$ with $`b>0`$ the height is $`\max(|a|,b)`$; the exceptional set includes the finitely many parameters outside the open of the construction.

We divide the family classes by the content of a Betti class before specialization. The content is prime to seven. Its other prime factors are unknown. The two classes have opposite signs under $`u\mapsto-u`$. Four multiplicative fibres force the covers detecting loss of independence modulo $`\ell`$ to have genus at least two. Faltings’s theorem gives finiteness. On the subgroup fixing all elliptic $`\ell`$-power torsion the two cocycles take every pair of integral values. This explains the exponent six, the rank of the symmetric fifth power. Dividing both basis classes by $`\ell`$ requires degree at least $`\ell^{12}`$, and that degree suffices. These are divisions of cohomology classes modulo torsion.

At seven there is also an explicit progression $`7+11155\mathbb Z`$. Two graph evaluations on the fibre $`u=7`$ detect the cycles after reduction modulo seven. They persist in congruence disks at 23 and 97 because the graph evaluation is a formula in the reduced marked cubics, which are constant on each disk; a third disk at five lifts residual independence to rational independence. Quantitative Hilbert irreducibility then applies to a finite cover recording the elliptic representation and both residual cycle classes. The parameter $`z`$ is the Hauptmodul of $`X_0(3)`$, the reciprocal parameter $`729/z`$ is its Fricke image, and the parameter line is the double cover of $`X_0(3)`$ branched over the Fricke pair $`z=5,729/5`$. The cycles and the graph theorem come from [Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve](https://github.com/tavisrudd/sym5-fano-selmer).

## Independence modulo algebraic equivalence

On every fibre where the Selmer independence holds and the curve has no complex multiplication, no nontrivial rational combination of the two cycles is algebraically equivalent to zero, over $`\overline{\mathbb Q}`$ or over $`\mathbb C`$. The Griffiths group of codimension-three cycles on $`E_u^5`$ over $`\mathbb C`$ therefore has rank at least two on the progression $`7+11155\mathbb Z`$, at $`u=3/2`$, and for all but finitely many rational parameters. No fibre of the progression has complex multiplication, and only finitely many fibres do in all. The two cycles are also independent modulo algebraic equivalence on the geometric generic fibre. The proof runs the argument for the fibre at $`u=7`$ (Proposition 5.3 of the companion paper) on each fibre.

## The Fricke involution

The map $`u\mapsto 27/u`$ sends $`z`$ to $`729/z`$. A three-isogeny $`\psi_u\colon E_u\to E_{27/u}`$ carries $`B_u`$ to $`A_{27/u}`$ and $`A_u`$ to $`[3]_*B_{27/u}`$, so independence holds at $`u`$ exactly when it holds at $`27/u`$. The parameters $`u`$ and $`-u`$ give the same curve, with the same cycle $`A`$ and opposite cycles $`B`$. On a fibre where the two classes are independent, matching the names of the cycles at $`u`$ and $`27/u`$ defines a formal operator on their span, not induced by an endomorphism of the curve or its Selmer group. Its characteristic polynomial $`X^2-3^5`$ is irreducible over $`\mathbb Q_7`$, so $`A\pm B`$ are not eigen-combinations. The sign in the relation at 653 left open by the companion paper is a choice of labelling; the unsigned relation remains open.

## The full modular curve

Over $`X_0(3)`$ itself, with $`\delta(z)=(5z-729)/(z-5)`$, the direct cycle $`A_z`$ lives on $`E_z^5`$ and the reciprocal cycle $`B_z`$ on the fifth power of the quadratic twist of $`E_z`$ by $`\delta(z)`$. For each fixed prime ℓ ≥ 7, outside finitely many rational parameters, the two normalized classes span a saturated plane over the field obtained by adjoining the square root of δ(z). On a nonsquare slice one class lies in each eigenspace. Over the rationals this gives one class for each of the curve and its twist. A three-isogeny identifies $`B_z`$ with $`A_{729/z}`$. At seven the curves $`E_z`$ can have good, additive potentially good, or potentially multiplicative reduction; a general local lemma, proved separately in the potentially good and potentially multiplicative cases, ($`H^1_g=H^1_f`$ for $`\mathrm{Sym}^5V_7(E)(-2)`$ over $`\mathbb Q_7`$) puts the classes in the Selmer group.

For $`\gg H^2`$ rational $`z`$ of height at most $`H`$ the symmetric fifth power has sign +1, a zero of order at least two at 3 and a nonzero rational Selmer class at 29. We count disjoint pairs $`z,729/z`$ with $`\delta(z)<0`$ and both signs positive. [Quadratic transfer at 29](https://doi.org/10.5281/zenodo.24802771) forces the product of the two central values to vanish. Either member can supply the zero. The count gives no such conclusion on the rational u-line.

Fix any imaginary quadratic field and restrict to the parameters for which adjoining the square root of δ(z) gives that field. One coefficient prime works throughout the slice by [quadratic transfer at varying primes](https://doi.org/10.5281/zenodo.24802771) (v0.11.0, Theorem 6.19). The product of the two central values vanishes with finitely many exceptions. Among the parameters on this slice a positive lower proportion by height have sign +1 and central order at least two over the rationals.

## A fibre outside the progression

At $`u=3/2`$ the curve has equation $`y^2=x^3-3024x-26136`$. The graph rows at 167 and 223 are $`(4,3)`$ and $`(0,5)`$; their determinant is 6 modulo seven. The two named cycles are therefore independent on this fibre as well. [Graph computations](verification/family-graphs/README.md)

## Root numbers and the predicted order of vanishing

The product of the local root numbers of $`L(\mathrm{Sym}^5E_u,s)`$ at primes $`p\ge5`$, $`p\ne11`$, is proved from Rohrlich's local root numbers. A formula for the remaining factors at 2, 3 and 11 is a numerical observation: it is fitted to PARI/GP signs and agrees with them on every parameter of height at most 4000. About half of these parameters have sign $`-1`$. The Bloch–Kato conjecture predicts a central zero of order at least two wherever the theorem applies, and of order at least three, with odd Selmer rank by parity, where the sign is $`-1`$. These are predictions, not theorems.

At the sign $`-1`$ fibre $`u=9/5`$ (curve $`y^2=x^3-72x-36`$, conductor 6480) the two classes are independent in the Selmer group (computer-assisted proof). The conductor, sign and bad Euler factors of the symmetric fifth power are PARI/GP inputs. Numerically, an interval evaluation with explicit rounding and tail bounds gives $`|L'(3)|<1.94\cdot10^{-12}`$ and Watkins' sympow gives $`L'''(3)/3!\approx176.10`$ without error control, as expected of a triple zero. [Root-number census and the fibre at 9/5](verification/README.md)

## Reproducing the results

The [Lean companion](lean/README.md) covers parts of the arguments about cocycles, division degrees and affine inertia. It also verifies the count of distinct parameters from disjoint Fricke pairs, assuming the sieve and arithmetic inputs. The sign formula, quadratic transfer and functional equation remain external.

From this directory, with GNU Make and Nix available, run:

```sh
make manuscript
make release-check
```

The release check compares a freshly built PDF with the tracked file and replays the finite checks in the pinned development environment. It does not regenerate the graph sums: it re-checks the geometric hypotheses and transports and assembles the graph rows from the retained marked sums. Regenerating the line domains and marked sums is a separate, longer replay that needs SageMath: `bash verification/replay.sh --graphs-full` for $`u=3/2`$ and `verification/fibre-9-5/graphs/replay.sh` for $`u=9/5`$. The manuscript's appendix lists the inputs of each row and their assembly. The two graph rows at $`u=7`$ are imported from the companion paper and are certified there. [Verification guide](verification/README.md)

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and Anthropic Claude. Under the author's direction, the systems assisted with proof exploration, literature research, exact computation, verification, and manuscript drafting and revision. The author checked the resulting arguments, computations, code, and cited sources, reviewed and edited all AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Selmer Rank in a Symmetric Fifth-Power Family*, December 2026, DOI
[10.5281/zenodo.24882643](https://doi.org/10.5281/zenodo.24882643). The repository
is `tavisrudd/sym5-fano-family` on GitHub.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
