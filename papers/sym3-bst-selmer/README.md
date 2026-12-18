# Uniform Line-Field Descent and Rank-Two Selmer Bases for Symmetric Cubes of Elliptic Curves

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25368541-blue.svg)](https://doi.org/10.5281/zenodo.25368541) · Originally published 2026-12-18 ([10.5281/zenodo.25368542](https://doi.org/10.5281/zenodo.25368542))

Tavis Rudd · December 2026

[**Manuscript (PDF)**](https://tavisrudd.github.io/sym3-bst-selmer/sym3_bst_selmer.pdf) · [TeX source](sym3_bst_selmer.tex) · [Verification script](verification/replay.sh)

**We prove a uniform residual line-field descent bound for the Bloch–Kato Selmer group of `T = Sym^(ℓ−2) T_ℓ(E)(−(ℓ−3)/2)` attached to an elliptic curve E/ℚ and an odd prime ℓ with surjective mod-ℓ Galois representation, and apply it at ℓ = 5 to three elliptic curves from the Buhler–Schoen–Top family: t = 5/2 (Cremona 39a4, conductor 39), t = 4/3 (conductor 312), and t = 2 (conductor 2793).** Embedding T/ℓT into a module induced from the stabilizer field K of a line in E[ℓ] reduces the Selmer group to a character eigenspace of units and ideal classes in a cyclic extension M/K of degree ℓ − 1 and absolute degree ℓ² − 1. For all three curves we prove unconditionally that the two Buhler–Schoen–Top 1-cycles on E³ are linearly independent modulo 5 in Sel₅(T)/5 (via a finite-field Frobenius-graph detector reducing the intersection on E³ over 𝔽ₚ to a univariate polynomial of degree 2p + 2) and that dim Sel₅(T)/5 ≤ 2 + dim Cl(M)[5]^(θ). Assuming the Extended Riemann Hypothesis (ERH) for the Hilbert class fields of the three degree-24 character fields M (equivalently, for all unramified Hecke characters of M), we certify via Bach's prime bound `12(log |D_M|)²` that Cl(M) ≅ ℤ/2ℤ, hence Sel₅(Sym³ T₅(E)(−1)) ≅ ℤ₅² with the two Buhler–Schoen–Top cycles as an integral basis, rational Bloch–Kato rank 2, and trivial 5-primary Tate–Shafarevich group in all three cases.

## Summary of results

| BST t | a | N(E) | Discriminant `D_M` | Cl(M) (ERH) | Mod-5 detector rows (p₁, p₂) | Sel₅(T) (ERH) |
|---|---|---|---|---|---|---|
| 5/2 | 10/3 | 39 (`39a4`) | 3¹⁶ · 5²⁵ · 13¹⁶ | ℤ/2ℤ | 37, 83: [2, 1], [2, 0] (det = 3) | ℤ₅ cl(A) ⊕ ℤ₅ cl(B) ≅ ℤ₅² |
| 4/3 | 11 | 312 | 2³² · 3¹⁶ · 5¹⁷ · 13¹⁶ | ℤ/2ℤ | 37, 113: [4, 2], [3, 1] (det = 3) | ℤ₅ cl(A) ⊕ ℤ₅ cl(B) ≅ ℤ₅² |
| 2 | 13/3 | 2793 | 3¹⁶ · 5²⁵ · 7¹² · 19¹⁶ | ℤ/2ℤ | 13, 23: [0, 2], [1, 0] (det = 3) | ℤ₅ cl(A) ⊕ ℤ₅ cl(B) ≅ ℤ₅² |

Related companions: [Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve](https://github.com/tavisrudd/sym5-fano-selmer) (ℓ = 7, symmetric fifth power) and [A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles](https://github.com/tavisrudd/sym3-bst-comparison) (certified L″(2)/(2ΩR) ratio at 39a4).

## Reproduction

From the repository root, run:

```sh
make verify
```

This checks `verification/SHA256SUMS` and runs three PARI/GP 2.17.3 scripts (under 90 seconds on a single core):

1. `verification/verify_bst.gp` — unconditional verifier (no `bnfinit`, no ERH) checking full GL₂(𝔽₅) image, all local hypotheses, exact splitting above 5, degree-24 character field isomorphism, order-4 automorphism σ, and explicit unit witnesses `u_k`, `z_k` (k = 2, 3) for the rank-1 ordinary constraint at 5.
2. `verification/detect_bst.gp` — unconditional mod-5 Frobenius-graph cycle independence detector checking squarefreeness of `F_p(u)`, transversality, conic and curve membership, 𝔽ₚ-rationality of orbit sums, and nonzero 2 × 2 determinants modulo 5.
3. `verification/erh_class.gp` — ERH-conditional `bnfinit(f, 1, [0.3, 12])` class-group replay verifying all prime ideals up to Bach's GRH bound `12(log |D_M|)²` and confirming Cl(M) ≅ ℤ/2ℤ on all three fields.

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
