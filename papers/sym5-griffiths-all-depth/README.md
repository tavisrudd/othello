# All-Depth Griffiths Classes and Selmer Growth in a Symmetric Fifth Power

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_griffiths_all_depth.pdf) · [TeX source](sym5_griffiths_all_depth.tex) · [Verification script](replay.sh)

**We prove that for the non-CM elliptic curve $`E = 176\mathrm{c}2`$ over $`\mathbf Q`$, the symmetric-fifth summand of the rational Griffiths group of $`E^5_{\overline{\mathbf Q}}`$ contains an explicit Galois subrepresentation $`\mathbf Q \oplus \bigoplus_{n \ge 1} U_n`$, where each $`U_n`$ is an absolutely irreducible induced representation of dimension $`3^n`$ with exact splitting-field Galois group $`C_2^{3^n} \rtimes H_n`$ ($`|H_n| = 2 \cdot 3^{3n-2}`$), and that the $`17`$-adic Abel–Jacobi map embeds every layer $`U_n`$ into the direct limit of Bloch–Kato Selmer groups $`\varinjlim_L H^1_f(L, \mathrm{Sym}^5 V_{17}(E)(-2))`$.**

Earlier work via the period-three return at $`p = 23`$ ($`\ell = 7`$) activated only depths divisible by $`3`$; we remove the divisibility restriction by combining all-depth finite-state Kummer ramification certificates at the ordinary primes $`17`$, $`43`$, and $`107`$ with a period-one Fano fixed-line detector at the unique admissible one-step return prime $`p = 43`$ ($`\ell = 17`$) over the nonsplit quadratic marking field 𝔽₄₃². Two independent exhaustive enumerations of the four non-identity $`A_5`$ conjugacy classes ($`13.68 \times 10^6`$ fixed lines over 𝔽₄₃²) evaluate the normalized mod-$`17`$ graph functional to $`r_2 + 14 r_3 + 3 r_4 + 10 r_5 \equiv 4 \not\equiv 0 \pmod{17}`$ (scaled value $`15 \pmod{17}`$) at both conjugate markings, and Néron specialization certifies compatibility over ℤ₄₃[√8]. We also establish opposite-parity joint independence ($`3^m + 3^n`$), joint independence at depths $`3, 6, 9, 12`$ ($`551{,}880`$ classes), Artin-twist Selmer amplification, and two-sided reverse-orientation joint rank $`2 \cdot 3^n`$ at every odd depth. Geometric realization rests on the Fano-cycle construction, fixed-line trace identity, and $`3`$-adic Borel-image transport model of the companion papers.

## Verification

| Claim | Status | How to check |
| --- | --- | --- |
| All-depth Kummer rank $`3^n`$, exact groups $`C_2^{3^n} \rtimes H_n`$, opposite-parity and depth-12 cumulative rank `551,880` | finite-state certificates at 17, 43, 107 + independent midpoint resultants (60 pairs) | `make check` (< 30 s) |
| Two-sided reverse-orientation joint rank $`2 \cdot 3^n`$ at odd depths; $`p = 653`$ period-20 check | exact finite-state periodic certificates | `make check` |
| Unique period-one prime 43, local order 17, mod-17 tensor functional `r_2 + 14 r_3 + 3 r_4 + 10 r_5` | exact SymPy determinants + two independent contraction implementations | `make check` |
| Nonsplit specialization compatibility over ℤ₄₃[√8] and smoothness of $`V_s`$ over 𝔽₄₃² | exact symbolic identities, unit norms, Gröbner smoothness across all 5 charts | `make check` |
| Fixed-line sums over 𝔽₄₃² (`r = (9, 1, 8, 9, 0)` mod 17, value `4` mod 17, `0/300` mismatches) | two independent exhaustive implementations: C/OpenMP (`fano_enum.c`) and Rust (`fano_verify_rs.rs`) | `make detector-c` (~3.5 min), `make detector-rust` (~4.5 min) |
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

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
