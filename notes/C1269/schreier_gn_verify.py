"""Verify G_n(F_n) star-transposition Schreier graph for n = 7, 8, 9 (Problem 7.1)."""
import math, re, subprocess, sys
sys.path.insert(0, "notes/C1267")
from x_dn_explore import GF, nauty_aut_order

def build_Gn_Fn(n):
    """Build G_n(F_n) on M_{0,n}(F_n) (order (n-2)!, n-regular, triangle-free).
    Vertices: normalized tuples (x_1, ..., x_{n-3}) of distinct elements of F_n \ {0, 1},
    representing (0, 1, inf, x_1, ..., x_{n-3}) on P^1(F_n), omitting a unique point p_0 in F_n \ {0, 1}.
    Edge of class i replaces marking i by the omitted point p_0 and renormalizes (0, 1, inf).
    """
    F = GF(n)
    from itertools import permutations
    elems = list(range(2, n))  # size n - 2
    # Each permutation of elems of length n-3 omits 1 element of elems!
    verts = list(permutations(elems, n - 3))
    v2i = {v: idx for idx, v in enumerate(verts)}
    N = len(verts)
    add, sub, mul, div = F.add_t, F.sub_t, F.mul_t, F.div_t

    def normalize_P1(pts):
        """Map (p0, p1, p2) -> (0, 1, inf) via Mobius transform (t - p0)/(t - p2) * (p1 - p2)/(p1 - p0).
        Here inf is represented by None."""
        p0, p1, p2 = pts[0], pts[1], pts[2]
        def mob(t):
            # cross ratio (t, p1; p0, p2) = ((t - p0)(p1 - p2)) / ((t - p2)(p1 - p0))
            if p0 is None:
                # ((p1 - p2)) / (t - p2)
                return div[sub[p1][p2]][sub[t][p2]] if t is not None else 0
            if p2 is None:
                # (t - p0) / (p1 - p0)
                return div[sub[t][p0]][sub[p1][p0]]
            if p1 is None:
                # (t - p0) / (t - p2)
                return div[sub[t][p0]][sub[t][p2]] if t is not None else 1
            if t is None:
                # (p1 - p2) / (p1 - p0)
                return div[sub[p1][p2]][sub[p1][p0]]
            num = mul[sub[t][p0]][sub[p1][p2]]
            den = mul[sub[t][p2]][sub[p1][p0]]
            return div[num][den]
        return tuple(mob(t) for t in pts[3:])

    adj = [set() for _ in range(N)]
    edge_color = {}
    elem_set = set(elems)
    for idx, v in enumerate(verts):
        missing = (elem_set - set(v)).pop()
        pts = [0, 1, None] + list(v)
        for c in range(n):
            npts = list(pts)
            npts[c] = missing
            nv = normalize_P1(npts)
            j = v2i[nv]
            adj[idx].add(j)
            edge_color[(idx, j)] = c
    return F, N, adj, edge_color

def check_Gn_Fn(n, run_nauty=True):
    F, N, adj, edge_color = build_Gn_Fn(n)
    # Check girth and 6-cycle structure from vertex 0!
    # BFS from 0 up to depth 3:
    dist = [-1] * N; dist[0] = 0
    parent = [-1] * N
    q = [0]
    tri = 0; c4 = 0; c5 = 0
    # Exact count of short cycles through 0:
    # Triangles:
    for u in adj[0]:
        for v in adj[u]:
            if v in adj[0]: tri += 1
    # 4-cycles through 0: pairs of distinct paths of length 2 from 0 to w != 0
    d2 = {}
    for u in adj[0]:
        for w in adj[u]:
            if w != 0:
                d2.setdefault(w, []).append(u)
    c4 = sum(len(us) * (len(us) - 1) // 2 for us in d2.values())
    # 5-cycles through 0: edges between vertices at dist 2 (if girth >= 4)
    c5 = 0
    for w1, us1 in d2.items():
        for w2 in adj[w1]:
            if w2 in d2:
                # check disjointness of paths
                for u1 in us1:
                    for u2 in d2[w2]:
                        if u1 != u2:
                            c5 += 1
    c5 //= 2
    # 6-cycles through 0: paths of length 3 from 0 to x (no backtracking)
    d3 = {}
    for u in adj[0]:
        for w in adj[u]:
            if w == 0: continue
            for x in adj[w]:
                if x == u or x == 0: continue
                d3.setdefault(x, []).append((u, w))
    c6_total = 0; c6_nontrivial = 0
    for x, paths in d3.items():
        for i in range(len(paths)):
            u1, w1 = paths[i]
            for j in range(i + 1, len(paths)):
                u2, w2 = paths[j]
                if u1 != u2 and w1 != w2 and u1 != w2 and u2 != w1:
                    c6_total += 1
                    # Check if alternating 2 colors
                    cols = {edge_color[(0, u1)], edge_color[(u1, w1)], edge_color[(w1, x)],
                            edge_color[(0, u2)], edge_color[(u2, w2)], edge_color[(w2, x)]}
                    if len(cols) > 2:
                        c6_nontrivial += 1
    aut_str = "skipped"
    if run_nauty:
        aut = nauty_aut_order(N, adj)
        nat = math.factorial(n) * F.e
        aut_str = f"{aut} (nat={nat}, ratio={aut/nat:.4g})"
    print(f"G_{n}(F_{n}): |V|={N}, tri={tri//2}, c4_at_0={c4}, c5_at_0={c5}, c6_at_0={c6_total} (nontrivial={c6_nontrivial}), |Aut|={aut_str}")

if __name__ == "__main__":
    for n in (7, 8, 9):
        check_Gn_Fn(n, run_nauty=(n <= 8))
