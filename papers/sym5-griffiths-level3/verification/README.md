# Verification

This directory holds the exact computations cited in `sym5_griffiths_level3.tex`, together with the shipped input data and SHA-256 manifests. Section 7 of the manuscript lists each output beside the statement it certifies.

## Replay

From this directory (or from the repository root via `make check`), with GAP 4.15.1, PARI/GP 2.17.3, Python 3 with SymPy (or `uv`), and a C++17 compiler (`g++`) on `PATH`:

```sh
bash verification/replay.sh
```

With Nix:

```sh
nix shell nixpkgs#gap nixpkgs#pari nixpkgs#python3Packages.sympy nixpkgs#gcc --command bash verification/replay.sh
```

`replay.sh` verifies `rszb-data/SHA256SUMS`, `level3-inputs/SHA256SUMS`, `descent/SHA256SUMS`, `cubic-covers/SHA256SUMS`, and `SHA256SUMS`, regenerates every output into a temporary directory, and compares each regenerated file byte for byte with the shipped output. It writes nothing into the repository tree. No computation uses randomness.

## Inputs and provenance

- `level3-inputs/jline-pruned.txt` and `level3-inputs/jline-full.txt`: copied unchanged from `verification/level3/` of *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants* (DOI `10.5281/zenodo.24942644`). See `level3-inputs/PROVENANCE.txt` and `level3-inputs/SHA256SUMS`.
- `rszb-data/gl2_3adic.txt` (together with `gl2data.m`, `groups-README.md`, and `repo-README.md`): fetched unchanged from `AndrewVSutherland/ell-adic-galois-images` at commit `66b7084148a4da13b49e0daaa76d88d64d9e085f`. See `rszb-data/PROVENANCE.txt` and `rszb-data/SHA256SUMS`.

## Outputs and trust boundary

All computations are exact and are trusted as executions of GAP 4.15.1, PARI/GP 2.17.3, Python 3 with SymPy, and C++17:

| Script | Output | Certifies |
| --- | --- | --- |
| `extract.py` | `inputs.g` | Parses avoider generators from `level3-inputs/` into GAP format |
| `rszb3.g` | `rszb3.txt` | RSZB labels, genera (two independent computations), rows 5, 6, 8, and overgroups of rows 4 and 7 |
| `row2.g` | `row2.txt` | Row 2 containments in `9.27.0.1` and `3.3.0.1`, and the order-24 lift in `SL₂(ℤ/9)` |
| `row2.gp` | `row2-gp.txt` | Row 2 `j`-maps and the cube identity of Lemma 3 |
| `lettermodel.gp` | `lettermodel.txt` | Proposition 4 (`s₁`, `s₂`, `ρ`, irreducibility of `F(1, X)`) and the branch-`j` cubic in Corollary 2 |
| `ysearch.gp` | `ysearch.txt` | Bounded search on `Y: z² = P₈(h)` for `h = a/b`, `|a|, |b| ≤ 10⁶` (not used in Theorem 1) |
| `lettersearch.gp` | `lettersearch.txt` | Bounded search on `F(w, X) = 0` for `w = a/b`, `|a|, b ≤ 2000` (not used in Theorem 1) |
| `jtest.gp` | `jtest.txt` | Frobenius test at `p = 47` for `j = 71991296/42875` (not used in Theorem 1) |
| `descent/verify_twists.py` | `descent/results/twists.json` | Mod-256 projective twist descent (excluding even `d`) and `E₀` torsion bound `gcd(7, 10) = 1` |
| `descent/rank_obstructions.py` | `descent/results/rank_obstructions.json` | `E₀` simple-component 2-descent rows at `5, 31`; mod-2 Jacobian rank witnesses for `D₁` (`≥ 2`) and `C₂` (`≥ 3`) |
| `descent/verify_mw.py` | `descent/results/mw_certificate.json` | 17-prime cyclic-reduction Mordell–Weil sieve globally excluding `d = 31, 93`; 23-prime sieve leaving 6 residue classes mod `90,552,000` for `d = 1` |
| `descent/branch_sieve.py`, `descent/verify_branch.cpp`, `descent/compare_branch.py` | `descent/results/branch_sieve.json`, `branch_conditions.json`, `branch_filters.txt`, `branch_cpp.txt` | `H₁` cusp Taylor bounds, separated parity supports `S_A`, `S_Q`, and two independent height `≤ 5,000,000` enumerations (sharing finite-field residue tables) leaving only `j = 0, 1728` |
| `cubic-covers/cover_descent.py` | `cubic-covers/results/cover_descent.json` | Symbolic model, norm, prime-factorization, and recovery identities for `𝒞_e → F_e` over `ℚ(∛2)` |
| `cubic-covers/rank_bounds.py`, `cubic-covers/dyadic.py` | `cubic-covers/results/rank_bounds.json`, `dyadic.json` | Conservative 2-isogeny descent at odd, real, and dyadic places giving `rank F₁(K) ≤ 2` and `rank F_δ(K) ≤ 3` |

Proved in the manuscript: the reduction to level nine, Lemma 3, the deductions from the imported results, Proposition 4, the Jacobian splitting and rank-one descent on `E₀`, the cyclic-reduction sieve lemma, the cubic-field covers, and the global `H₁` squareclass, denominator, and branch-parity obstructions, given the listed exact computations. Imported: Rouse–Sutherland–Zureick-Brown (Corollary 1.3.1, §8.1, §8.3 and repository data at commit `66b7084148a4da13b49e0daaa76d88d64d9e085f`), Elkies (§§1–3), and the avoider generators of *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants*.
