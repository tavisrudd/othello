"""C1417: bilinear form of the complexified order-26 ground locus X_C (gauge z_0 = 1).

z = 1/5 + ridge(a), w = 1/5 + ridge(b) on the 25 points (ridge functions along the square
directions i, j, i+j; 12 parameters each). Every nonsquare line of z and of w then sums to 1
automatically, so z in W and w in W. X_C = { z_x w_x = 1 for all 25 points } (w = 1/z = conj z on
the torus). 25 bilinear equations in 24 variables; no saturation needed.

Usage (from notes/C1417/): python3 -B gen_ground_bilinear.py CHAR  ->  groundbl_CHAR.sing
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "C1404"))
import sympy as sp  # noqa: E402
import c1404_exact26 as E  # noqa: E402

char = sys.argv[1]
A = sp.symbols('a1:13')
B = sp.symbols('b1:13')
Z = [sp.Rational(1, 5) + sum(A[k] * E.B12[k][x] for k in range(12)) for x in range(25)]
Wv = [sp.Rational(1, 5) + sum(B[k] * E.B12[k][x] for k in range(12)) for x in range(25)]
polys = [sp.expand(25 * (Z[x] * Wv[x] - 1)) for x in range(25)]
names = list(map(str, A + B))
prog = f"ring r={char},({','.join(names)}),dp;\noption(redSB);\n"
prog += "ideal I=" + ",".join(E._sing_poly(p) for p in polys) + ";\n"
prog += "int t0=timer; ideal J=slimgb(I); \"GB\"; timer-t0;\n"
prog += "J=std(J); \"DIM\"; dim(J); \"MULT\"; mult(J); \"NGENS\"; size(J);\n"
prog += f"write(\":w groundbl_{char}_std.txt\", string(J));\nquit;\n"
open(f'groundbl_{char}.sing', 'w').write(prog)
print("wrote", f'groundbl_{char}.sing')
