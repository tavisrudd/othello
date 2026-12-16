# The twist of discriminant −8 and the derivative at a central zero

Run from the paper root with Python 3.9 or later, using the standard library.

```sh
python3 -I -B verification/companion/check.py
python3 -I -B verification/companion/check.py --emit | cmp - verification/companion/bounds.json
```

The first command checks the byte counts and SHA-256 digests, replays the
inequalities and compares the result with `bounds.json`. The second regenerates
the JSON on stdout, skipping the manifest and saved-result comparisons.
All binary64 endpoints enter the inequalities as exact rational numbers.

## What the replay assumes

The native finite sums are inputs. The checks do not recompute the prime
traces, kernel mesh, rounding errors or finite sums. They take the local
parameters and the analytic identities from the paper. They also take
the original curve's central zero as a hypothesis for the derivative.
Only the quotient needs the period and regulator interval and the height
hypothesis in the paper. The replay establishes neither the central zero
nor an exact value for the quotient.

## The companion value

The twist by −2, scaled by 2, has coefficients −756 and 3267.
The file `twist.local` records the local data for its symmetric fifth power,
including the inverse Euler polynomials 1, 1 and 1+X at 2, 3 and 29.
The sign is +1 and the conductor is \(N=2^{12}3^{10}29^5\).
The checker confirms the model change and the quadratic symbols at 29 and 89.

The file `twist.cert` holds the native scalar record in
`ergodis.symmetric-power-l.v1` format. The checker verifies the request header,
curve, cutoff, arm count, scale tolerance, mesh parameters, term counts,
trace digest against `twist.txt`, and endpoint inequalities. The manifest
pins the remaining bytes, including the accumulators. The truncated value
at 3 lies between 0.50523797 and 0.50523798.

Here is a separate check on the omitted terms. Write \(M=990000000\).
For the positive gamma kernel at shift 12 the two equal arms give the factor
\(2N^6 12!13!14!/(2^{37}\pi^{36})\) multiplying
\(\sum_{n>M}d_6(n)n^{-25/2}\). Apply partial summation with
\(\sum_{n\le x}d_6(n)\le x\sum_{j=0}^5\binom5j (\log x)^j/j!\).
Dropping the negative boundary term bounds this sum by

\[
\frac{25}{2} M^{-23/2} \sum_{j=0}^5\binom5j
\sum_{i=0}^j \frac{21^i}{i!(23/2)^{j-i+1}} .
\]

The checker uses \(\pi>3.14\), proves \(e^{21}>M\) with a finite Taylor
sum, and squares the positive sides to check that the total tail is below
0.000264. This gives \(L_{-8}(3)>0.50497\) without using the native tail size.

## The original curve

The checker uses `../analytic/refine.py` to read `../analytic/direct.cert`
at \(M=14600000000\) and bound the coefficient and moment tail.
Given \(L(3)=0\), the identity
\(L''(3)=D_M-C L_M+4R_2/\gamma(3)\) bounds the distance from the finite
derivative by \(235(3.45\cdot10^{-11})+9.453\cdot10^{-10}\).
The resulting interval is \((19.92975911145,19.92975914633)\).
Dividing by the positive interval for \(2\Omega R\) in
`../periods/comparison.json` gives a relative error below
\(9\cdot10^{-10}\) against \(405/29^3\) under the additional height hypothesis.

## Native input provenance

The original Ergodis executable had 20955872 bytes and SHA-256
`9f88ee9025baebee1a5285a005ede7abf4c4860658e8715c6e306e66f83148dd`.
It is outside this package. The original local file had SHA-256
`4083b01160132ed5dec34d630d9d2c3bb12e6fb168f76c9bfe0fabc4e33c56e6`.
The request check takes this digest as given. The distributed local file
has the same mathematical rows and a different provenance line. Consequently
a fresh native run has a different request hash. Compare the numerical
intervals and trace digest. The following Bash recipe starts in this
directory with BIN pointing to a compatible native executable.

```bash
work=$(mktemp -d)
args=(--curve 0,0,0,-756,3267 --local twist.local --cutoff 990000000
      --twice-s 6 --smoothing 1 --bits 3 --threads 6)
"$BIN" symmetric-power-l value "${args[@]}" --certificate "$work/fresh.cert" > "$work/fresh.txt"
"$BIN" symmetric-power-l check "${args[@]}" --certificate "$work/fresh.cert" --verify-traces
```
