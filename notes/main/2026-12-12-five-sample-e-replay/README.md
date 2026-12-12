# C1446 · Independent replay of the five-sample separation test

12 December 2026 · Private evidence for the C1446 team

The supplied rational checker passes. The coarse bounds already imply
$7/8 < R < 9/8$ for $R=(T/T_*)^2$. **If the geometric proof gives
$8R\in\mathbb Z$, this forces $R=1$.** Both integrals are positive.
There is no need to improve the denominator or find the normalization
by fitting a multiple of the proposed answer.

## Inputs and replay

This directory preserves the two files supplied with
`~/Downloads/E-period-check.md`, §6 (report SHA-256
`0f073d80c09b8aacefee249c8ba34b3e9d57352f4250c1fa13aa497f0b2f1c30`).
`E-replay.py` is 4515 bytes and `E-evidence.txt` is 1627 bytes.
Their hashes in `SHA256SUMS` agree with the return's §8. No source or
output bytes were edited. Use the candidate in `E-period-check.zip`,
member `02-candidate.md` lines 202–237, for the analytic inequalities.
Its SHA-256 is `02262dfa8f7b8986af8461b1b4800a34a874d3b540671221763186d85f790e91`.

Run from this directory in Bash. With CPython 3.12.16, compare all bytes.

```sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -I -B E-replay.py | cmp - E-evidence.txt
```

The actual local replays used CPython 3.13.18 and 3.12.12. The only
difference is the interpreter version field in the first line. Compare
both streams with just that field removed, retaining the precision settings.

```sh
set -eo pipefail
sha256sum -c SHA256SUMS
strip_version() { sed -E '1s/^Python [0-9]+[.][0-9]+[.][0-9]+ /Python /'; }
python3 -I -B E-replay.py | strip_version | cmp - <(strip_version < E-evidence.txt)
uv run --offline --no-project --python 3.12.12 python -I -B E-replay.py | strip_version | cmp - <(strip_version < E-evidence.txt)
```

This is a replay of an external Python artifact. Neither Ergodis nor
Ergodis-Evolve executes its CPython assertions or reproduces its exact
Fraction and isqrt transcript. No new numerical kernel was needed. The
two runs use the same algorithm. They check portability and fidelity only.

## Arithmetic and independent checks

There are eight endpoints $2^{-j}$ ($0\le j\le7$) and seven midpoints
$3\cdot2^{-j-1}$ ($1\le j\le7$). The two sides of the singularity are
rescaled by 20 and 80. The checker uses 96 fractional bits for directed
square roots, 32 terms plus remainders for the two arctangents and
$\operatorname{atanh}(1/3)$, and three simultaneous arithmetic and geometric
mean iterations. All other arithmetic is rational. The modulus for
$K$ is $k=\sqrt2-1$, and $T_*=4kK(k)^2/15$. No random inputs or external data
are used. Do not enable Python optimization.

The lower and upper AGM endpoints bracket the limiting mean because every
iteration stays between its two inputs. Positive reciprocation reverses the
bounds. Each of the 15 printed entries is within $0.003$ of the corresponding
integrand value. Conditional on decreasing convexity and the improper-tail
estimate in §6, midpoint sums bound the regular part from below and trapezoids
bound it from above. The lengths sum to $127/128$, so the displayed table
needs a total allowance of $381/128000$ on each side. Adding the tail to the
unrounded bounds gives

- $0.294379971\le T\le0.310511612$,
- $0.2991058604803\le T_*\le0.2991058604804$,
- $0.968649529\le R\le1.077719761$.

For an independent check of the separation, discard the extra precision.
The printed bounds give $290/300 < T/T_* < 314/299$. Indeed,
$8\cdot290^2-7\cdot300^2=42800$ and
$9\cdot299^2-8\cdot314^2=15841$ are positive. This calculation uses no
search over possible denominators. The separate Arb integration recorded in
`notes/C1446/2026-12-11-c1446-explicit-fibrations.md` §1 lies inside the
replayed interval. That computation uses a different quadrature and was
not rerun here.

## Mystery ledger · ej + tt

The width required for separation comes from the denominator. A power of
two up to eight suffices even after rounding. The sharper transcript still
admits $17/16$, so an argument giving only $16R\in\mathbb Z$ would require
a tighter enclosure. The replay settles the missing AGM table and
target checks. It cannot certify the geometric ratio, marking, local
differential bounds, convexity, statistical normalization or literature
claims. Those inputs belong to the mathematical review.
