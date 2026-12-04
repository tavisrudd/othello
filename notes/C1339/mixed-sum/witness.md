# A finite point on the mixed chart

Enter the pinned shell with `nix develop ~/src/ergodis/nix` before running the commands below. Its Rust compiler matches the cached Ergodis library. A rustup compiler with the same version number can reject that library with E0514.

At the prime 23 with $s=9$ and $27/s=3$, the following graph lines give a solution of all 13 circuit equations. The chart factor product is nonzero, and all 68 individual factor values are recorded in [the certificate](witness.json).

| Marking | Graph coefficients $(A,B,C,D,E,F)$ |
|---|---|
| $s$ | $(0,14,4,8,10,7)$ |
| $27/s$ | $(5,16,19,5,1,22)$ |

The projected input points on the common elliptic curve are $(0,6),(5,2),(4,12),(5,21)$, and the fifth point is $(18,15)$. The inverse variable is $U=10$. The replay checks each elliptic equation, both fifth-coordinate lifts, and the product of all factors against the product gate.

The independent line enumeration uses the marked cubic in [Paper B, Edge maps](../../../papers/sym5-fano-selmer/sections/02-fano-cycles.tex). It first enumerates the cubic points with $(a,b)=(1,0)$ and $(0,1)$, then tests the joined line at $(a,b)=(1,1)$ and $(1,-1)$. Four distinct binary projective points suffice to test identically zero restriction of a cubic. This exhausts the rational graph lines in the named chart for each marking. The search found 300 lines for $s$ and 276 for $27/s$. After testing factors that depend only on the corresponding source, it kept 100 and 20 lines. The paired search stops at the first solution in the deterministic enumeration order. Native Ergodis' [line algebra replay](line-algebra.md) independently checks the graph charts and smooth hyperplane sections at this prime.

Run `python3 notes/C1339/mixed-sum/witness.py --check` from the repository root. The script uses the standard library and evaluates the stored circuit using modular arithmetic, independent of its characteristic-zero generator. The finite witness verifies the modular chart specialization, including its full localization, fifth-point lifts, and a specific pair of source lines.
