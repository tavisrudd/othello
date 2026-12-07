# Verification

This directory holds the exact symbolic and finite-field checks cited in `sym3_griffiths_cofinite.tex`, together with the tracked JSON output and SHA-256 manifest. Section 6 of the manuscript summarises what the script verifies and states the trust boundary.

## Replay

From the paper root (or via `make check`), with `uv` on `PATH` (or Python 3.12 with SymPy 1.13.3):

```sh
bash verification/replay.sh
```

`replay.sh` verifies `SHA256SUMS`, regenerates `sym3_cofinite_checks.json` into a temporary directory, and compares the regenerated output byte for byte with the tracked file. It writes nothing into the repository tree. Runtime is a few seconds. No computation uses randomness.

## Trust boundary

All checks are exact (SymPy rational functions, polynomials, matrices over ℚ, and integers modulo p) and are trusted as executions of Python 3.12 with SymPy 1.13.3:

| Section in `sym3_cofinite_checks.json` | Certifies (algebraic identities) |
| --- | --- |
| `sibling_cover` | Sibling relation `u' = u/(u-1)`, twist factors `4 - u` and `4 - u'`, discriminants `-3` and resultant `4` of `s² ± s + 1`, excluded `j = 2048/3`, and survival of the seed `u = 49` on `U_s` |
| `quartic_and_schoen_maps` | Smoothness determinant identities for `C_t` and `E^{Sch}_{t-2}`, homogeneous coordinate identities for `π_t`, Buhler–Schoen–Top's `p` and `(5.5)`, `δ([x:y:z]) = [y:x:z]`, `π_t = p ∘ δ`, `ϱ_t = σ_{23} ∘ ϱ^{BST}_t ∘ δ`, and the target-curve equation for `η_t` |
| `projector_comparison` | On `H¹(E)^{⊗3}` (dimension 8, with graded-commutativity signs), `P_* = P^{Sch}_*` identically (idempotent of rank 4) and `P_* ∘ (σ_{23})_* = -P_*` |
| `four_torsion_and_landen` | Full `(x, y)`-formulas for `ψ_s: E'_t → E'_u`, 4-torsion points `Q_1 = (1+s, s(s+1))` and `Q_0 = (r, i r (r-1))`, doubling and chord laws, and `s ↦ -s` equivariance |
| `pro17_scalar` | Central scalar action `(1+ε)³/(1+ε)² = 1+ε` on `Sym³(-1)` |
| `explicit_t49` | `J(49) = 13027640977/21609 = 2353³/(3² · 7⁴)`, good-reduction product `49 · 48 · 45 = 2⁴ · 3³ · 5 · 7²`, `D(49) = 6435 = 3² · 715`, independence of `-1, -3, 715` in `ℚ*/ℚ*²` (unramified at 17), `f(±7) ∈ {7/16, -7/9}`, and the norm identity `(4-u)(4-u/(u-1)) = (4-u)(4-3u)/(1-u)` |
| `j1727_landen_graph_witness` | Illustrative finite-field Landen graph witness at `j = 1727` (`p₀ = 673`, cycle length 4); not used in the proofs |

**Separation of symbolic identities from geometric conclusions:** The symbolic script certifies algebraic identities (polynomial equations, coordinate compositions, discriminants, resultants, and projector matrices). Geometric conclusions (basepoint-freeness of `π_t`, smoothness of `C_t` and `E^{Sch}_{t-2}`, isogeny degrees, and pushforward-cycle multiplicity `+1`) are proved in Sections 2–5 of the manuscript. Arithmetic inputs imported by citation (Cadoret's specialisation theorem, Schoen's Proposition 3.1 and Buhler–Schoen–Top Table 9.2 / Lemma 2.2 / Proposition 3.1, Serre's open image theorem / Tate uniformisation / Dickson classification, Heilbronn's theorem, and Chebotarev's density theorem) are documented in Section 6 of the manuscript.
