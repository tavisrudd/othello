# All-Depth Griffiths Classes and Selmer Growth in a Symmetric Fifth Power

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24990695-blue.svg)](https://doi.org/10.5281/zenodo.24990695) · Originally published 2026-12-08 ([10.5281/zenodo.24990696](https://doi.org/10.5281/zenodo.24990696))

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_griffiths_all_depth.pdf) · [TeX source](sym5_griffiths_all_depth.tex) · [Verification script](replay.sh)

**We prove, conditional on the Fano-cycle construction, trace identity, and $`3`$-adic transport model of the companion papers, that the symmetric-fifth Griffiths group of $`E^5_{\overline{\mathbf Q}}`$ for $`E = 176\mathrm{c}2`$ contains $`\mathbf Q \oplus \bigoplus_{n \ge 1} U_n`$ across every depth $`n \ge 1`$.**

Each $`U_n`$ is an absolutely irreducible induced representation of dimension $`3^n`$ with splitting-field Galois group $`C_2^{3^n} \rtimes H_n`$ ($`|H_n| = 2 \cdot 3^{3n-2}`$), and the 17-adic Abel–Jacobi map embeds every layer $`U_n`$ into the direct limit of Bloch–Kato Selmer groups $`\varinjlim_L H^1_f(L, \mathrm{Sym}^5 V_{17}(E)(-2))`$. Earlier work via the period-three return at $`p = 23`$ ($`\ell = 7`$) activated only depths divisible by 3. We remove the divisibility restriction by combining all-depth finite-state Kummer ramification certificates at the ordinary primes 17, 43, and 107 with a period-one Fano fixed-line detector at the unique admissible one-step return prime $`p = 43`$ ($`\ell = 17`$) over the nonsplit marking field 𝔽₄₃². Exhaustive C/OpenMP enumeration at both conjugate markings $`\pm s`$ (independently cross-checked in Rust at $`+s`$ across all $`13.68 \times 10^6`$ non-identity fixed lines) evaluates the normalized mod-17 graph functional to $`4 \not\equiv 0 \pmod{17}`$, and the local transport product satisfies $`a(8)b(8) \equiv 15 \equiv 12^2 \pmod{43}`$, ensuring that the returning transport quadratic extension splits completely at 43 at every depth $`n \ge 1`$. We also establish opposite-parity joint Kummer independence ($`3^m + 3^n`$), joint independence at depths 3, 6, 9, 12 (551,880 classes), and two-sided reverse-orientation squareclass rank $`2 \cdot 3^n`$ at every odd depth.

## Verification

| Claim | Status | How to check |
| --- | --- | --- |
| All-depth Kummer rank $`3^n`$, exact groups $`C_2^{3^n} \rtimes H_n`$, opposite-parity and depths `(3, 6, 9, 12)` joint rank `551,880` | finite-state certificates at 17, 43, 107 + independent midpoint resultants (60 pairs) | `make check` (< 30 s) |
| Two-sided reverse-orientation squareclass rank $`2 \cdot 3^n`$ at odd depths | exact finite-state periodic certificates | `make check` |
| Unique period-one prime 43, local order 17, mod-17 tensor functional `r_2 + 14 r_3 + 3 r_4 + 10 r_5` | exact SymPy determinants + two independent contraction implementations | `make check` |
| Nonsplit specialization compatibility over ℤ₄₃[√8], `a(8)b(8) = 12^2 (mod 43)`, smoothness of $`V_s`$ over 𝔽₄₃² | exact symbolic identities, unit norms, Gröbner smoothness across all 5 charts | `make check` |
| Fixed-line sums over 𝔽₄₃² (`r = (9, 1, 8, 9, 0)` mod 17, normalized `4`, scaled `15`, `0/300` mismatches) | C/OpenMP at `±s` (`fano_enum.c`) + independent Rust at `+s` (`fano_verify_rs.rs`) | `make detector-c` (~3.5 min), `make detector-rust` (~4.5 min) |
| Statement map, import and evidence registries, ledes, disclosures, vocabulary | source consistency only, no mathematics | `make check` |

Run from this directory (Python 3.10+ with NumPy and SymPy for `make check`; GCC with OpenMP for `make detector-c`; Rust `rustc` for `make detector-rust`):

```sh
make check
```

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content. Exact
computations used Python, C, and Rust.

## Citation

Tavis Rudd, *All-Depth Griffiths Classes and Selmer Growth in a Symmetric Fifth Power*, December 2026, DOI
[10.5281/zenodo.24990695](https://doi.org/10.5281/zenodo.24990695). The repository
is `tavisrudd/sym5-griffiths-all-depth` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
