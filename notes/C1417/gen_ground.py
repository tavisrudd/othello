"""C1417: Singular program for the complexified order-26 ground locus X_C (gauge z_0 = 1).

Line-sum form (derived in the C1417 report): with z = 1/5 + (ridge function along the square
directions i, j, i+j) on the 25 points of AG(2,5), every nonsquare line already sums to 1 = z_0,
so z in W is built in. The remaining condition 1/z in W says every nonsquare line l also has
sum_{x in l} 1/z_x = 1, i.e. e_4(z_l) - e_5(z_l) = 0 (elementary symmetric polynomials).
That gives 15 quintics in the 12 ridge parameters. Components with some z_x = 0 are removed by
saturating successively by the 25 linear forms z_x.

Usage (from notes/C1417/): python3 -B gen_ground.py CHAR  ->  ground_CHAR.sing
Run: nix shell nixpkgs#singular --command Singular -q ground_CHAR.sing > ground_CHAR.out
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "C1404"))
import sympy as sp  # noqa: E402
import c1404_exact26 as E  # noqa: E402

char = sys.argv[1]
X = sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
Z = [sp.Rational(1, 5) + sum(X[k] * E.B12[k][x] for k in range(12)) for x in range(25)]
for line in E.NSLINES:                      # sanity: line sums are identically 1
    assert sp.expand(sum(Z[x] for x in line)) == 1
polys = []
for line in E.NSLINES:
    zs = [Z[x] for x in line]
    e5 = sp.prod(zs)
    e4 = sum(sp.prod(zs[:k] + zs[k + 1:]) for k in range(5))
    polys.append(sp.expand(e4 - e5))


def sing(p):
    return E._sing_poly(sp.expand(p * 5))   # scale by 5: integral linear forms


prog = f"ring r={char},({','.join(map(str, X))}),dp;\noption(redSB);\nLIB \"elim.lib\";\n"
prog += "ideal I=" + ",".join(E._sing_poly(sp.expand(p * 5**5)) for p in polys) + ";\n"
prog += "int t0=timer; ideal J=I; def S;\n"
for x in range(25):
    prog += (f"S=sat(J,ideal({sing(Z[x])})); if(typeof(S)==\"list\"){{J=S[1];}}else{{J=S;}} "
             f"\"STEP {x}\"; timer-t0;\n")
prog += "J=std(J); \"DIM\"; dim(J); \"MULT\"; mult(J); \"NGENS\"; size(J);\n"
prog += "int k; intvec dg; for(k=1;k<=size(J);k++){dg[k]=deg(J[k]);} \"GENDEGS\"; dg;\n"
prog += f"write(\":w ground_{char}_std.txt\", string(J));\nquit;\n"
open(f'ground_{char}.sing', 'w').write(prog)
print("wrote", f'ground_{char}.sing', "polys", len(polys))
