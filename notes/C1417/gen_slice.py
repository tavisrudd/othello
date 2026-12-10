"""C1417 attack 2: sliced degree of the complexified ground locus X_C, msolve input.

Paley order p^2 + 1 in the AG(2,p) model: square directions are the ridge forms SQ[p], nonsquare
directions the rest. Gauge z_0 = 1: z = 1/p + ridge(a), w = 1/p + ridge(b), where ridge means a sum
of zero-sum functions of the forms in SQ[p]. Then every nonsquare line of z and of w sums to 1, so
z, w in W, and X_C = { z_x w_x = 1 at all p^2 points } (w = 1/z). The DIM generic affine
hyperplanes in the a-coordinates (seeded integers) cut the DIM-dimensional part to finitely many
points; their number is the degree of that part (w is determined by z).

Validation: p = 3 (order 10), DIM = 1: X_C is the 15 pencils of C1404 Prop. 6.1, so 15 points.
Usage: python3 -B gen_slice.py P DIM SEED CHAR > slice_P_DIM_SEED.ms
"""
import random
import sys
import sympy as sp

P, DIM, SEED, CHAR = map(int, sys.argv[1:5])
SQ = {3: [(1, 0), (0, 1)], 5: [(1, 0), (0, 1), (1, 1)]}[P]
pts = [(i, j) for i in range(P) for j in range(P)]


def ridge(prefix):
    vs, expr = [], [sp.Integer(0)] * len(pts)
    for d, (u, v) in enumerate(SQ):
        xs = sp.symbols(f'{prefix}{d}_1:{P}')
        vs += list(xs)
        vals = [-sum(xs)] + list(xs)          # zero-sum function of the form u*i + v*j
        for k, (i, j) in enumerate(pts):
            expr[k] += vals[(u * i + v * j) % P]
    return vs, expr


av, ra = ridge('a')
bv, rb = ridge('b')
Z = [sp.Rational(1, P) + r for r in ra]
Wv = [sp.Rational(1, P) + r for r in rb]
eqs = [sp.expand(P * P * (Z[k] * Wv[k] - 1)) for k in range(len(pts))]
rnd = random.Random(SEED)
for _ in range(DIM):
    eqs.append(sum(rnd.randint(-50, 50) * a for a in av) - rnd.randint(-50, 50))
vs = av + bv
print(",".join(map(str, vs)))
print(CHAR)
print(",\n".join(str(e).replace("**", "^") for e in eqs))
