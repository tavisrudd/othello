# Verification

This directory holds the exact computations cited in `sym5_griffiths_level3.tex`, together with the shipped input data and SHA-256 manifests. Section 4 of the manuscript lists each output beside the statement it certifies.

## Replay

From this directory (or from the repository root via `make check`), with GAP 4.15.1, PARI/GP 2.17.3, and Python 3 (standard library) on `PATH`:

```sh
bash verification/replay.sh
```

With Nix:

```sh
nix shell nixpkgs#gap nixpkgs#pari nixpkgs#python3 --command bash verification/replay.sh
```

`replay.sh` verifies `rszb-data/SHA256SUMS`, `level3-inputs/SHA256SUMS`, and `SHA256SUMS`, regenerates every output into a temporary directory, and compares each regenerated file byte for byte with the shipped output. It writes nothing into the repository tree. Runtime is about four minutes (`lettersearch.gp` about two minutes, `ysearch.gp` about one minute). No computation uses randomness.

## Inputs and provenance

- `level3-inputs/jline-pruned.txt` and `level3-inputs/jline-full.txt`: copied unchanged from `verification/level3/` of *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants* (DOI `10.5281/zenodo.24942644`). See `level3-inputs/PROVENANCE.txt` and `level3-inputs/SHA256SUMS`.
- `rszb-data/gl2_3adic.txt` (together with `gl2data.m`, `groups-README.md`, and `repo-README.md`): fetched unchanged from `AndrewVSutherland/ell-adic-galois-images` at commit `66b7084148a4da13b49e0daaa76d88d64d9e085f`. See `rszb-data/PROVENANCE.txt` and `rszb-data/SHA256SUMS`.

## Outputs and trust boundary

All computations are exact and are trusted as executions of GAP 4.15.1, PARI/GP 2.17.3, and Python 3:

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

Proved in the manuscript: the reduction to level nine, Lemma 3, the deductions from the imported results, and Proposition 4 given the listed exact computations. Imported: Rouse–Sutherland–Zureick-Brown (Corollary 1.3.1, §8.1, §8.3 and repository data at commit `66b7084148a4da13b49e0daaa76d88d64d9e085f`), Elkies (§§1–3), and the avoider generators of *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants*.
