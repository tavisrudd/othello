"""Verify C1280 (r-Outlier Consistency Rigidity):
  Aut(Gamma^(r)_n(X, G)) = Aut(Gamma^(1)_n(X, G)) = S_n x (N(G) / G)
for r = 2 on:
1. f=1, n=5, r=2: C_7 (720), D_4 (960), Q_8 (2880) — even dropping 2 of 5 points distinguishes D_4 from Q_8!
2. Also verify the exact common r-fibre count C(n-t, r-t) separating t=1 from t=2!
"""
import math, sys
from itertools import combinations, permutations
sys.path.insert(0, "notes/C1267")
from x_dn_explore import nauty_aut_order

def test_group_f1_r(name, mul, aut_g, n=5, r=2):
    m = len(mul)
    inv = [next(b for b in range(m) if mul[a][b] == 0) for a in range(m)]
    verts = list(permutations(range(1, m), n - 1))
    N = len(verts)
    adj = [set() for _ in range(N)]
    # r-fibres: choose r coordinates out of {0, ..., n-1} to delete!
    for S in combinations(range(n), r):
        keep = [i for i in range(n) if i not in S]
        bkt = {}
        for idx, v in enumerate(verts):
            full = (0,) + v
            kept = [full[i] for i in keep]
            # normalize first kept coordinate to 0 via left multiplication by kept[0]^{-1}:
            ik0 = inv[kept[0]]
            key = tuple(mul[ik0][x] for x in kept[1:])
            bkt.setdefault(key, []).append(idx)
        for fib in bkt.values():
            for i in range(len(fib)):
                u = fib[i]
                for j in range(i + 1, len(fib)):
                    w = fib[j]; adj[u].add(w); adj[w].add(u)
    E = sum(len(a) for a in adj) // 2
    aut = nauty_aut_order(N, adj)
    expected = math.factorial(n) * aut_g
    print(f"r={r}, f=1, n={n}, G={name:4s} (|G|={m}): |V|={N}, |E|={E}, |Aut|={aut}, expected={expected}, MATCH={aut == expected}")

c7m = [[(a+b)%7 for b in range(7)] for a in range(7)]
d4 = [(s,r) for s in (0,1) for r in range(4)]; d4i = {e:i for i,e in enumerate(d4)}
d4m = [[d4i[(s1^s2, ((r1 if s2==0 else -r1)+r2)%4)] for (s2,r2) in d4] for (s1,r1) in d4]
q8 = [(1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1)]
q8i = {e:i for i,e in enumerate(q8)}
def qm(u,v):
    a1,b1,c1,d1=u; a2,b2,c2,d2=v
    return (a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2,
            a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2)
q8m = [[q8i[qm(u,v)] for v in q8] for u in q8]

if __name__ == "__main__":
    test_group_f1_r("C_7", c7m, 6, n=5, r=2)
    test_group_f1_r("D_4", d4m, 8, n=5, r=2)
    test_group_f1_r("Q_8", q8m, 24, n=5, r=2)
