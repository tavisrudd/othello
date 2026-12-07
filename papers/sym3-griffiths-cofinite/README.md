# Infinite-Dimensional Griffiths Groups of E³ for Cofinitely Many Bounded-Degree j-Invariants

Tavis Rudd · December 2026

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24956772-blue.svg)](https://doi.org/10.5281/zenodo.24956772) · Originally published 2026-12-07 ([10.5281/zenodo.24956929](https://doi.org/10.5281/zenodo.24956929))

[Manuscript (PDF)](sym3_griffiths_cofinite.pdf) · [TeX source](sym3_griffiths_cofinite.tex) · [Verification guide](verification/README.md)

**We prove that for every integer $`d \ge 1`$, and for all but finitely many $`j`$-invariants of degree at most $`d`$ over ℚ, every elliptic curve $`E`$ with that invariant has an infinite-dimensional rational Griffiths group of one-cycles $`\mathrm{Griff}^1(E^3_{\overline{\mathbf Q}})\otimes\mathbf Q`$. We also prove this for the explicit rational invariant $`j=13027640977/21609=2353^3/(3^2\cdot 7^4)`$.**

In particular, $`\dim_{\mathbf Q} \mathrm{Griff}^1(E^3_{\overline{\mathbf Q}}) \otimes \mathbf Q = \infty`$ holds for all but finitely many rational $`j`$-invariants $`j \in \mathbf Q`$, without local valuation, sign, or Galois-image hypotheses. The explicit curve at $`j = 13027640977/21609`$ is proved using neither Cadoret's specialisation theorem nor Serre's open image theorem. The general theorem compares the two sibling branches of a Landen 2-isogeny step on a finite cover, specialises the resulting generic independence via Cadoret's theorem, and separates arbitrarily many classes along a periodic 2-isogeny tower using independent 17-adic and 2-adic Frobenius conditions, while the explicit example aligns periodicity and norm separation at a single Chebotarev prime.

## Method

1. **Sibling-comparison cover and generic independence (Section 2).** Over the degree-4 cover $`B \to U_s`$ adjoining $`\alpha = \sqrt{4 - u}`$ and $`\beta = \sqrt{4 - u'}`$ for the two sibling Landen targets $`u = 4s/(s+1)^2`$ and $`u' = u/(u-1)`$, explicit Ceresa-type cycles on $`(E^{\mathrm{Sch}}_{u-2})^3`$ and $`(E^{\mathrm{Sch}}_{u'-2})^3`$ transport to relative cycles $`\mathcal Z_1, \mathcal Z_2`$ on $`E'^3_t`$ in distinct eigenspaces of $`\mathrm{Gal}(B/U_s) \cong (\mathbf Z/2\mathbf Z)^2`$. Comparing the cycle and order-48 projector at $`u = 49`$ with Buhler–Schoen–Top and Schoen establishes generic $`\mathbf Q_{17}`$-linear independence of their projected 17-adic Abel–Jacobi classes $`b_1, b_2`$.
2. **Specialisation, Chebotarev selection, and periodic return (Section 3).** Cadoret's specialisation theorem preserves the independence of $`b_1, b_2`$ outside finitely many points of $`B`$ of degree at most $`48d`$. For each non-CM $`j \notin \Phi_d`$, linear disjointness of the pro-17 translation extension from the 2-adic division field yields a degree-one Chebotarev prime separating $`b_1`$ and $`b_2`$ modulo $`17^m`$ while acting as an admissible $`\mathbf Z_2`$-diagonal matrix on $`T_2 E'_{t_0}`$, forcing periodic return in $`B(\mathbf F_{p_0})`$.
3. **Uniform torsion and induction (Section 4).** At any sufficiently high return level $`N`$, negating $`s_{N-1}`$ fixes all earlier classes and sends $`\kappa_N`$ to $`\pm \kappa'_N`$, while uniform $`17^r`$-annihilation of Galois cohomology torsion along the 2-tower contradicts the separated localisations.
4. **Explicit curve at $`t_0 = 49`$ (Section 5).** At $`t_0 = 49`$ ($`j = 13027640977/21609`$), mod-17 non-divisibility and $`\mathrm{SL}_2(\mathbf F_{17})`$ image are direct, a single Chebotarev prime $`p_0 \equiv 3 \pmod 4`$ supplies periodicity, non-zero localisation, and norm non-squareness simultaneously, and 7-adic ramification forces every step $`[K_{n+1} : K_n] = 2`$ for $`n \ge 1`$.

## Verification

| Claim | Status | How to check |
| --- | --- | --- |
| Theorems 1.1 and 1.2, Lemmas 2.1–2.4, 3.1, 3.3, 3.4, 5.1 (geometric conclusions and arithmetic deductions) | proved in the manuscript | reading |
| Cadoret's specialisation theorem, Schoen Prop. 3.1 / BST Table 9.2, Lemma 2.2, Prop. 3.1, Serre open image / Tate uniformisation / Dickson classification, Heilbronn, Chebotarev | imported by citation | cited papers |
| Algebraic identities for the sibling cover, `C_t`, `E^{Sch}_{t-2}`, `π_t = p ∘ δ`, `P_* = P^{Sch}_*`, Landen 2-isogeny and 4-torsion points `Q_0, Q_1`, scalar action, and `t_0 = 49` arithmetic | exact symbolic computation (Python 3.12, SymPy 1.13.3) | `make check` |
| Illustrative finite-field Landen graph witness at `j = 1727` (`p_0 = 673`, not used in the proofs) | exact computation (Python 3.12, SymPy 1.13.3) | `make check` |

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Infinite-Dimensional Griffiths Groups of E³ for Cofinitely Many Bounded-Degree j-Invariants*, December 2026, DOI
[10.5281/zenodo.24956772](https://doi.org/10.5281/zenodo.24956772). · Originally published 2026-12-07 ([10.5281/zenodo.24956929](https://doi.org/10.5281/zenodo.24956929))

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
