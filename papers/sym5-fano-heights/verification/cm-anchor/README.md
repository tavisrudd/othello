# CM anchor at z = 27

The scripts check the elliptic curve and the Hecke-character data used at
the CM anchor. Run from this directory with PARI/GP 2.17.3:

```sh
bash replay.sh
bash replay.sh --numerics  # Also recompute the Hecke L-values.
```

Set `GP` to the executable if it is not on `PATH`. Each replay checks
`SHA256SUMS` and limits each process to 600 seconds and 2,000,000 KiB of
virtual memory. The numerical output can vary with the PARI version and
arithmetic implementation.

The curve is $`y^2 = x^3 - 1815x - 29282`$, with $`j = 54000`$ and
conductor 4356. The CM field is $`\mathbf Q(\sqrt{-3})`$, of discriminant
$`-3`$; the order $`\mathbf Z[\sqrt{-3}]`$ has discriminant $`-12`$ and
conductor 2 in the maximal order. Identifying the endomorphism order uses
the standard CM classification of $`j = 54000`$; computing the order
discriminant alone does not establish that identification. The marking
satisfies $`u^2=-27`$, so it is defined over the CM field. The curve,
conductor and rank bounds are obtained by PARI's elliptic-curve routines.

For the algebraic character $`\psi`$ used in `hecke.gp`, the CM
representation decomposition gives the factors $`\psi`$, $`\psi^3`$,
$`\psi^5`$, with the usual Tate shifts in the symmetric fifth power. The
script `sympower-signs.gp` extracts PARI's integer root-number metadata
for symmetric powers 1, 3 and 5: $`[-1,1,-1]`$. Dividing successive signs
gives $`[-1,-1,-1]`$ for the three Hecke factors. This relies on the CM
factorization and PARI's local root-number implementation. In PARI 2.17.3,
`src/basemath/lfunutils.c`, `lfunellsympow` multiplies the archimedean
sign by integer local signs from its reduction routines and stores the
product as an integer; it is not produced by rounding a numerical
functional-equation test. The implementation cites Martin and Watkins,
*Symmetric powers of elliptic curve L-functions*, ANTS VII. Source:
<https://pari.math.u-bordeaux.fr/pub/pari/unix/pari-2.17.3.tar.gz>.

The optional Hecke calculation uses 38 decimal digits of working precision.
Its three computed central derivatives are approximately 4.071055,
3.170359 and 3.933984 for powers 1, 3 and 5. These are numerical
approximations, not interval enclosures: neither their nonvanishing nor the
precise order of vanishing is certified here. The sign computation does not
use `lfunorderzero`; the optional numerical script calls it at the actual
center with its default precision. The signs give odd analytic order for
each factor, provided their standard functional equations apply.

The smoothness test constructs the marked cubic from its ten-triple orbit
and computes ranks of the degree-six Jacobian span modulo 23. Rank 210
for each marking excludes a geometric singularity after reduction, hence
also in characteristic zero for the stated integral model. These scripts
do not evaluate the Fano cycles or establish a leading-term height formula.
