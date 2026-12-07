# Three-Adic Images and the Level-Three Exceptional Curves of the Symmetric-Fifth Griffiths Problem

Tavis Rudd · December 2026

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24955034-blue.svg)](https://doi.org/10.5281/zenodo.24955034) · Originally published 2026-12-07 ([10.5281/zenodo.24955035](https://doi.org/10.5281/zenodo.24955035))

[Manuscript (PDF)](sym5_griffiths_level3.pdf) · [TeX source](sym5_griffiths_level3.tex) · [Verification guide](verification/README.md)

**We reduce the level-three exceptional locus of the symmetric-fifth Griffiths problem for elliptic curves over ℚ from eight modular-sheet curves to three, of which two map to explicit curves of genus three.**

In *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants*, the level-three exceptional set is controlled by the rational points of eight curves $`X_H`$, where each $`H`$ is a subgroup of $`\Gamma = M_{\mathrm{sib}} \rtimes \mathrm{PGL}_2(\mathbf Z/9)`$ maximal among those that avoid a certificate set, do not lie in the geometric monodromy group, and contain an element in the conjugacy class of complex conjugation. We prove that five of these eight curves have no rational point over a non-CM $`j`$-invariant by comparing the image of each $`H`$ in $`\mathrm{PGL}_2(\mathbf Z/9)`$ with the classification of 3-adic Galois images of Rouse, Sutherland and Zureick-Brown and with a curve of Elkies. Of the remaining three curves, one imposes no constraint on the projective mod-nine Galois image, and the other two map to curves of genus three with explicit models.

## Method

For each of the eight avoiding subgroups $`H_1, \dots, H_8 \subset \Gamma`$ of *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants*, we pass to its image $`P_r \subset \mathrm{PGL}_2(\mathbf Z/9)`$ and full preimage $`\widetilde H_r \subset \mathrm{GL}_2(\mathbf Z/9)`$, and identify $`\widetilde H_r`$ up to conjugacy in the 3-adic classification of Rouse, Sutherland and Zureick-Brown:

1. **Rows 5, 6, 8 (`9.36.1.1`, `9.108.4.4`, `9.108.3.1`).** Each reduction modulo 3 fixes a line of $`(\mathbf Z/3)^2`$, so $`E`$ has a rational 3-isogeny; none of the fourteen 3-adic images of non-CM curves with a rational 3-isogeny lies in a conjugate of $`\widetilde H_5`$, $`\widetilde H_6`$, or $`\widetilde H_8`$.
2. **Row 2 (`9.81.1.1`).** The group $`\widetilde H_2`$ lies in conjugates of `9.27.0.1` (Elkies's curve) and `3.3.0.1` (normalizer of a non-split Cartan subgroup, $`j = t^3`$). A direct 3-adic valuation check on Elkies's $`j`$-map forces $`j = 0`$ (CM).
3. **Row 3 (`9.54.1.1`).** The rational points of `9.54.1.1` are one cusp and the CM points $`j = 8000, -32768`$.
4. **Rows 4 and 7 (`3.12.0.1`, `9.12.0.1`).** Both occur with $`X_{\widetilde H} \cong \mathbf P^1`$. Overgroups of $`H_4`$ and $`H_7`$ in $`\Gamma`$ map $`X_{H_4}`$ to the genus-three letters curve $`X_{S_3}`$ (with an explicit quartic model $`F(w, X) = 0`$ over $`X_0(3)`$) and $`X_{H_7}`$ to the genus-three hyperelliptic sheet curve $`Y : z^2 = P_8(h)`$.
5. **Row 1 (`1.1.0.1`).** $`H_1`$ is a maximal subgroup of $`\Gamma`$ mapping onto $`\mathrm{PGL}_2(\mathbf Z/9)`$ and meeting $`M_{\mathrm{sib}}`$ trivially; it imposes no constraint on the projective mod-nine image.

## Verification

| Claim | Status | How to check |
| --- | --- | --- |
| Reduction to level nine, Lemma 3, deductions from imported results, Proposition 4 given exact computations | proved in the manuscript | reading |
| 3-adic Galois image classification and rational points (RSZB Corollary 1.3.1, §8.1, §8.3; Elkies §§1–3) | imported by citation | cited papers |
| Avoider generators of $`H_1, \dots, H_8`$ | imported from companion paper (`verification/level3-inputs/`) | companion paper |
| RSZB labels, genera (two ways), rows 5, 6, 8, overgroups, row 2 containments and $`j`$-maps, quartic model of $`X_{S_3}`$, branch-$`j`$ cubic | exact computation (GAP 4.15.1, PARI/GP 2.17.3, Python 3) | `make check` |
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
[10.5281/zenodo.24955034](https://doi.org/10.5281/zenodo.24955034). · Originally published 2026-12-07 ([10.5281/zenodo.24955035](https://doi.org/10.5281/zenodo.24955035))

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
