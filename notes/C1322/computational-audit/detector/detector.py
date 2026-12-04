"""Independent recomputation of Lemma lem:detector (sections/03-independence.tex, eq. (system)).
Fresh code from the manuscript definitions only; pure Python, arithmetic in F_7.
Usage: python3 detector.py > detector.out"""
from itertools import combinations, permutations
P = 7
inv = lambda a: pow(a % P, P - 2, P)

# ---- linear algebra over F_7 ------------------------------------------------------------
def rref(rows, ncols):
    rows = [[x % P for x in r] for r in rows]; piv = []; r0 = 0
    for c in range(ncols):
        k = next((i for i in range(r0, len(rows)) if rows[i][c]), None)
        if k is None: continue
        rows[r0], rows[k] = rows[k], rows[r0]
        f = inv(rows[r0][c]); rows[r0] = [x * f % P for x in rows[r0]]
        for i in range(len(rows)):
            if i != r0 and rows[i][c]:
                g = rows[i][c]; rows[i] = [(x - g * y) % P for x, y in zip(rows[i], rows[r0])]
        piv.append(c); r0 += 1
    return rows[:r0], piv
def nullspace(rows, ncols):          # right null space {v : rows v = 0}
    R, piv = rref(rows, ncols); free = [c for c in range(ncols) if c not in piv]; out = []
    for f in free:
        v = [0] * ncols; v[f] = 1
        for i, c in enumerate(piv): v[c] = -R[i][f] % P
        out.append(v)
    return out
def matinv(A):
    n = len(A); R, piv = rref([row + [int(i == j) for j in range(n)] for i, row in enumerate(A)], 2 * n)
    assert piv == list(range(n)), "singular"
    return [r[n:] for r in R]
def matmul(A, B):
    Bt = list(zip(*B)); return [[sum(a * b for a, b in zip(r, c)) % P for c in Bt] for r in A]

# ---- the group: closure of the four permutations of lem:detector (labels 0..5) -----------
gens = {"h2": (0,1,3,2,5,4), "h5": (0,2,4,1,5,3), "h5'": (0,4,5,2,3,1), "h3": (1,2,0,5,3,4)}
comp = lambda a, b: tuple(a[b[i]] for i in range(6))      # (a o b)(i) = a(b(i))
pinv = lambda a: tuple(sorted(range(6), key=lambda i: a[i]))
G = {tuple(range(6))}; frontier = list(G)
while frontier:
    new = []
    for g in frontier:
        for h in gens.values():
            k = comp(h, g)
            if k not in G: G.add(k); new.append(k)
    frontier = new
G = sorted(G)
def sign(p): return (-1) ** sum(1 for i in range(len(p)) for j in range(i) if p[j] > p[i])
order = lambda g: next(n for n in range(1, 61) if all(_pow(g, n)[i] == i for i in range(6)))
def _pow(g, n):
    r = tuple(range(6))
    for _ in range(n): r = comp(g, r)
    return r
print("group order", len(G), "all even", all(sign(g) == 1 for g in G),
      "orders of h2,h5,h5',h3:", [order(g) for g in gens.values()])

# ---- W, V = W_x + W_y, basis x_i, y_i <-> e_i - e_5 ------------------------------------------
def Wmat(g):    # matrix of g on W in basis e_i - e_5: column i = image of e_i - e_5
    M = [[0] * 5 for _ in range(5)]
    for i in range(5):
        for lab, s in ((g[i], 1), (g[5], -1)):
            if lab != 5: M[lab][i] = (M[lab][i] + s) % P
    return M
def Vmat(g, py=1):  # g on W_x, py*g on W_y
    A = Wmat(g); M = [[0] * 10 for _ in range(10)]
    for i in range(5):
        for j in range(5): M[i][j] = A[i][j]; M[5 + i][5 + j] = py * A[i][j] % P
    return M
omega = [[0] * 10 for _ in range(10)]
for i in range(5):
    for j in range(5):
        omega[i][5 + j] = (int(i == j) + 1) % P; omega[5 + j][i] = -(int(i == j) + 1) % P
pairs = list(combinations(range(10), 2))          # basis xi_alpha of Lambda^2 V
pidx = {p: k for k, p in enumerate(pairs)}
def L2(M):      # Lambda^2 of a 10x10 matrix, columns indexed by pairs
    out = [[0] * 45 for _ in range(45)]
    for c, (a, b) in enumerate(pairs):
        for r, (i, j) in enumerate(pairs):
            out[r][c] = (M[i][a] * M[j][b] - M[j][a] * M[i][b]) % P
    return out
I0 = [[(omega[a][b] * omega[c][d] - omega[a][c] * omega[b][d] + omega[a][d] * omega[b][c]) % P
       for (c, d) in pairs] for (a, b) in pairs]
I0inv = matinv(I0)
print("I_0 nondegenerate mod 7: True")

# ---- invariant forms on Lambda^3 W_x (x) Lambda^2 W_y ------------------------------------------
X3 = list(combinations(range(5), 3)); Y2 = list(combinations(range(5, 10), 2))
cells = [I + J for I in X3 for J in Y2]; cidx = {c: k for k, c in enumerate(cells)}
def wedge_coords(vecs):   # vecs: list of 5 sparse vectors {basis: coeff}; return {cell: coeff} on the (3,2) part
    out = {}
    def rec(k, chosen, coeff):
        if coeff == 0: return
        if k == 5:
            if len(set(chosen)) < 5: return
            s = sorted(chosen)
            if sum(1 for t in s if t < 5) != 3: return
            perm = [s.index(t) for t in chosen]
            out[tuple(s)] = (out.get(tuple(s), 0) + sign(perm) * coeff) % P
            return
        for b, cf in vecs[k].items(): rec(k + 1, chosen + [b], coeff * cf % P)
    rec(0, [], 1); return out
def act_cell_matrix(g):
    M = Vmat(g); cols = []
    for cell in cells:
        vecs = [{r: M[r][b] for r in range(10) if M[r][b]} for b in cell]
        cols.append(wedge_coords(vecs))
    return [[cols[c].get(cells[r], 0) for c in range(100)] for r in range(100)]
eqs = []
for g in gens.values():
    A = act_cell_matrix(g)                  # invariance: l(A v) = l(v)  <=>  (A^T - I) l = 0
    eqs += [[(A[r][c] - int(r == c)) % P for r in range(100)] for c in range(100)]
Lbasis = nullspace(eqs, 100)
print("dim L =", len(Lbasis))
def ell_on(wc): return [sum(l[cidx[c]] * v for c, v in wc.items()) % P for l in Lbasis]

# ---- the idempotent c and tau_g ----------------------------------------------------------------
fix = lambda h: sum(1 for i in range(6) if h[i] == i)
inv60 = inv(60)
c_h = {h: (int(h == tuple(range(6))) - (1 + 5 * (fix(h) - 1)) * inv60) % P for h in G}
Cmat = [[0] * 45 for _ in range(45)]
for h in G:
    Lh = L2(Vmat(h))
    for r in range(45):
        for cc in range(45): Cmat[r][cc] = (Cmat[r][cc] + c_h[h] * Lh[r][cc]) % P
# trilinear data Q[i][alpha][gamma] = l(x_i ^ xi_alpha ^ xi_gamma), a vector over the basis of L
Q = [[[None] * 45 for _ in range(45)] for _ in range(5)]
for i in range(5):
    for a, (p1, p2) in enumerate(pairs):
        for g_, (q1, q2) in enumerate(pairs):
            vecs = [{i: 1}, {p1: 1}, {p2: 1}, {q1: 1}, {q2: 1}]
            Q[i][a][g_] = ell_on(wedge_coords(vecs))
Dvec = [0] * len(Lbasis)
for I in X3:
    J = tuple(t for t in range(5) if t not in I)
    s = sign(list(I) + list(J))
    vecs = [{t: 1} for t in I] + [{5 + t: 1} for t in J]
    v = ell_on(wedge_coords(vecs)); Dvec = [(x + s * y) % P for x, y in zip(Dvec, v)]
print("D on basis of L:", Dvec)

# ---- raw-logarithm shapes and the detector rows ------------------------------------------------
reps = {"1": tuple(range(6)), **gens}
shape = {"1": [0] * 5, "h2": [(1, 0), (1, 0), (2, 0), (2, 0), None], "h5": [(3, 0), None, None, None, None],
         "h5'": [(4, 0), None, None, None, None], "h3": [(5, 0)] * 3 + [None, None]}
def shape_vec(name):   # value at e_j - e_5 as a vector of coefficients in r1..r5; label 5 -> 0
    out = []
    for j in range(6):
        v = [0] * 5
        if j < 5 and name != "1" and shape[name][j] is not None: v[shape[name][j][0] - 1] = 1
        out.append(v)
    return out
conj_of = {}
for name, R in reps.items():
    for g in G:
        k = comp(comp(g, R), pinv(g))
        conj_of.setdefault(k, (name, g))
assert len(conj_of) == 60
def phi(k, i):        # log sigma_{k,i} as a coefficient vector in r: phi_R(e_{g^-1 i} - e_{g^-1 5})
    name, g = conj_of[k]; s = shape_vec(name); gi = pinv(g)
    return [(a - b) % P for a, b in zip(s[gi[i]], s[gi[5]])]
# centralizer invariance of the shapes
ok = True
for name, R in reps.items():
    s = shape_vec(name)
    for g in G:
        if comp(g, R) == comp(R, g):
            gi = pinv(g)
            for i in range(5):
                if [(a - b) % P for a, b in zip(s[gi[i]], s[gi[5]])] != s[i]: ok = False
print("shapes invariant under centralizers:", ok)
for pm in (2, 6):
    mrows = []; brows = []
    for g in G:
        T = matmul(L2(Vmat(pinv(g), pm)), Cmat)            # tau_g o c
        N = matmul(I0inv, [list(r) for r in zip(*T)])      # N = I0^{-1} T^T
        for i in range(5):
            m = [0] * len(Lbasis)
            for a in range(45):
                for g_ in range(45):
                    if N[a][g_]:
                        m = [(x + N[a][g_] * y) % P for x, y in zip(m, Q[i][a][g_])]
            mrows.append(m)
            b = [0] * 5
            for h in G:
                if c_h[h]: b = [(x + c_h[h] * y) % P for x, y in zip(b, phi(comp(h, g), i))]
            brows.append(b)
    span = rref(mrows, len(Lbasis))[1]
    target = [((pm - 1) ** 2 * inv(10) * d) % P for d in Dvec]
    # solve sum kappa_k m_k = target: unknowns kappa (300), equations dim L
    A = [[mrows[k][e] for k in range(len(mrows))] + [target[e]] for e in range(len(Lbasis))]
    R, piv = rref(A, len(mrows) + 1)
    solvable = len(mrows) not in piv
    kappa = [0] * len(mrows)
    for i, c in enumerate(piv): kappa[c] = R[i][-1]
    hp = [8 * sum(kappa[k] * brows[k][j] for k in range(len(mrows))) % P for j in range(5)]
    # ambiguity: forms r -> 8 sum kappa b for kappa in the kernel of kappa -> sum kappa m
    ker = nullspace([[mrows[k][e] for k in range(len(mrows))] for e in range(len(Lbasis))], len(mrows))
    amb = rref([[8 * sum(v[k] * brows[k][j] for k in range(len(mrows))) % P for j in range(5)] for v in ker], 5)[0]
    print(f"p = {pm} mod 7: dim span m = {len(span)}, target in span: {solvable}, h_p = {hp}, ambiguity (rref) = {amb}")
# ---- Table tab:raw: relation and last column with the recomputed rows -------------------------
raw = [(23, (3,4,5,4,4), 0), (23, (1,4,3,2,4), 0), (23, (3,3,5,5,6), 4), (23, (0,3,2,2,6), 4),
       (97, (0,0,5,4,1), 5), (97, (0,0,3,2,1), 5), (97, (0,0,5,1,2), 0), (97, (0,0,6,2,2), 0),
       (653, (6,0,0,5,6), 1), (653, (1,0,2,0,6), 1), (653, (6,0,1,4,5), 2), (653, (1,0,3,6,5), 2)]
rows = {2: [4, 2, 6, 4, 1], 6: [0, 2, 2, 5, 3]}
paper = {2: [5, 5, 2, 0, 1], 6: [0, 2, 2, 5, 3]}
for p, r, last in raw:
    pm = p % 7
    rel = (r[0] + 3 * r[1] + 3 * r[2] + 3 * r[3]) % P if pm == 2 else None
    print(p, r, "relation", rel, "8 h.r (recomputed h)", 8 * sum(a * b for a, b in zip(rows[pm], r)) % P,
          "(paper h)", 8 * sum(a * b for a, b in zip(paper[pm], r)) % P, "table", last)
