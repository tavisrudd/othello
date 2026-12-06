# Rational specialization arithmetic

Run `bash verification/family-transfer/replay.sh` from the paper root. Python 3 with its standard library and coreutils suffice. The checker and certificate are unchanged from the published arithmetic bundle. No root-number or analytic calculations are included.

For u=3/2 it checks z=261, w=81/29, c=1/58, the change of scale 96 to y²=x³−3024x−26136, counts at 7,11,167,223 and both signed markings at the graph primes. At 11 the trace is zero and det(1−F|Sym⁵E[7](−2))=6 modulo seven.

It also checks the transferred seed example u=78/25: counts 9,18,21,105 at 7,11,23,97; imported graph rows (0,−1),(3,0), determinant 3; good-prime determinant 4 at 11. Imported graph measurements are inputs, not re-enumerated here. The independent u=3/2 graph measurements have their full portable replay in ../family-graphs/.
