"""C1404 residual26: quadrics vanishing on the residual vertex-cone component R, by interpolation.
Sample real points of R (cone points with > 6 distinct theta values; seeded), refine them to 80 digits by
min-norm Newton on the 15 cone quadrics, evaluate the 78 quadratic monomials, take the numerical nullspace,
bring it to reduced row echelon form and reconstruct rationals.  Output quadrics_Q.json (candidate;
verified exactly in characteristic 0 by verify_Q.sing)."""
import sys, json, itertools as it
import numpy as np, mpmath as mp
from fractions import Fraction
sys.path.insert(0, '.')
src = open('realise.py').read().replace('\nmain()\n', '\n'); ns = {}; exec(compile(src, 'realise.py', 'exec'), ns)
mp.mp.dps = 80
B, SIG, LINES = ns['B'], ns['SIG'], ns['LINES']
Bq = [[int(round(v)) for v in row] for row in B]
def qv(c):
    L = [mp.fsum(Bq[x][k] * c[k] for k in range(12)) for x in range(25)]
    return [mp.fsum(int(SIG[x]) * L[x] ** 2 for x in l) for l in LINES]
def jac(c):
    L = [mp.fsum(Bq[x][k] * c[k] for k in range(12)) for x in range(25)]
    return mp.matrix([[mp.fsum(2 * int(SIG[x]) * L[x] * Bq[x][k] for x in l) for k in range(12)] for l in LINES])
IND = None
def refine(c):
    if True:   # 9 quadrics with independent gradients at this point (R has codimension 9; same germ as R)
        Jf = np.array([[float(v) for v in row] for row in jac(mp.matrix([mp.mpf(float(v)) for v in c])).tolist()])
        IND = []
        for i in range(15):
            if np.linalg.matrix_rank(Jf[IND + [i]], tol=1e-6 * np.linalg.norm(Jf)) > len(IND): IND.append(i)
        if len(IND) != 9: return None   # skip non-generic points (kernel != 3)
    c = mp.matrix([mp.mpf(float(v)) for v in c])
    for _ in range(12):
        fa = qv(c); f = mp.matrix([fa[i] for i in IND]); Ja = jac(c); Jm = mp.matrix([[Ja[i, k] for k in range(12)] for i in IND])
        c = c - Jm.T * mp.lu_solve(Jm * Jm.T, f)
    assert max(abs(v) for v in qv(c)) < mp.mpf(10) ** -70
    return [c[k] for k in range(12)]
rng = np.random.default_rng(31337); pts = []
while len(pts) < 120:
    c = ns['cone_point'](rng)
    if ns['ndistinct'](c) > 6:
        q = refine(c)
        if q is not None: pts.append(q)
mons = list(it.combinations_with_replacement(range(12), 2))
M = mp.matrix([[p[i] * p[j] for (i, j) in mons] for p in pts])
U, S, V = mp.svd_r(M)
sv = [S[k] for k in range(len(mons))]
null = [k for k in range(len(mons)) if sv[k] < mp.mpf(10) ** -50]
print('singular values around the gap:', [mp.nstr(sv[k], 3) for k in range(38, 46)], 'null dim', len(null))
N = mp.matrix([[V[k, j] for j in range(len(mons))] for k in null])   # rows span the quadric space
# reduced row echelon form
R = [[N[i, j] for j in range(len(mons))] for i in range(N.rows)]; piv = []; r = 0
for col in range(len(mons)):
    p = max(range(r, len(R)), key=lambda i: abs(R[i][col]), default=None)
    if p is None or abs(R[p][col]) < mp.mpf(10) ** -40: continue
    R[r], R[p] = R[p], R[r]; R[r] = [v / R[r][col] for v in R[r]]
    for i in range(len(R)):
        if i != r and abs(R[i][col]) > 0: R[i] = [a - R[i][col] * b for a, b in zip(R[i], R[r])]
    piv.append(col); r += 1
    if r == len(R): break
rat = [[Fraction(mp.nstr(v, 60)).limit_denominator(10 ** 12) for v in row] for row in R]
err = max(abs(mp.mpf(q.numerator) / q.denominator - v) for row, rrow in zip(rat, R) for q, v in zip(row, rrow))
dens = sorted({q.denominator for row in rat for q in row})
print('rank', r, 'max reconstruction error', mp.nstr(err, 3), 'denominators', dens[:10], 'max', dens[-1])
X = ['a1', 'a2', 'a3', 'a4', 'b1', 'b2', 'b3', 'b4', 'c1', 'c2', 'c3', 'c4']
polys = []
for row in rat:
    terms = [f"({q.numerator}/{q.denominator})*{X[i]}*{X[j]}" for q, (i, j) in zip(row, mons) if q != 0]
    polys.append('+'.join(terms))
json.dump({'quadrics': polys, 'reconstruction_error': mp.nstr(err, 3), 'max_denominator': dens[-1]}, open('quadrics_Q.json', 'w'), indent=1)
