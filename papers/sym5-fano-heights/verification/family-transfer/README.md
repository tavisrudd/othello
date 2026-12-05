# Arithmetic checks at $`u=3/2`$ and $`u=78/25`$

Run `bash replay.sh` in this directory for the exact rational and finite-field
checks. Python 3.8 or newer is sufficient. Run `bash replay.sh --root-numbers`
to add the conductor and root-number computation, replayed with PARI/GP 2.17.3.
The scripts read no other files outside this directory.

The family uses $`z=(5u^2-729)/(u^2-5)`$, $`w=729/z`$ and reciprocal transport
with $`c=3u/z`$. The target short Weierstrass equation is
```math
y^2=x^3-27(z-5)^2(z+27)(z+243)x+
54(z-5)^3(z+27)(z^2-486z-19683).
```
The certificate checks the twist identity and discriminant on both fibres,
using the seed $`u=7`$ for the graph-specialization comparison. On $`u=78/25`$
it checks nonintegral $`j`$, and good reduction and point counts at
$`7,11,23,97`$. On $`u=3/2`$ it checks the rational change to the minimal
model, good reduction and point counts at $`7,11,167,223`$, and split
markings and graph eligibility at the last two primes. The marked-sum
replay for those two primes is in [family-graphs](../family-graphs/).

## Shared graph measurements

The graph functional, its transport and both imported measurements are
from Tavis Rudd, *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer
Group for the Symmetric Fifth Power of an Elliptic Curve* (December 2026),
[doi:10.5281/zenodo.24802771](https://doi.org/10.5281/zenodo.24802771),
§2 (marked cycles and elliptic transport) and §3 (Theorem “The graph
functional; evaluation by fixed lines”, Lemma “Smoothness”, Proposition
“The three rows; computer-assisted”, and the raw-log and transport
tables). The source's public supplement identifies the two-prime
witnesses in `verification/twist_fixed_lines.json`,
`verification/rational_pair_97.json`, `verification/transport_table.json`
and `verification/marked-sums-k1/`. The checker takes exactly the two
transported rows printed in that proposition as input. It uses the
source's half-trace convention and the source's target generators
$`G_{23}=(0,6)`$, $`G_{97}=(10,15)`$, identified with the short model by
the seed coordinate isomorphism over each residue field.

At both graph primes the residues of $`z,w`$ and their two marking
pairs agree with the seed. Thus the marked cubic and normalized incidence
reductions, fixed-line sums and their multiplicities are shared. The
source's smoothness and the validity of the measurements apply to these
same reductions. At 23 the reciprocal scaling changes by a factor
$`-1`$ relative to the seed and at 97 it is unchanged. Inversion is odd
on the projected cycle, so the new rows are $`(0,-1)`$ and $`(3,0)`$;
their determinant is $`3\bmod 7`$. The replay checks the rational
specialization, the marking residues, target eligibility and sign
transport. The fixed-line enumerations are external inputs.

At 11 the good Frobenius traces are $`0`$ on $`u=3/2`$ and $`-6`$ on
$`u=78/25`$. The determinant check pairs the
six eigenvalues of $`\operatorname{Sym}^5E[7](-2)`$ into pairs with
product $`11`$ modulo seven and uses power sums from the one quadratic
Frobenius polynomial. The determinants are respectively $`6`$ and $`4`$ modulo seven. This excludes rational invariant
seven-power torsion in $`V/T`$, where
$`T=\operatorname{Sym}^5T_7(E)(-2)`$ and $`V=T\otimes\mathbf Q_7`$.
The two graph rows then give two independent rational classes from the
projected cycles. The cycle-class finite conditions are imported from
the same source, §4. The nonintegral $`j`$ rules out CM. These checks
give a Selmer lower bound; the upper bound on the second fibre is open
in this comparison.

## Functional-equation signs

The optional GP script applies `ellminimalmodel`, `ellglobalred` and
`lfunsympow(E,5)` to the two rational fibres and the seed. All three
root numbers are $`+1`$. The elliptic conductors differ, so the curves
lie in distinct rational isogeny classes. The seed sign also appears in §6 of the cited
source. The two new signs are PARI local-factor computations, and the sign
comparison only gives even parity when analytic continuation and the
functional equation are used. The script performs no central-value,
derivative, or regulator computation.

## The progression through the seed

The family proposition reuses the two seed rows from Proposition 3.9 of the cited paper. Their determinant is 4 modulo seven. At five the seed has good reduction and trace −3. The determinant of one minus arithmetic Frobenius on the twisted symmetric fifth is 10044/125, congruent to 1 modulo seven, as computed just after Lemma 4.3 there. Lemma 3.7 supplies the smoothness and the split marking pairs at 23 and 97. These are imported finite data. The replay above checks the same split markings and the transfer of the rows. The manuscript proves constancy on the three residue disks, the good model at seven for primitive parameters, and density by height using the two relative classes.
