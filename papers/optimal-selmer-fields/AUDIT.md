# Dependency and verification audit — Packet 04

## Mathematical status

| Claim | Status |
|---|---|
| Optimality of signed-coordinate field composita | Proved for any full signed-permutation group over a characteristic-zero coefficient field, with any faithful permutation group H. |
| Exact cubic path-group stabilizer indices | Proved by valuation congruences; at most three coordinates determine every nonempty pointwise stabilizer up to translation. |
| Exact closed minimum m_n(r) | Proved by capacity minimization; explicit minimizing subsets constructed. |
| All n,r covered | By proof, not extrapolation. Computation checks bounded depths and transition sizes only. |
| Galois-extension obstruction | Proved using absolute irreducibility and faithfulness. |
| Exact minimum 4*3^(2n) for one dimension per orientation | Proved under Packet 03's full joint sign kernel and pair transitivity at odd n. Not asserted at even depths. |
| Concrete symmetric-fifth realization at coefficient 7 | Conditional on source geometric cycle detectors and their specialization, arithmetic transport independence, Selmer descent, and two independent rational seed classes. |
| Uniform extension-degree bound for constructed rank | Conditional arithmetic corollary; no rank equality is invoked. |

## Independent checks

- All path permutations fixing zero enumerated through n=4. Intersections of their fixed-point masks give stabilizers independently of the valuation formula; the proof of three-point sufficiency establishes completeness of the triple enumeration.
- All subsets enumerated through n=2.
- All 98 subgroups of the signed group of order 48 enumerated at n=1, and invariant dimensions computed via average trace. Exact minima agree: 1, 6, 24, 48.
- Separate capacity minimization, 300 transition cases through n=10. The formula itself uses exact integer arithmetic.

## Interpretation restrictions

The minimum is for the specified representation U_n, not for the whole Griffiths group or Bloch–Kato Selmer group. Other representations, seed classes or new geometric classes may produce higher rank over smaller fields. The minimization is over every finite extension L of the base field, whether or not inside the splitting field, by reducing to P intersect L. The explicit optimal coordinate fields need not be Galois. The full Galois field is unavoidable for even a single nonzero invariant in an irreducible layer if the extension is required to be Galois.

Applications depend on the original unrefereed source geometry. No Fano detector replay, analytic rank equality, exact total Selmer rank computation, or novelty certification is supplied. Different coefficient-prime Selmer ranks are not added. No cumulative full sign kernel at arbitrary mixed depths is assumed, and optimization across multiple depths remains a separate problem.
