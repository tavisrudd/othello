# Three-Adic Images and the Level-Three Exceptional Curves of the Symmetric-Fifth Griffiths Problem

Tavis Rudd · December 2026

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24955034-blue.svg)](https://doi.org/10.5281/zenodo.24955034) · Originally published 2026-12-07 ([10.5281/zenodo.24955035](https://doi.org/10.5281/zenodo.24955035))

[Manuscript (PDF)](https://tavisrudd.github.io/sym5-griffiths-level3/sym5_griffiths_level3.pdf) · [TeX source](sym5_griffiths_level3.tex) · [Verification guide](verification/README.md)

**We reduce the level-three exceptional locus of the symmetric-fifth Griffiths problem for elliptic curves over ℚ from eight modular-sheet curves to three, of which two map to explicit curves of genus three, and carry out arithmetic descents on the sheet curve $`Y`$ and the complement $`H_1`$.**

In *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants*, the level-three exceptional set is controlled by the rational points of eight curves $`X_H`$, where each $`H`$ is a subgroup of $`\Gamma = M_{\mathrm{sib}} \rtimes \mathrm{PGL}_2(\mathbf Z/9)`$ maximal among those that avoid a certificate set, do not lie in the geometric monodromy group, and contain an element in the conjugacy class of complex conjugation. We prove that five of these eight curves have no rational point over a non-CM $`j`$-invariant by comparing the image of each $`H`$ in $`\mathrm{PGL}_2(\mathbf Z/9)`$ with the classification of 3-adic Galois images of Rouse, Sutherland and Zureick-Brown and with a curve of Elkies. Of the remaining three curves, one ($`H_1`$) imposes no constraint on the projective mod-nine Galois image, and the other two ($`H_4, H_7`$) map to explicit genus-three curves $`X_{S_3}`$ and $`Y`$. For $`Y`$, a reciprocal involution splits $`\mathrm{Jac}(Y) \sim E_0 \times \mathrm{Jac}(C_2)`$ over ℚ; an explicit 2-descent in $`K = \mathbf Q(\sqrt[3]{2})`$ proves $`E_0(\mathbf Q) \cong \mathbf Z`$, a 17-prime Mordell–Weil sieve globally excludes two of the four squareclass twists ($`d = 31, 93`$), and the surviving reciprocal pair ($`d = 1, 3`$) reduces to two explicit elliptic covers over $`K`$ with certified rank upper bounds 2 and 3, while $`\mathrm{rank}\,\mathrm{Jac}(Y)(\mathbf Q) \ge 4`$ obstructs classical Chabauty on $`Y`$ and its genus-two quotients. For $`H_1`$, we prove a local squareclass dichotomy, global prime obstructions on the denominator of $`j`$, separated branch-parity supports, and an independent bounded exclusion of all non-CM rational $`j`$ of naive height at most $`5 \times 10^6`$. Global rational-point closure for $`H_1`$, $`H_4`$, and $`H_7`$ remains open.

**Journal plans.** For journal submission, I intend to consolidate the preprints on infinite-dimensional Griffiths groups and the exceptional parameters. See also [the density theorem](https://github.com/tavisrudd/sym5-griffiths-density), [the finite exceptional set](https://github.com/tavisrudd/sym5-griffiths-exceptional), and [the field criterion](https://github.com/tavisrudd/sym5-griffiths-certificates).

## Method

For each of the eight avoiding subgroups $`H_1, \dots, H_8 \subset \Gamma`$ of *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants*, we pass to its image $`P_r \subset \mathrm{PGL}_2(\mathbf Z/9)`$ and full preimage $`\widetilde H_r \subset \mathrm{GL}_2(\mathbf Z/9)`$, and identify $`\widetilde H_r`$ up to conjugacy in the 3-adic classification of Rouse, Sutherland and Zureick-Brown:

1. **Rows 5, 6, 8 (`9.36.1.1`, `9.108.4.4`, `9.108.3.1`).** Each reduction modulo 3 fixes a line of $`(\mathbf Z/3)^2`$, so $`E`$ has a rational 3-isogeny; none of the fourteen 3-adic images of non-CM curves with a rational 3-isogeny lies in a conjugate of $`\widetilde H_5`$, $`\widetilde H_6`$, or $`\widetilde H_8`$.
2. **Row 2 (`9.81.1.1`).** The group $`\widetilde H_2`$ lies in conjugates of `9.27.0.1` (Elkies's curve) and `3.3.0.1` (normalizer of a non-split Cartan subgroup, $`j = t^3`$). A direct 3-adic valuation check on Elkies's $`j`$-map forces $`j = 0`$ (CM).
3. **Row 3 (`9.54.1.1`).** The rational points of `9.54.1.1` are one cusp and the CM points $`j = 8000, -32768`$.
4. **Row 4 (`3.12.0.1`).** Overgroups of $`H_4`$ map $`X_{H_4}`$ to the genus-three letters curve $`X_{S_3}`$ with an explicit quartic model $`F(w, X) = 0`$ over $`X_0(3)`$.
5. **Row 7 (`9.12.0.1`) and descent on $`Y`$.** Overgroups of $`H_7`$ map $`X_{H_7}`$ to $`Y : z^2 = P_8(h) = A(h)Q(h)`$. The reciprocal involution $`h \mapsto 27/h`$ splits $`\mathrm{Jac}(Y) \sim E_0 \times \mathrm{Jac}(C_2)`$ over ℚ. An 8-class 2-descent in $`K = \mathbf Q(\sqrt[3]{2})`$ proves $`E_0(\mathbf Q) \cong \mathbf Z`$; a 17-prime cyclic-reduction Mordell–Weil sieve globally excludes the twists $`d = 31, 93`$; mod-2 rank witnesses prove $`\mathrm{rank}\,\mathrm{Jac}(D_1)(\mathbf Q) \ge 2`$, $`\mathrm{rank}\,\mathrm{Jac}(C_2)(\mathbf Q) \ge 3`$, and $`\mathrm{rank}\,\mathrm{Jac}(Y)(\mathbf Q) \ge 4`$; and the surviving $`d = 1`$ case reduces to two explicit elliptic covers $`F_1, F_\delta`$ over $`K`$ with conservative 2-isogeny-descent rank bounds $`\le 2`$ and $`\le 3`$.
6. **Row 1 (`1.1.0.1`) and obstructions on $`H_1`$.** $`H_1`$ is a maximal complement to $`M_{\mathrm{sib}}`$, imposing $`P_8(h_i) \in K_i^{\times 2} \cup (-3)K_i^{\times 2}`$ on every root field. This globally forbids $`3 \mid b`$, $`5 \mid b`$, and split primes $`p \equiv 1 \pmod 3`$ with $`(5/p) = -1`$ from dividing the denominator of $`j = a/b`$, separates the branch-parity supports into $`S_A`$ and $`S_Q`$, and together with a residue sieve leaves only $`j = 0, 1728`$ up to naive height $`5 \times 10^6`$.

## Verification

| Claim | Status | How to check |
| --- | --- | --- |
| Reduction to level nine, Lemma 3, deductions from imported results, Proposition 4, Jacobian splitting, $`E_0(\mathbf Q) \cong \mathbf Z`$, cyclic-reduction sieve, cubic-field covers, global $`H_1`$ obstructions | proved in the manuscript given exact computations | reading |
| 3-adic Galois image classification and rational points (RSZB Corollary 1.3.1, §8.1, §8.3; Elkies §§1–3) | imported by citation | cited papers |
| Avoider generators of $`H_1, \dots, H_8`$ | imported from companion paper (`verification/level3-inputs/`) | companion paper |
| RSZB labels, genera (two ways), rows 5, 6, 8, overgroups, row 2 containments and $`j`$-maps, quartic model of $`X_{S_3}`$, branch-$`j`$ cubic | exact computation (GAP 4.15.1, PARI/GP 2.17.3, Python 3) | `make check` |
| Twist mod-256 filter, $`E_0`$ 2-descent, 17-prime exclusion of $`d = 31, 93`$, 23-prime sieve for $`d = 1`$, Jacobian rank lower bounds, cubic-field cover identities and rank upper bounds | exact computation (Python 3 with SymPy) | `make check` |
| Bounded $`H_1`$ exclusion through naive height $`5 \times 10^6`$ | two independent enumerations sharing finite-field residue tables (Python 3 and C++17) | `make check` |
| Bounded point searches on $`Y`$ and $`X_{S_3}`$, Frobenius test at $`p = 47`$ (not used in Theorem 1) | exact computation (PARI/GP 2.17.3) | `make check` |

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content. Exact
computations used Python, PARI/GP and GAP.

## Citation

Tavis Rudd, *Three-Adic Images and the Level-Three Exceptional Curves of the Symmetric-Fifth Griffiths Problem*, December 2026, DOI
[10.5281/zenodo.24955034](https://doi.org/10.5281/zenodo.24955034).

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
