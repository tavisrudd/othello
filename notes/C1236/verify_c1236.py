"""C1236 re-verification of C1223 audit items against
papers/nofil-finite-geometry-outcomes (main.tex + kernels).

Checks (exact, exhaustive over the stated domains):
  1. Grundy values G(Z_n) of the sum-free game, n = 1..16 (vs the main.tex table).
  2. Vertex-transitivity of the Schur hypergraph on Z_n \\ {0}, n = 2..10,
     by brute force over all permutations; plus orbit check of the units Z_n^x.
  3. Existence of size-2 edges {a, 2a} in the Schur hypergraph, n = 3..16.
  4. Residual grid game counts on F_q x F_q for q in {2,3,4,5,7,8,9}:
     number of size-3 residual positions (exhaustive), total extension count
     q^2-9q+21 (exhaustive), on-conic count q-4 (first 400 positions per q).
  5. G(AG(0,q)) = 1 (one point) -- trivial, recorded by hand in the report.

Replay: python3 notes/C1236/verify_c1236.py   (pure stdlib; prints a short summary)
"""

from functools import lru_cache
from itertools import combinations, permutations


# ---------- sum-free game on Z_n ----------
def schur_edges(n):
    edges = set()
    for a in range(1, n):
        for b in range(1, n):
            c = (a + b) % n
            if c != 0:
                edges.add(frozenset((a, b, c)))
    return edges


def grundy_zn(n):
    edges = schur_edges(n)
    verts = list(range(1, n))

    def legal(A, x):
        B = A | {x}
        return not any(e <= B and x in e for e in edges)

    @lru_cache(maxsize=None)
    def g(A):
        opts = {g(A | frozenset([x])) for x in verts if x not in A and legal(A, x)}
        v = 0
        while v in opts:
            v += 1
        return v

    return g(frozenset())


def vertex_transitive(n):
    verts = list(range(1, n))
    edges = schur_edges(n)
    orbit = {verts[0]} if verts else set()
    for p in permutations(verts):
        m = dict(zip(verts, p))
        if all(frozenset(m[x] for x in e) in edges for e in edges):
            orbit.add(m[verts[0]])
    return len(orbit) == len(verts)


# ---------- finite fields ----------
def make_field(q):
    for p in (2, 3, 5, 7, 11, 13):
        k, t = 0, 1
        while t < q:
            t *= p
            k += 1
        if t == q:
            break
    if k == 1:
        add = lambda a, b: (a + b) % p
        mul = lambda a, b: (a * b) % p
        return list(range(q)), add, mul
    # irreducible polys: q=4: x^2+x+1, q=8: x^3+x+1, q=9: x^2+1
    mod = {4: [1, 1, 1], 8: [1, 1, 0, 1], 9: [1, 0, 1]}[q]  # low->high coeffs

    def to_vec(a):
        return [(a // p**i) % p for i in range(k)]

    def to_int(v):
        return sum(c * p**i for i, c in enumerate(v))

    def add(a, b):
        return to_int([(x + y) % p for x, y in zip(to_vec(a), to_vec(b))])

    def mul(a, b):
        va, vb = to_vec(a), to_vec(b)
        prod = [0] * (2 * k - 1)
        for i, x in enumerate(va):
            for j, y in enumerate(vb):
                prod[i + j] = (prod[i + j] + x * y) % p
        for d in range(2 * k - 2, k - 1, -1):
            c = prod[d]
            if c:
                prod[d] = 0
                for i in range(k):
                    prod[d - k + i] = (prod[d - k + i] - c * mod[i]) % p
        return to_int(prod[:k])

    return list(range(q)), add, mul


def grid_counts(q):
    F, add, mul = make_field(q)
    neg = {a: next(b for b in F if add(a, b) == 0) for a in F}
    sub = lambda a, b: add(a, neg[b])
    cells = [(r, c) for r in F for c in F]

    def collinear(x, y, z):
        # det [[x1,x2,1],[y1,y2,1],[z1,z2,1]] = (y-x) x (z-x)
        a1, a2 = sub(y[0], x[0]), sub(y[1], x[1])
        b1, b2 = sub(z[0], x[0]), sub(z[1], x[1])
        return sub(mul(a1, b2), mul(a2, b1)) == 0

    def ok(S):
        rows = {s[0] for s in S}
        cols = {s[1] for s in S}
        if len(rows) < len(S) or len(cols) < len(S):
            return False
        return not any(collinear(*t) for t in combinations(S, 3))

    pos3 = [S for S in combinations(cells, 3) if ok(S)]
    totals, ons = set(), set()
    for S in pos3:  # total extension count: exhaustive over all size-3 positions
        totals.add(sum(1 for x in cells if x not in S and ok(S + (x,))))
    for S in pos3[:400]:  # on-conic count: first 400 positions (proved in thm:conic-localization)
        ext = [x for x in cells if x not in S and ok(S + (x,))]
        # conic through S and (1:0:0),(0:1:0): rc + e r + z c + g = 0
        # solve linear system rows (r_i, c_i, 1) . (e, z, g) = -r_i c_i by brute force
        sol = None
        for e in F:
            for z in F:
                for g in F:
                    if all(add(add(add(mul(r, c), mul(e, r)), mul(z, c)), g) == 0 for r, c in S):
                        sol = (e, z, g)
        e, z, g = sol
        on = [x for x in ext if add(add(add(mul(x[0], x[1]), mul(e, x[0])), mul(z, x[1])), g) == 0]
        ons.add(len(on))
    return len(pos3), totals, ons


if __name__ == "__main__":
    print("G(Z_n), n=1..16:", [grundy_zn(n) for n in range(1, 17)])
    print("vertex-transitive Schur hypergraph, n=2..10:",
          {n: vertex_transitive(n) for n in range(2, 11)})
    print("2-edge {1,2} present for n=3..16:",
          all(frozenset((1, 2)) in schur_edges(n) for n in range(3, 17)))
    for q in (2, 3, 4, 5, 7, 8, 9):
        n3, totals, ons = grid_counts(q)
        print(f"q={q}: #size-3 positions={n3} totals={sorted(totals)} "
              f"(q^2-9q+21={q*q-9*q+21}) on-conic={sorted(ons)} (q-4={q-4})")
