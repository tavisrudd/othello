# The CM graph sum at z = 27

Use the following commands from the paper directory. The two longer
checks are independent of each other. Both include the portable replay.

## Portable arithmetic

```sh
python3 -I -B verification/cm-graph/replay.py
```

Python 3.10 or later suffices. The script checks hashes and byte counts,
regenerates height-bound.json and group-sum.json, then checks the
arithmetic linking the certificates. It recomputes the twisted point
counts, tests the orbit totals and the weighted sums, and applies
Vélu's formulas independently of Sage on all seven multiples of the
root generator. It also checks the separation inequalities with exact
fractions, both from the residual and from the two rounded logarithms.

This level takes as inputs the measured logs, cup weights, geometry,
Mordell–Weil group and interval enclosures. The paper supplies the
geometric comparison, denominator and height arguments. The code
reconstructs the sum without enumerating the characteristic-zero
intersection points. The hash of the rational point uses four signed
lowercase hexadecimal integers, one per line with a final newline,
in numerator and denominator order for x and then y.

## Reduction and rank

```sh
bash verification/cm-graph/replay.sh --sage
```

Use SageMath 10.9 and cmp. With Nix one can prefix the command by
`nix shell nixpkgs#sage -c`. The script regenerates four certificates.

- charts.json records the constants over the two markings and the
  degree-three map in characteristic zero.
- good-reduction.json checks at each marking that the affine cones
  for the singular loci of the cubic threefold, plane cubic and conic,
  and the nontransverse intersection locus, all have dimension zero.
- rank.json uses Sage with proof enabled and database lookup disabled
  for the algebraic rank and generators. The only nonzero torsion
  point is (−22,0). The free generator is P = (209/4,1089/8) up to
  sign and torsion. This calculation makes no analytic rank claim.
- residue.json includes all four nonidentity classes for each marking.
  The algorithm enumerates echelon bases, checks Lefschetz counts,
  compares a transverse chord per orbit and solves the cup equations.
  The chord checks do not provide a second complete enumeration.

All finite-field logs use the order-seven point (46,12) on the large
root model at 97. The code doubles the edge evaluations and multiplies
their projected logs by 4 to undo doubling. Each signed graph gives 6.
Averaging the two markings, applying 9 times the degree-three map and
dividing the coordinates by 18² and 18³ gives (39,34). The CM graph
value (28,70) becomes this point under multiplication by 16. Its log
relative to the reduction of P is 6 modulo 7.

## Elliptic logarithms

```sh
bash verification/cm-graph/replay.sh --transport
```

Use uv and cmp. The command selects python-flint 0.9.0 and mpmath
1.3.0. It regenerates transport.json by order-310 Taylor continuation
from the regular cusp to 7, then through 7+3i to i√27. The recurrences
propagate the input balls and bound the omitted tails. The logarithm
of P uses Carlson's symmetric integral. This is one validated path,
with a separate check of separation from the printed rational bounds.

Within the height bound the comparison leaves ±216. The independently
computed residue 6 modulo 7 selects +216 in the stated edge convention.
The sign uses integrality at 7 separately from the clearing factor
483840 used in the complex comparison.
