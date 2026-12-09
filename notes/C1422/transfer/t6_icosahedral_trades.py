"""C1422 transfer test T6 (exact; sympy): strength-two signed trades carried by the six axes and the
ten Segre nodes, and the pencil members they give as transversal logical cubics under the
trade-to-code dictionary of clebsch-cubic-phase (general clause, S = <1>: weights w with
w perpendicular to L o L, L = evaluations of affine functions)."""
import itertools, os, sys, sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I drops the script directory
from pencil import S, s_c, TRIPLES
u = sp.symbols('u0:5'); x = list(u) + [-sum(u)]           # logical variable on the sum-zero module
s, c = map(sp.expand, s_c(x))
# points as linear forms on the sum-zero module: axes +-x_w (12 points), nodes +-(x_i+x_j+x_k) (20 points)
axes = [(x[w], +1) for w in range(6)] + [(-x[w], -1) for w in range(6)]
nodes = [(x[i] + x[j] + x[k], sg) for i, j, k, sg in TRIPLES]
print("triples T and complements have opposite triangle sign:",
      all(sg == -next(s2 for a, b, d, s2 in TRIPLES if {a, b, d} == set(range(6)) - {i, j, k}) for i, j, k, sg in TRIPLES))
print("node forms of complementary triples are opposite on the sum-zero module:",
      all(sp.expand((x[i]+x[j]+x[k]) + sum(x[m] for m in range(6) if m not in (i, j, k))) == 0 for i, j, k, _ in TRIPLES))
for name, pts in (("axes (12 points)", axes), ("nodes (20 points)", nodes)):
    m0 = sum(e for _, e in pts); m1 = sp.expand(sum(e * l for l, e in pts)); m2 = sp.expand(sum(e * l**2 for l, e in pts))
    m3 = sp.expand(sum(e * l**3 for l, e in pts))
    a, b = sp.symbols('a b')
    sol = sp.solve(sp.Poly(m3 - a * s - b * c, *u).coeffs(), [a, b], dict=True)
    print(f"{name}: moments 0,1,2 = {m0}, {m1}, {m2}; third moment = a*s + b*c with {sol}")
# code parameters over F_p: L = span(1, five coordinates) on the 32 points
def rank_mod(M, p):
    M = [r[:] for r in M]; rk = 0
    for col in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][col] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; iv = pow(M[rk][col], -1, p); M[rk] = [v * iv % p for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] % p: f = M[i][col]; M[i] = [(vi - f * vr) % p for vi, vr in zip(M[i], M[rk])]
        rk += 1
    return rk
for p in (7, 11, 13):
    for name, pts in (("axes", axes), ("nodes", nodes), ("axes+nodes", axes + nodes)):
        cols = [[1] + [int(sp.Poly(l, *u).coeff_monomial(v)) % p for v in u] for l, _ in pts]
        distinct = len({tuple(cl) for cl in cols}) == len(cols)
        L = [list(r) for r in zip(*cols)]                   # 6 x n generator of L
        dimL = rank_mod(L, p)
        # X-distance: min weight of L minus S (nonconstant affine functions): n - max zeros
        best = len(cols)
        for coef in itertools.product(range(p), repeat=6):
            if not any(coef[1:]): continue
            w = sum(1 for cl in cols if sum(a * b for a, b in zip(coef, cl)) % p)
            best = min(best, w)
        print(f"p={p} {name}: n={len(cols)}, dim L={dimL}, k={dimL - 1}, points distinct: {distinct} (so d_Z=2), min weight of L minus <1>: {best}")
print("chordal members are 5 s +- 3 sqrt5 c; Fermat s +- sqrt(-3) c; any [a:b] is reached by weights (lam, mu) on (axes, nodes)")
