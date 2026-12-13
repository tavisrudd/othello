# Separating the possible scales

13 December 2026

The appendix needs only $0.290<T<0.314$ and $0.299<T_*<0.300$.
The replay checks the rational arithmetic for the stronger enclosures
$0.294379971\le T\le0.310511612$ and
$0.2991058604803\le T_*\le0.2991058604804$.
For $R=(T/T_*)^2$ it gives $0.968649529\le R\le1.077719761$.

Run from the repository root with Bash, GNU Make, sha256sum and CPython
3.12 or 3.13. Only the Python standard library is needed. Do not disable
assertions.

```sh
make verify
```

The target runs the following commands in Bash. With CPython 3.12.16
one can also compare both streams byte for byte without the filter.

```sh
set -eo pipefail
cd verification
sha256sum -c SHA256SUMS
strip_version() { sed -E '1s/^Python [0-9]+[.][0-9]+[.][0-9]+ /Python /'; }
python3 -I -B E-replay.py | strip_version | cmp - <(strip_version < E-evidence.txt)
```

The checksum manifest pins the script (4515 bytes) and stdout (1627
bytes). CPython 3.13.18 and 3.12.12 reproduce all fields except the
version string. Success requires all assertions and a matching transcript,
ending in `PASS: 15 entries, both sums, tail bounds, strict separations`.

The script has no external inputs or randomness. It uses Fraction and
integer square roots with 96 fractional bits, 32 terms and remainders
for each series, three simultaneous arithmetic and geometric mean steps,
eight dyadic endpoints and seven midpoints. Each printed approximation
in the appendix must be within 0.003 of both endpoints of its interval.
The extra grid comparison tries denominators from 1 through 99 and checks
the next denominator by the same strict inequalities. The paper uses
only 8. No search over surfaces or cycles enters the calculation.

The proof supplies convexity, the analytic tail majorant, the meaning
of the two integrals and the discrete restriction on the scale.
The checker tests arithmetic under these hypotheses. The transcript
allows direct checks of the sums using the printed thousandths in place
of the full intervals. The total allowance on either sum is 381/128000.
Independently of the final division in the script, the coarse endpoints
give $8\cdot290^2-7\cdot300^2=42800$ and
$9\cdot299^2-8\cdot314^2=15841$. Both are positive. The arithmetic
relies on Python's integer and rational operations. Replaying under a
second interpreter checks portability of the same algorithm.
