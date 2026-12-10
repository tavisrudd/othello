"""C1417: kappa >= 6 locus of the block pencil of one hexagon partition (H3a on the hexagon family).

PENCIL VERSION (gen_hex_pencil.py): kappa depends only on mu_b = w_b^2 (block values of w^2, apex
block 1), and N(mu) is linear in mu. The determinantal locus {rank N(mu) <= 6} in the 5-dim mu-space
is computed alone (no ground equations), then compared with the hexagon space separately.

Original description follows.

Input: one witness point of a hexagon component (label 6 in hc/w_5_3.txt). Its z^2 level sets give
the 6-block partition (5,5,5,5,5+apex,1); z_x = s_x c_{b(x)} with a sign vector s read off the
point. Unknowns: c_b, d_b = 1/c_b for the 5 blocks without the apex (apex block value 1).
Ground equations: every nonsquare line sums to 1 for z and for 1/z (z, 1/z in W with z_0 = 1).
Kernel: kappa + 1 = dim { u in W : w^2 u in W }, w = 1/z. Parametrise u_P = Mb v (v in C^13,
Mb a basis of constants + square ridges); the condition is the 15 x 13 matrix
N[l, :] = sum_{x in l} w_x^2 Mb[x, :] - u_0-row, linear in the d_b^2. rank N <= 6 iff kappa >= 6;
NCOMP seeded 7 x 7 compressions det(A N B) give a superset, which is decomposed (minAssGTZ) and
every component is then rank-checked at a point (separate step). Determinants are taken in Singular.
Usage: python3 -B gen_hex_pencil.py WITNESS_LINE_FILE CHAR NCOMP SEED > hex_k6_CHAR.sing
"""
import os
import random
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "C1404"))
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402
import c1404_exact26 as E  # noqa: E402

wfile, CHAR, NCOMP, SEED = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
P = 5
pts = E.PTS
toks = open(wfile).read().split()[1:]
v = np.array([complex(*map(float, t.split(','))) for t in toks])
a = v[:12]
Mr = np.zeros((25, 12))
for d, (u, w) in enumerate([(1, 0), (0, 1), (1, 1)]):
    for k, (i, j) in enumerate(pts):
        t = (u * i + w * j) % P
        for m in range(1, P):
            Mr[k, d * 4 + m - 1] = (t == m) - (t == 0)
z = 1 / 5 + Mr @ a
z2 = z ** 2
blocks, reps = [], []
for k in range(25):
    for bi, r in enumerate(reps):
        if abs(z2[k] - r) < 1e-6:
            blocks[bi].append(k)
            break
    else:
        reps.append(z2[k]); blocks.append([k])
assert len(blocks) == 6, len(blocks)
apexb = [bi for bi, r in enumerate(reps) if abs(r - 1) < 1e-6]
assert len(apexb) == 1
apexb = apexb[0]
free = [bi for bi in range(6) if bi != apexb]
rep_val = {bi: (1.0 if bi == apexb else z[blocks[bi][0]]) for bi in range(6)}
sgn = [0] * 25
bof = [0] * 25
for bi, bl in enumerate(blocks):
    for k in bl:
        r = z[k] / rep_val[bi]
        assert abs(abs(r.real) - 1) < 1e-6 and abs(r.imag) < 1e-6
        sgn[k] = int(round(r.real)); bof[k] = bi
cs = sp.symbols('c1:6'); ds = sp.symbols('d1:6')
cv = {apexb: sp.Integer(1)}; dv = {apexb: sp.Integer(1)}
for n, bi in enumerate(free):
    cv[bi] = cs[n]; dv[bi] = ds[n]
Zs = [sgn[k] * cv[bof[k]] for k in range(25)]
Ws = [sgn[k] * dv[bof[k]] for k in range(25)]
eqs = [sp.expand(sum(Zs[x] for x in l) - 1) for l in E.NSLINES]
eqs += [sp.expand(sum(Ws[x] for x in l) - 1) for l in E.NSLINES]
eqs += [cs[n] * ds[n] - 1 for n in range(5)]
# basis of the point part of W: constants and square ridges; u_0 = (sum of u over a nonsquare line)
mus = sp.symbols('m1:6')
MU = {apexb: sp.Integer(1)}
for n, bi in enumerate(free):
    MU[bi] = mus[n]
Mb = [[sp.Integer(1)] * 25] + [list(map(sp.Integer, r)) for r in E.B12]
Mb = sp.Matrix(Mb).T                                  # 25 x 13
u0row = sp.Matrix([[sum(Mb[x, c] for x in E.NSLINES[0]) for c in range(13)]])
rows = []
for l in E.NSLINES:
    rows.append([sp.expand(sum(MU[bof[x]] * Mb[x, c] for x in l) - u0row[0, c]) for c in range(13)])
N = sp.Matrix(rows)
assert all(sp.Poly(e, *mus).total_degree() <= 1 for e in N)                                   # 15 x 13
rnd = random.Random(SEED)
comps = []
for _ in range(NCOMP):
    A = [[rnd.randint(-5, 5) for _ in range(15)] for _ in range(7)]
    B = [[rnd.randint(-5, 5) for _ in range(7)] for _ in range(13)]
    comps.append((A, B))
gens = list(mus)
fmt = lambda p: str(p).replace('**', '^')
prog = f"ring r={CHAR},({','.join(map(str, gens))}),dp;\noption(redSB);\nLIB \"primdec.lib\";\n"
prog += "matrix N[15][13]=" + ",".join(fmt(N[i, j]) for i in range(15) for j in range(13)) + ";\n"
prog += "ideal K;\n"
for (A, B) in comps:
    prog += "matrix A[7][15]=" + ",".join(str(x) for r in A for x in r) + ";\n"
    prog += "matrix B[13][7]=" + ",".join(str(x) for r in B for x in r) + ";\n"
    prog += "K=K,det(A*N*B);\n"
prog += "K=std(K); \"K6_DIM\"; dim(K); \"K6_MULT\"; mult(K);\n"
prog += "list L=minAssGTZ(K); \"NCOMP\"; size(L); int i; for(i=1;i<=size(L);i++){\"COMP\"; i; dim(std(L[i])); L[i];}\nquit;\n"
sys.stdout.write(prog)
sys.stderr.write(f"blocks {[len(b) for b in blocks]} apex block {apexb}\n")
