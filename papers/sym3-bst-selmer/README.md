# Uniform Line-Field Descent and Rank-Two Selmer Bases for Symmetric Cubes of Elliptic Curves

Tavis Rudd · December 2026

[Manuscript (PDF)](sym3_bst_selmer.pdf) · [TeX source](sym3_bst_selmer.tex) · [Verification script](verification/replay.sh)

**We prove a uniform residual line-field descent bound for the Bloch–Kato Selmer group of $T = \mathrm{Sym}^{\ell-2} T_{\ell}(E)(-(\ell-3)/2)$ attached to an elliptic curve $E/\mathbf{Q}$ and an odd prime $\ell$ with surjective mod-$\ell$ Galois representation, and apply it at $\ell = 5$ to three elliptic curves from the Buhler–Schoen–Top family: $t = 5/2$ (Cremona `39a4`, conductor 39), $t = 4/3$ (conductor 312), and $t = 2$ (conductor 2793).** Embedding $T/\ell T$ into a module induced from the stabilizer field $K$ of a line in $E[\ell]$ reduces the Selmer group to a character eigenspace of units and ideal classes in a cyclic extension $M/K$ of degree $\ell - 1$ and absolute degree $\ell^2 - 1$. For all three curves we prove unconditionally that the two Buhler–Schoen–Top 1-cycles on $E^3$ are linearly independent modulo 5 in $\mathrm{Sel}_5(T)/5$ (via a finite-field Frobenius-graph detector reducing the intersection on $E^3_{\mathbf{F}_p}$ to a univariate polynomial of degree $2p + 2$) and that $\dim_{\mathbf{F}_5} \mathrm{Sel}_5(T)/5 \le 2 + \dim_{\mathbf{F}_5} \mathrm{Cl}(M)[5]^{(\theta)}$. Assuming the Extended Riemann Hypothesis (ERH) for the Dedekind zeta functions of the three degree-24 character fields $M$, we obtain $\mathrm{Cl}(M) \cong \mathbf{Z}/2\mathbf{Z}$, hence $\mathrm{Sel}_5(\mathrm{Sym}^3 T_5(E)(-1)) \cong \mathbf{Z}_5^2$ with the two Buhler–Schoen–Top cycles as an integral basis, rational Bloch–Kato rank 2, and trivial 5-primary Tate–Shafarevich group in all three cases.

## Summary of results

| BST $t$ | $a$ | $N(E)$ | Discriminant $D_M$ | $\mathrm{Cl}(M)$ (ERH) | Mod-5 detector rows $(p_1, p_2)$ | $\mathrm{Sel}_5(T)$ (ERH) |
|---|---|---|---|---|---|---|
| 5/2 | 10/3 | 39 (`39a4`) | $3^{16} 5^{25} 13^{16}$ | $\mathbf{Z}/2\mathbf{Z}$ | $37, 83$: $[2,1], [2,0]$ ($\det = 3$) | $\mathbf{Z}_5\,\mathrm{cl}(A) \oplus \mathbf{Z}_5\,\mathrm{cl}(B) \cong \mathbf{Z}_5^2$ |
| 4/3 | 11 | 312 | $2^{32} 3^{16} 5^{17} 13^{16}$ | $\mathbf{Z}/2\mathbf{Z}$ | $37, 113$: $[4,2], [3,1]$ ($\det = 3$) | $\mathbf{Z}_5\,\mathrm{cl}(A) \oplus \mathbf{Z}_5\,\mathrm{cl}(B) \cong \mathbf{Z}_5^2$ |
| 2 | 13/3 | 2793 | $3^{16} 5^{25} 7^{12} 19^{16}$ | $\mathbf{Z}/2\mathbf{Z}$ | $13, 23$: $[0,2], [1,0]$ ($\det = 3$) | $\mathbf{Z}_5\,\mathrm{cl}(A) \oplus \mathbf{Z}_5\,\mathrm{cl}(B) \cong \mathbf{Z}_5^2$ |

## Reproduction

From the paper directory, run:

```sh
make verify
```

This checks the SHA-256 manifest in `verification/SHA256SUMS` and runs three PARI/GP 2.17.3 scripts (under 30 seconds total):

1. `verification/verify_bst.gp` — unconditional verifier (no `bnfinit`, no ERH) checking full $\mathrm{GL}_2(\mathbf{F}_5)$ image, local hypotheses, degree-24 character field isomorphism, and explicit unit witnesses $u_k, z_k$ ($k = 2, 3$) for the rank-1 ordinary constraint at 5.
2. `verification/detect_bst.gp` — unconditional mod-5 Frobenius-graph cycle independence detector checking squarefreeness, conic and curve membership, $\mathbf{F}_p$-rationality of orbit sums, and nonzero $2 \times 2$ determinants modulo 5.
3. `verification/erh_class.gp` — ERH-conditional `bnfinit` class-group replay confirming $\mathrm{Cl}(M) \cong \mathbf{Z}/2\mathbf{Z}$ on all three fields.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.
