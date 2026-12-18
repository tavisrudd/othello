# Uniform Line-Field Descent and Rank-Two Selmer Bases for Symmetric Cubes of Elliptic Curves

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25368541-blue.svg)](https://doi.org/10.5281/zenodo.25368541) · Originally published 2026-12-18 ([10.5281/zenodo.25368542](https://doi.org/10.5281/zenodo.25368542))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/sym3-bst-selmer/sym3_bst_selmer.pdf) · [TeX source](sym3_bst_selmer.tex) · [Verification script](verification/replay.sh)

**We prove a uniform residual line-field descent bound for the Bloch–Kato Selmer group of $T = \mathrm{Sym}^{\ell-2} T_{\ell}(E)(-(\ell-3)/2)$ attached to an elliptic curve $E/\mathbf{Q}$ and an odd prime $\ell$ with surjective mod-$\ell$ Galois representation, and apply it at $\ell = 5$ to three elliptic curves from the Buhler–Schoen–Top family: $t = 5/2$ (Cremona `39a4`, conductor 39), $t = 4/3$ (conductor 312), and $t = 2$ (conductor 2793).** Embedding $T/\ell T$ into a module induced from the stabilizer field $K$ of a line in $E[\ell]$ reduces the Selmer group to a character eigenspace of units and ideal classes in a cyclic extension $M/K$ of degree $\ell - 1$ and absolute degree $\ell^2 - 1$. For all three curves we prove unconditionally that the two Buhler–Schoen–Top 1-cycles on $E^3$ are linearly independent modulo 5 in $\mathrm{Sel}_5(T)/5$ (via a finite-field Frobenius-graph detector reducing the intersection on $E^3_{\mathbf{F}_p}$ to a univariate polynomial of degree $2p + 2$) and that $\dim_{\mathbf{F}_5} \mathrm{Sel}_5(T)/5 \le 2 + \dim_{\mathbf{F}_5} \mathrm{Cl}(M)[5]^{(\theta)}$. Assuming the Extended Riemann Hypothesis (ERH) for the Hilbert class fields of the three degree-24 character fields $M$ (equivalently, for all unramified Hecke characters of $M$), we certify via Bach's prime bound $12(\log|D_M|)^2$ that $\mathrm{Cl}(M) \cong \mathbf{Z}/2\mathbf{Z}$, hence $\mathrm{Sel}_5(\mathrm{Sym}^3 T_5(E)(-1)) \cong \mathbf{Z}_5^2$ with the two Buhler–Schoen–Top cycles as an integral basis, rational Bloch–Kato rank 2, and trivial 5-primary Tate–Shafarevich group in all three cases.

## Summary of results

| BST $t$ | $a$ | $N(E)$ | Discriminant $D_M$ | $\mathrm{Cl}(M)$ (ERH) | Mod-5 detector rows $(p_1, p_2)$ | $\mathrm{Sel}_5(T)$ (ERH) |
|---|---|---|---|---|---|---|
| 5/2 | 10/3 | 39 (`39a4`) | $3^{16} 5^{25} 13^{16}$ | $\mathbf{Z}/2\mathbf{Z}$ | $37, 83$: $[2,1], [2,0]$ ($\det = 3$) | $\mathbf{Z}_5\,\mathrm{cl}(A) \oplus \mathbf{Z}_5\,\mathrm{cl}(B) \cong \mathbf{Z}_5^2$ |
| 4/3 | 11 | 312 | $2^{32} 3^{16} 5^{17} 13^{16}$ | $\mathbf{Z}/2\mathbf{Z}$ | $37, 113$: $[4,2], [3,1]$ ($\det = 3$) | $\mathbf{Z}_5\,\mathrm{cl}(A) \oplus \mathbf{Z}_5\,\mathrm{cl}(B) \cong \mathbf{Z}_5^2$ |
| 2 | 13/3 | 2793 | $3^{16} 5^{25} 7^{12} 19^{16}$ | $\mathbf{Z}/2\mathbf{Z}$ | $13, 23$: $[0,2], [1,0]$ ($\det = 3$) | $\mathbf{Z}_5\,\mathrm{cl}(A) \oplus \mathbf{Z}_5\,\mathrm{cl}(B) \cong \mathbf{Z}_5^2$ |

Related companions: [Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve](https://github.com/tavisrudd/sym5-fano-selmer) ($\ell = 7$, symmetric fifth power) and [A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles](https://github.com/tavisrudd/sym3-bst-comparison) (certified $L''(2)/(2\Omega R)$ ratio at `39a4`).

## Reproduction

From the repository root, run:

```sh
make verify
```

This checks `verification/SHA256SUMS` and runs three PARI/GP 2.17.3 scripts (under 90 seconds on a single core):

1. `verification/verify_bst.gp` — unconditional verifier (no `bnfinit`, no ERH) checking full $\mathrm{GL}_2(\mathbf{F}_5)$ image, all local hypotheses, exact splitting above 5, degree-24 character field isomorphism, order-4 automorphism $\sigma$, and explicit unit witnesses $u_k, z_k$ ($k = 2, 3$) for the rank-1 ordinary constraint at 5.
2. `verification/detect_bst.gp` — unconditional mod-5 Frobenius-graph cycle independence detector checking squarefreeness of $F_p(u)$, transversality, conic and curve membership, $\mathbf{F}_p$-rationality of orbit sums, and nonzero $2 \times 2$ determinants modulo 5.
3. `verification/erh_class.gp` — ERH-conditional `bnfinit(f, 1, [0.3, 12])` class-group replay verifying all prime ideals up to Bach's GRH bound $12(\log|D_M|)^2$ and confirming $\mathrm{Cl}(M) \cong \mathbf{Z}/2\mathbf{Z}$ on all three fields.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

```bibtex
@misc{Rudd2026Sym3BSTSelmer,
  author = {Rudd, Tavis},
  title  = {Uniform Line-Field Descent and Rank-Two Selmer Bases for Symmetric Cubes of Elliptic Curves},
  year   = {2026},
  doi    = {10.5281/zenodo.25368541},
  url    = {https://doi.org/10.5281/zenodo.25368541},
}
```

## License

This work is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
