# Certified central derivative and comparison for 176c2

For the arithmetic Euler product $`L(s)=L(\mathrm{Sym}^5 E,s)`$ and
the period in the manuscript's normalization, the certificate encloses
$`\kappa`$ with

```math
\Omega = \frac{u_+^6|u_-|^3}{(2\pi)^3}, \qquad
\kappa = \frac{L''(3)}{2\Omega}.
```

Under the geometric identifications of the
[Green calculation](../green/README.md), it also bounds the signed
discrepancy $`\kappa/(Rq_0)-1`$, where $`R`$ is the absolute height
determinant and $`q_0=1/(2^{13}11^3)`$.

| Input for the derivative | Upper bound on relative radius of $`\kappa`$ | Upper bound on absolute relative discrepancy |
| --- | ---: | ---: |
| Functional equation | $`5.08\cdot10^{-45}`$ | $`5.08\cdot10^{-45}`$ |
| Functional equation and $`L(3)=0`$ | $`3.21\cdot10^{-49}`$ | $`3.21\cdot10^{-49}`$ |

Both signed intervals contain zero. The entries in
[comparison.json](comparison.json) are outward decimal endpoints and
bounds. The entries under `height_comparison` use the full determinant
ball from the Green certificate under the marked source and special-fibre frame identifications. Neither is needed for the analytic interval alone.
The enclosure for $`\kappa`$ uses the period and derivative certificates.

## Replay

From the paper directory, run the retained certificate check with
Python 3.11 or later using only its standard library.

```sh
python3 verification/analytic/replay.py
```

The command verifies hashes, regenerates both exact fixed-point period
certificates, checks their nesting, checks the analytic control overlap,
and regenerates the rational comparison byte-for-byte. It takes the
retained analytic and Green certificates as inputs.

For the full analytic replay, use a C11 compiler, FLINT 3.6.0, PARI
2.17.3, Python 3.11 or later, Bash, GNU coreutils and pkg-config. FLINT
supplies the Arb and Acb interval types. Expose the library and headers
with FLINT's `flint.pc` on the pkg-config search path, and set
`PARI_PREFIX` to the PARI installation prefix containing `include`,
`lib` and `bin/gp`. The replay compiles in a temporary directory.

```sh
bash verification/analytic/replay.sh
```

The reference run took 52 seconds with GCC 15.3.0 on 64-bit Linux. The
single-threaded runs each apply a 14-minute timeout and a virtual
memory limit of 3,800,000 KiB. No random seeds or network access are
required. To regenerate an individual analytic certificate on standard
output, pass `--stdout primary` or `--stdout control`. The source
hashes and byte counts identify the exact checked version. To
regenerate the Green inputs separately, use the Green replay guide.

## Mathematical inputs and checked arithmetic

The [manuscript proof](../../sections/analytic-enclosure.tex) gives the
residue identity and the four explicit error bounds. The computation
imports §6 of [*Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer
Group for the Symmetric Fifth Power of an Elliptic Curve*](https://github.com/tavisrudd/sym5-fano-selmer) for the local
factors, entire continuation, strip boundedness and functional
equation. The first row retains the completed constant term
$`2L(3)`$. The second row assumes $`L(3)=0`$, which follows under
either (P) or (D) of Section 6.5 by [Theorem 1.2 of v0.7.0](https://github.com/tavisrudd/sym5-fano-selmer). The normalization uses the minimal model
$`y^2=x^3-x^2-77x+289`$ with discriminant $`-2^8 11^3`$ and Néron
differential $`dx/(2y)`$. The quintic conductor is $`2^{12}11^5`$, the
root number is $`+1`$, and the bad Euler factors at 2 and 11 are
$`1`$ and $`(1-11^{-s})^{-1}`$. The real and anti-real periods are on
primitive eigencycles, with $`u_-=2w_2-w_1`$ for a tilted period basis
satisfying $`\Re w_2=w_1/2`$. See Dummigan–Watkins, *Critical Values of Symmetric Power L-functions*, Proposition 3.3(2) (DOI `10.4310/PAMQ.2009.v5.n1.a4`).

[The C program](central_derivative.c) uses PARI elliptic traces and exact
FLINT operations for the coefficient stream. The functions
`error_budget` and `central_coefficients` implement the four displayed
error bounds in the manuscript. The comparison script uses Python
fractions to verify the stated strict inequalities from the outward
endpoints. The analytic control changes the coefficient
cutoff from 9 million to 11 million, precision from 192 to 224 bits,
grid step from $`1/20`$ to $`1/22`$, grid half-width from 800 to 920
steps, tail contour from 43 to 46, and Taylor order from 54 to 60.
The bounds use the Hasse majorant, rotated gamma integrals, Poisson
summation, and a Taylor remainder bound for each logarithmic bin.
The bins have integer center at distance at most half the bin width
from either end. Multielement bins of width at most one sixteenth of
their left endpoint ensure $`|\log(n/n_0)|\le1/32`$. Singletons use
$`n_0=n`$. The interval for each completed coefficient is widened by
its error budget before evaluating the derivative. The separate
PARI/GP check uses direct affine counts and Newton identities through
the first three prime powers at every good prime up to 47, and checks
the bad coefficients and functional-equation data against PARI's
quintic implementation.

The 70- and 110-place fixed-point period runs use integer bisection,
integer square-root bounds, arithmetic and geometric iterates, and
the alternating series in Machin's identity for $`\pi`$. They take the
standard complete elliptic integral formula for the arithmetic–geometric
mean as input. [DLMF §19.8](https://dlmf.nist.gov/19.8)

The two analytic runs and the two period runs are precision controls of
their respective implementations. The trust boundary includes the
cited analytic theorems, the integral and period derivations, their
implementation, exact arithmetic in Python and FLINT, PARI elliptic
point counting, and outward-rounded FLINT complex balls. The Green
determinant ball is an input to the comparison alone. Its hypotheses
are stated in the Green proof and supplement. An exact leading-term
identity and rationality of $`\kappa/R`$ remain open.
