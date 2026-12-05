# Analytic feasibility screen

The cheapest new positive-sign reciprocal pair in the [bounded fibre scan](../scan/)
is \(u=3/2,18\). PARI and SYMPOW both give quintic conductor
\(317499070821433344=2^{18}3^{10}29^5\) and sign \(+1\).
The sign forces even central order. Order zero and order two remain
possible, as do higher even orders. Neither the central value nor a
derivative was evaluated.

| \(u\) up to reciprocation | Elliptic conductor | Quintic sign | Central order evidence | PARI central-value coefficients |
| --- | ---: | ---: | --- | ---: |
| \(7\) | 176 | \(+1\) | Seed control. The [certified derivative](../../C1345/report.org) identifies exact order two using Paper B's central vanishing. | 307,266 |
| \(9/5\) | 6,480 | \(-1\) | Odd. [Martin–Watkins as recorded in C1308](../../C1308/report--reciprocal-pair.org) reports numerical order three. | 7,947,497 |
| \(4\) | 3,776 | \(-1\) | Odd. [Martin–Watkins as recorded in C1308](../../C1308/report--reciprocal-pair.org) reports numerical order three. | 99,452,973 |
| \(3/2\) | 150,336 | \(+1\) | Even, exact order open. | 2,906,018,166 |
| \(3\) | 2,979,504 | \(+1\) | Even, exact order open. | 109,452,753,189 |
| \(5\) | 1,461,680 | \(+1\) | Even, exact order open. | 2,832,602,074,014 |

Odd sign excludes exact order two for the two controls because the
nonvanishing completion factor preserves the order. The table's PARI
costs are estimates for evaluating at the center in a domain of zero
width and height, even for controls where parity already gives central
vanishing. The derivative estimates refer to initialization through
second order in that same domain. The cheapest new positive-sign pair
requires 3,107,705,117 coefficients at that setting, about 9,620 times
the PARI estimate for the seed.

SYMPOW independently estimates 1,890,058,240 terms for the central value
and 1,106,771,968 for the second derivative with its eight-digit recipe on
\(u=3/2\). It skipped every requested evaluation under the one-million-term
cap. Both estimates are implementation-specific. A different algorithm
could change the cost. The two available recipes do not supply a cheap
positive-sign order test for Stage 1.

## Replay

Run from the Othello repository root with GP from PARI 2.17.3 and SYMPOW
2.023.7. The latter needs its standard fifth-power weight data. The shell
script accepts `GP` and `SYMPOW` to select the executable paths. No random
seeds are used. The model, GP script, shell replay and saved output are
136, 1,015, 501 and 1,031 bytes, respectively.

```sh
sha256sum --check notes/C1349/analytic/SHA256SUMS
bash notes/C1349/analytic/replay.sh | diff -u notes/C1349/analytic/costs.txt -
```

The exact short model and rational substitution are in
[model.gp](../scan/model.gp). GP verifies the seed minimal model, checks
that each displayed curve has nonintegral \(j\), and checks that the
conductors and signs agree with the reciprocal \(27/u\) for all six
pairs. All displayed non-seed curves have elliptic conductor different
from the seed, so they are outside its rational isogeny class.
The sign and conductor checks trust the local arithmetic algorithms in
PARI and, for \(u=3/2\), the independent SYMPOW implementation. The
coefficient budgets are tool estimates, without a rigorous enclosure of
any new central value. The recorded versions and commands reproduce the
cost and parity screen only.
