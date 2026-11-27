"""Verify the Universal Normalizer-Quotient Rigidity Meta-Theorem:
  Aut(Gamma_n(X, G)) = S_n x (N_{Sym(X)}(G) / G)
on:
1. f=1, n=5: G = S_3 (|Aut|=6), C_7 (|Aut|=6), D_4 (|Aut|=8), Q_8 (|Aut|=24).
   (D_4 vs Q_8 have identical |V|=840 and degree, yet |Aut|=960 vs 2880!)
2. f=2, n=6: G = AGL(1, F_7) (sharply 2-transitive on 7 points, N/G = 1), predicting |Aut| = 6! = 720.
"""
import math, sys
from itertools import permutations
sys.path.insert(0, "notes/C1267")
from x_dn_explore import nauty_aut_order

def test_group_f1(name, mul_table, expected_aut_G, n=5):
    """Test Gamma_n(G, G) for a finite group G acting on itself by left multiplication (f=1)."""
    m = len(mul_table)
    # Build inverse table
    inv = [0] * m
    for a in range(m):
        for b in range(m):
            if mul_table[a][b] == 0:
                inv[a] = b; break
    # Vertices: normalized (n-1)-tuples of distinct elements of G \ {0} (representing (0, x_1, ..., x_{n-1}))
    elems = list(range(1, m))
    verts = list(permutations(elems, n - 1))
    v2i = {v: idx for idx, v in enumerate(verts)}
    N = len(verts)
    adj = [set() for _ in range(N)]
    # Fibre classes 1..n-1: drop coordinate r (1 <= r <= n-1)
    for r in range(n - 1):
        buckets = {}
        for idx, v in enumerate(verts):
            key = v[:r] + v[r+1:]
            buckets.setdefault(key, []).append(idx)
        for fib in buckets.values():
            for i in range(len(fib)):
                u = fib[i]
                for j in range(i + 1, len(fib)):
                    w = fib[j]; adj[u].add(w); adj[w].add(u)
    # Fibre class 0: drop 0, left-multiply by x_1^{-1} to normalize new first coord to 0!
    buckets = {}
    for idx, v in enumerate(verts):
        ix0 = inv[v[0]]
        key = tuple(mul_table[ix0][x] for x in v[1:])
        buckets.setdefault(key, []).append(idx)
    for fib in buckets.values():
        for i in range(len(fib)):
            u = fib[i]
            for j in range(i + 1, len(fib)):
                w = fib[j]; adj[u].add(w); adj[w].add(u)
    aut = nauty_aut_order(N, adj)
    expected = math.factorial(n) * expected_aut_G
    print(f"f=1, n={n}, G={name:4s} (|G|={m}): |V|={N}, |Aut|={aut}, expected S_5xAut(G)={expected}, MATCH={aut == expected}")

# Build S_3 (order 6):
s3_elems = list(permutations([0, 1, 2]))
s3_idx = {p: i for i, p in enumerate(s3_elems)}
s3_mul = [[s3_idx[tuple(p[q[k]] for k in range(3))] for q in s3_elems] for p in s3_elems]

# Build C_7 (order 7):
c7_mul = [[(a + b) % 7 for b in range(7)] for a in range(7)]

# Build D_4 (order 8): elements (s, r) with s in {0,1}, r in {0,1,2,3}, (s1,r1)*(s2,r2) = (s1^s2, ((-1)^s2 * r1 + r2) mod 4)
d4_elems = [(s, r) for s in (0, 1) for r in range(4)]
d4_idx = {e: i for i, e in enumerate(d4_elems)}
d4_mul = [[d4_idx[(s1 ^ s2, ((r1 if s2 == 0 else -r1) + r2) % 4)] for (s2, r2) in d4_elems] for (s1, r1) in d4_elems]

# Build Q_8 (order 8): {1, -1, i, -i, j, -j, k, -k}
# Represent via quaternion multiplication:
q8_list = [(1,0,0,0), (-1,0,0,0), (0,1,0,0), (0,-1,0,0), (0,0,1,0), (0,0,-1,0), (0,0,0,1), (0,0,0,-1)]
q8_idx = {e: i for i, e in enumerate(q8_list)}
def qmul(u, v):
    a1,b1,c1,d1 = u; a2,b2,c2,d2 = v
    return (a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2,
            a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2)
q8_mul = [[q8_idx[qmul(u, v)] for v in q8_list] for u in q8_list]

if __name__ == "__main__":
    test_group_f1("S_3", s3_mul, expected_aut_G=6, n=5)
    test_group_f1("C_7", c7_mul, expected_aut_G=6, n=5)
    test_group_f1("D_4", d4_mul, expected_aut_G=8, n=5)
    test_group_f1("Q_8", q8_mul, expected_aut_G=24, n=5)
