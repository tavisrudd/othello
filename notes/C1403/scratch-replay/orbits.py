"""Own computation for the C1403 novelty audit (scratch, not a repo artifact).

For p in {5, 7}: load the apex-normalised binary +l states of the Paley conference matrix
(negative sets from notes/C1404/c1404_binary_p{p}.json, read-only), enumerate PSigmaL(2,p^2)
acting on F_{p^2} u {inf} with the induced switching, and report
  - orbits of the full group on the states, stabilizer orders, vertex-transitivity of stabilizers;
  - for each orbit representative: SRG parameters of the switched graph;
  - equitable-partition quotient of N inside the Paley graph P(p^2).
Usage: python3 orbits.py <repo>/notes/C1404 p
"""
import sys, json, itertools
import numpy as np

src, p = sys.argv[1], int(sys.argv[2])
sys.path.insert(0, src)
from c1404_lib import field, paley  # noqa: E402

d = json.load(open(f"{src}/c1404_binary_p{p}.json"))
nr = d["nr"]
els, sq, mul = field(p, nr)
q = p * p
n = q + 1
l = p
idx = {x: i for i, x in enumerate(els)}
C = paley(p, nr)
INF = "inf"

def add(x, y): return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)
def neg(x): return ((-x[0]) % p, (-x[1]) % p)
def inv(x):
    for y in els:
        if mul(x, y) == (1, 0):
            return y
INV = {x: inv(x) for x in els if x != (0, 0)}
def frob(x): return (x[0], (-x[1]) % p)  # x -> x^p

def coord(pt): return 0 if pt == INF else 1 + idx[pt]
pts = [INF] + els

def mobius(a, b, c, dd, fr):
    def f(x):
        if fr and x != INF:
            x = frob(x)
        if x == INF:
            return INF if c == (0, 0) else mul(a, INV[c])
        num = add(mul(a, x), b)
        den = add(mul(c, x), dd)
        if den == (0, 0):
            return INF
        return mul(num, INV[den])
    return tuple(coord(f(x)) for x in pts)

# PSL(2,q) elements: matrices with det 1 modulo +-1; times Frobenius.
group = set()
for a, b, c in itertools.product(els, els, els):
    # solve a*dd - b*c = 1 for dd when a != 0
    if a != (0, 0):
        dd = mul(add((1, 0), mul(b, c)), INV[a])
    else:
        if b == (0, 0) or c == (0, 0) or mul(b, c) != neg((1, 0)):
            continue
        for dd in els:
            for fr in (False, True):
                group.add(mobius(a, b, c, dd, fr))
        continue
    for fr in (False, True):
        group.add(mobius(a, b, c, dd, fr))
group = list(group)
print("group order", len(group))

def eps_of(pi):
    pi = np.array(pi)
    e = np.ones(n, dtype=np.int64)
    e[1:] = C[pi[0], pi[1:]] * C[0, 1:]
    return pi, e

def check_aut(pi, e):
    M = C[np.ix_(pi, pi)]
    return (M == np.outer(e, e) * C).all()

states = []
for N in d["negative_sets"]:
    z = np.ones(n, dtype=np.int64)
    z[[1 + i for i in N]] = -1
    assert (C @ z == l * z).all()
    states.append(z)
key = {tuple(z): i for i, z in enumerate(states)}
S = np.array(states)

def act(pi, e, Z):
    W = e[None, :] * Z[:, pi]
    W = W * W[:, :1]
    return W

# Verify every group element is a switching automorphism on a sample, and compute orbits.
rng = np.random.default_rng(1)
for k in rng.choice(len(group), 200, replace=False):
    pi, e = eps_of(group[k])
    assert check_aut(pi, e)
parent = list(range(len(states)))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
# generators: x+1, x*g (g primitive => g^2 generates squares; use g^2), -1/x, Frobenius
def order(x):
    y, k = x, 1
    while y != (1, 0):
        y, k = mul(y, x), k + 1
    return k
g = next(x for x in els if x != (0, 0) and order(x) == q - 1)
g2 = mul(g, g)
gens = [mobius((1, 0), (1, 0), (0, 0), (1, 0), False),
        mobius(g, (0, 0), (0, 0), INV[g], False),  # x -> g^2 x  (matrix diag(g, g^-1))
        mobius((0, 0), neg((1, 0)), (1, 0), (0, 0), False),
        mobius((1, 0), (0, 0), (0, 0), (1, 0), True)]
for g_ in gens:
    pi, e = eps_of(g_)
    W = act(pi, e, S)
    for i, w in enumerate(W):
        j = key[tuple(w)]  # KeyError would mean image not a state
        a, b = find(i), find(j)
        if a != b:
            parent[a] = b
orbits = {}
for i in range(len(states)):
    orbits.setdefault(find(i), []).append(i)
print("orbit sizes", sorted(len(v) for v in orbits.values()))
G = len(group)
for r, mem in sorted(orbits.items(), key=lambda kv: len(kv[1])):
    z = states[mem[0]]
    stab = []
    for g in group:
        pi, e = eps_of(g)
        if (act(pi, e, z[None, :])[0] == z).all():
            stab.append(pi)
    # vertex orbits of the stabilizer on the 50 points
    par = list(range(n))
    def f2(x):
        while par[x] != x:
            x = par[x]
        return x
    for pi in stab:
        for i in range(n):
            a, b = f2(i), f2(int(pi[i]))
            if a != b:
                par[a] = b
    vorb = sorted(np.unique([f2(i) for i in range(n)], return_counts=True)[1].tolist())
    # switched graph: S' = D C D, adjacency where S' = -1
    Sp = np.outer(z, z) * C
    A = ((1 - Sp) // 2) * (1 - np.eye(n, dtype=np.int64))
    A = (Sp == -1).astype(np.int64)
    deg = set(A.sum(1).tolist())
    A2 = A @ A
    lam = set(A2[(A == 1)].tolist())
    off = (A == 0) & ~np.eye(n, dtype=bool)
    mu = set(A2[off].tolist())
    # equitable partition of N inside Paley graph P(q)
    Np = [i - 1 for i in range(1, n) if z[i] == -1]
    Pal = (C[1:, 1:] == 1).astype(np.int64)
    inN = np.zeros(q, dtype=np.int64); inN[Np] = 1
    cnt = Pal @ inN
    quo = (sorted(set(cnt[inN == 1].tolist())), sorted(set(cnt[inN == 0].tolist())))
    with open(f"reps_p{p}.adj", "a") as fh:
        fh.write(f"# orbit {len(mem)} stab {G // len(mem)}\n")
        fh.write("\n".join("".join(map(str, row)) for row in A.tolist()) + "\n")
    print(f"orbit {len(mem)} |stab| {G // len(mem)} (found {len(stab)}) vertex-orbits {vorb} "
          f"SRG deg {deg} lam {lam} mu {mu} |N| {len(Np)} N->N {quo[0]} out->N {quo[1]}")
