"""C1404 residual26: vertex stabiliser (order 120) -> isomorphism type and 12x12 action on ridge coordinates.
Writes group_action.json: per conjugacy-class representative, the integer/rational 12x12 matrix, element order.
Convention: theta26 = (0, SIG*L); g acts by theta'(pi(x)) = theta(x); gauge by subtracting theta'(apex); L' = SIG*theta'[1:].
Validated by checking that every vertex-cone quadric maps into the span of the 15 quadrics."""
import sys, json, itertools as it
from collections import Counter
sys.path.insert(0, '/home/tavis/src/othello/notes/C1404')
import c1404_exact26 as E
import sympy as sp
C = E.model_C(); s0 = [1] + E.SIG; N = 26
A = [[1 if a != b and s0[a]*C[a][b]*s0[b] == -1 else 0 for b in range(N)] for a in range(N)]
auts = []
def ext(m):
    if len(m) == N: auts.append(tuple(m[i] for i in range(N))); return
    a = len(m)
    for b in range(N):
        if b not in m.values() and all(A[a][x] == A[b][m[x]] for x in m):
            m[a] = b; ext(m); del m[a]
ext({})
assert len(auts) == 120
def mul(p, q): return tuple(p[q[i]] for i in range(N))
idt = tuple(range(N))
def order(p):
    k, q = 1, p
    while q != idt: q = mul(p, q); k += 1
    return k
inv = {p: next(q for q in auts if mul(p, q) == idt) for p in auts}
classes, seen = [], set()
for p in auts:
    if p in seen: continue
    cl = {mul(mul(g, p), inv[g]) for g in auts}; seen |= cl; classes.append(sorted(cl))
ords = Counter(order(p) for p in auts)
center = [p for p in auts if all(mul(p, g) == mul(g, p) for g in auts)]
print('element orders', sorted(ords.items()), 'classes', [(len(c), order(c[0])) for c in classes], 'center', len(center))
Bm = sp.Matrix(E.B12).T  # 25 x 12
X = sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
def act(p):
    cols = []
    for k in range(12):
        L = list(Bm[:, k]); th = [0] + [E.SIG[x]*L[x] for x in range(25)]
        th2 = [0]*N
        for x in range(N): th2[p[x]] = th[x]
        th2 = [t - th2[0] for t in th2]
        L2 = [E.SIG[x]*th2[x+1] for x in range(25)]
        c, params = Bm.gauss_jordan_solve(sp.Matrix(L2))
        assert not params.free_symbols if hasattr(params, 'free_symbols') else True
        cols.append(c)
    return sp.Matrix.hstack(*cols)
Lx = [sum(X[k]*E.B12[k][x] for k in range(12)) for x in range(25)]
quads = [sp.Poly(sp.expand(sum(E.SIG[x]*Lx[x]**2 for x in l)), *X) for l in E.NSLINES]
mons = sorted({m for q in quads for m in q.monoms()} | {m for m in it.combinations_with_replacement(range(12), 2) and []})
def qvec(q, ms): return [q.coeff_monomial(m) for m in ms]
out = []
for cl in classes:
    p = cl[0]; M = act(p)
    Y = list(M * sp.Matrix(X))
    img = [sp.Poly(sp.expand(q.as_expr().subs(dict(zip(X, Y)), simultaneous=True)), *X) for q in quads]
    ms = sorted({m for q in quads + img for m in q.monoms()})
    r0 = E.rank([qvec(q, ms) for q in quads]); r1 = E.rank([qvec(q, ms) for q in quads + img])
    assert r0 == r1, 'action does not preserve the cone ideal'
    out.append({'class_size': len(cl), 'order': order(p), 'perm': list(p),
                'matrix': [[str(v) for v in row] for row in M.tolist()], 'trace': str(M.trace())})
json.dump({'element_orders': sorted(ords.items()), 'center_size': len(center), 'classes': out},
          open('group_action.json', 'w'), indent=1)
print('ok; traces', [(c['order'], c['class_size'], c['trace']) for c in out])
