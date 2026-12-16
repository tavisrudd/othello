# Numerical Verification

From the paper root, run:

```sh
bash verification/replay.sh
```

The same script works from any directory. It requires Bash and Python 3.9 or
later, uses the standard library, writes no files, and needs no network access,
Git checkout, native evaluator or numerical kernel sources. A normal replay
takes a few seconds. It checks the direct inputs against `numeric-manifest.json` and the new bundles against their own checksum lists before regenerating the bounded outputs.
Any mismatch or missing artifact fails the replay.

## Central order

The [graph test](graph/README.md) checks the retained fixed-line data and transport. The [companion test](companion/README.md) checks the twist certificate, the two tails and the sharper derivative and quotient implications. The graph point contradicts simultaneous nonvanishing by the transfer proof. The twist interval locates the zero on the original factor. The implication from a central zero to the sharpened interval is checked separately from the proof that the zero occurs. These two steps use no height data. The final quotient uses the additional height inputs.

## What Is Recomputed

* `analytic/check-direct.py` independently decodes the 872-byte direct
  certificate, reconstructs its request fingerprint, and compares all three
  ordinary-derivative endpoint rows with both retained native receipts. It
  checks exact summation coverage, the count of good primes after removing
  the three bad primes, the mesh sample count, replay success, positivity of
  the second derivative, and its full width below one ten-thousandth.
* `analytic/refine.py` decodes the direct and coarse (cutoff 10^10) derivative certificates
  and the independent scalar certificate. Exact rational arithmetic recombines
  their finite sums and bounds the second-moment tail at integer contour shift
  sixteen. The local gamma shifts imply gamma(3) = 1/(4 pi^6). Rational bounds
  for log N, log 2pi, pi and Euler's constant prove 0 < C < 235 for the
  coefficient of L(3). The resulting refined interval is
  [19.929759011560355, 19.929759246224224].
* `heights/assemble.py` checks the two retained contour endpoint records for
  each real entry. Positive atanh series with geometric remainder bounds
  enclose log(3), log(11) and log(29). Directed rational interval arithmetic
  adds the finite coefficients and independently encloses the signed height
  determinant and its absolute value R.
* `periods/comparison.py` encloses the three real roots of the elliptic cubic,
  applies directed arithmetic-geometric means and Machin's arctangent identity,
  and reproduces the primitive periods and Omega. It then repeats the complete
  bounded square-class enumeration described below.
* `calibration/check.py` reports uncertified evidence: the deviation of the
  midpoints of the certified derivative intervals from the value predicted by
  405/24389, the number of reduced fractions with entries at most 1,000,000 in
  the direct quotient interval, the expected number of shape-allowed fractions
  there and in the scalar-assisted interval, and the midpoints of the
  truncated central-value sums at smoothings 1 and 5/4.
* `criterion/check.py` checks the two rational targets 405/24389 and
  289/17400, their valuation profiles, formal arithmetic witnesses and
  disjoint derivative bands. The refinement separately compares those bands
  with the direct interval.

The finite height matrix, ordered as AA, AB, BB, is

```text
(46656 log(3), 144 log(11), 384 log(3) - (3040/9) log(29)).
```

Its real entries are imported in `heights/diagonal.json` and
`heights/mixed.json`. Their two contour records agree entry by entry. The
assembled determinant lies in
[231288910.339036595154, 231288910.339036595155]. The period convention is
Omega = 8 U^6 V^3/(2 pi)^3, with the Neron differential dx/(2y).

## Search Completeness and Interpretation

The coarse quotient interval in `periods/comparison.json` comes from the
derivative certificate with cutoff 10,000,000,000. Enumerated candidates are reduced positive fractions
m/n within that interval, with m,n at most 1,000,000, 7 not dividing n, and
q in 29 a times the rational squares for a among 1,2,3,5,6,10,15,30.
For every a the checker splits the squarefree number 29a as f g, enumerates
all denominators g j^2 up to the bound, and encloses every permitted numerator
square root. The coprimality and interval tests leave exactly 31 fractions.
This proves completeness for the stated finite domain.

Only 405/24389 survives the direct and refined derivative comparisons among
those fractions. The two target bands are
[19.929759128892,19.929759128893] for 405/24389 and
[19.933777886906,19.933777886907] for 289/17400. Their arithmetic profiles
and formal witnesses are consistency tests under the conditional leading-term
formula, not computations of the unknown Selmer groups or cycle indices.
A unique surviving bounded fraction proves neither rationality nor equality.
The small scalar enclosure contains zero. The proof of vanishing uses reciprocity and the twist bound independently of this enclosure.

## Imported Computations and Trust Boundary

The curve is y^2 = x^3 - 3024x - 26136. The supplied PARI/GP 2.17.3
symmetric-power local data give conductor 317499070821433344, root number
+1, real gamma shifts (-2,-1,-1,0,0,1), and bad Euler polynomials
1 at two and three and 1-T at twenty-nine. Their exact provenance is retained
in `analytic/sym5.local`. Analytic continuation, the functional equation and
the coefficient bounds used by the evaluator follow from the local calculation and the imported automorphy results in the paper.

The direct derivative certificate records cutoff 14,600,000,000, centre three,
smoothing one, and ordinary uncompleted derivatives through order two. The
native replay receipt records byte-identical regeneration, 210 direct mesh
samples, and independent point-order proofs of all 653,099,301 good-prime
traces. The dense certificate and the receipts are imported execution evidence:
the portable checker verifies their identities and mutual consistency, but
does not repeat the Euler summation, prove the traces again, or rederive the
kernel bounds. The coarse derivative cutoff is 10,000,000,000 and the scalar
cutoff is 20,000,000,000. Both compact certificates are included.

The real endpoint records were produced by validated complex-ball Green
integration using python-flint 0.9.0 and FLINT 3.6.0. This bundle imports those
endpoints and the geometrically derived finite height coefficients; it does
not repeat the integrations or their geometric derivation. The determinant is
assembled in exact rational arithmetic from the endpoint records, separately from the ball arithmetic that produced them.
No private source tree or private numerical implementation is required or
included. `numeric-manifest.json` records all retained artifact identities.

## Full native evaluation

The retained FLINT 3.6.0 executable had SHA-256
`9f88ee9025baebee1a5285a005ede7abf4c4860658e8715c6e306e66f83148dd`.
The evaluator `ergodis-tools` is the author's native symmetric-power L-series program, built against FLINT 3.6.0. It is not publicly released; its certificates and receipts above are. With a derivative-enabled `ergodis-tools` executable, these Bash commands reproduce the native request from the paper root. The executable is an external dependency of this optional replay.

```sh
args=(--curve 0,0,0,-3024,-26136 --local verification/analytic/sym5.local
      --cutoff 14600000000 --twice-s 6 --smoothing 1 --bits 3 --threads 8
      --derivative-order 2)
tmp=$(mktemp -d)
ergodis-tools symmetric-power-l value "${args[@]}" --certificate "$tmp/direct.cert"
cmp "$tmp/direct.cert" verification/analytic/direct.cert
ergodis-tools symmetric-power-l check "${args[@]}" --certificate "$tmp/direct.cert" --verify-traces
ergodis-tools symmetric-power-l tail "${args[@]}" --cutoffs 14600000000
```

The value command took 54 minutes and the check command with point-order proofs took 2 hours 10 minutes on eight threads. Each used less than 56 MiB of recorded peak memory. The tail-only command produces the retained row in `analytic/tail.txt` without traversing the coefficients. [Finite geometry and real transport](height-inputs.md)
