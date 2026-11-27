"""Test the k = n - d - 2 rigidity threshold for d=2 (X(3,7)(F_8)) and d=3 (X(4,7)(F_q)),
and inspect the extra involution of X(3,6)(F_7) at k=6."""
import math, re, subprocess
from x_dn_explore import GF, build_X3n, forgetful_classes, nauty_aut_order

def det4(F, a, b, c, d):
    m, add, sub = F.mul_t, F.add_t, F.sub_t
    def d3(u, v, w):
        t1 = m[u[0]][sub[m[v[1]][w[2]]][m[v[2]][w[1]]]]
        t2 = m[u[1]][sub[m[v[0]][w[2]]][m[v[2]][w[0]]]]
        t3 = m[u[2]][sub[m[v[0]][w[1]]][m[v[1]][w[0]]]]
        return add[sub[t1][t2]][t3]
    c0 = m[a[0]][d3((b[1], b[2], b[3]), (c[1], c[2], c[3]), (d[1], d[2], d[3]))]
    c1 = m[a[1]][d3((b[0], b[2], b[3]), (c[0], c[2], c[3]), (d[0], d[2], d[3]))]
    c2 = m[a[2]][d3((b[0], b[1], b[3]), (c[0], c[1], c[3]), (d[0], d[1], d[3]))]
    c3 = m[a[3]][d3((b[0], b[1], b[2]), (c[0], c[1], c[2]), (d[0], d[1], d[2]))]
    return sub[add[sub[c0][c1]][c2]][c3]

def build_X47(q):
    """Build X(4, 7)(F_q) normalized with first 5 points = standard frame of P^3."""
    F = GF(q)
    # Points in P^3(F) in general position with e1,e2,e3,e4,[1,1,1,1]:
    # [a, b, c, 1] with a,b,c in F\{0,1} pairwise distinct!
    # Check: det(e1,e2,e3,p)=1!=0, etc., det(e1,e2,1,p)=c-1!=0, det(e1,e4,1,p)=b-c!=0, etc.
    cands = [(a, b, c, 1) for a in range(2, q) for b in range(2, q) if b != a
             for c in range(2, q) if c != a and c != b]
    frame = [(1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1), (1,1,1,1)]
    # Two points x1, x2 in cands form a vertex of X(4,7) iff for every pair in frame,
    # det4(f1, f2, x1, x2) != 0 (and x1 != x2).
    # Actually let's check: 10 pairs in frame!
    pairs = [(frame[i], frame[j]) for i in range(5) for j in range(i+1, 5)]
    # Precompute for each pair (f1, f2) the projection class of each cand!
    # Two points x1, x2 are coplanar with f1, f2 iff they have the same projection from <f1,f2> -> P^1!
    # Let's just compute projections directly for the 10 pairs:
    # (e1,e2): (c,1)->c; (e1,e3): b; (e1,e4): b/c; (e2,e3): a; (e2,e4): a/c; (e3,e4): a/b;
    # (e1,1): (b-1)/(c-1); (e2,1): (a-1)/(c-1); (e3,1): (a-1)/(b-1); (e4,1): (a-c)/(b-c)
    div, sub = F.div_t, F.sub_t
    proj = []
    for (a, b, c, _) in cands:
        proj.append((
            c, b, a,
            div[b][c], div[a][c], div[a][b],
            div[sub[b][1]][sub[c][1]],
            div[sub[a][1]][sub[c][1]],
            div[sub[a][1]][sub[b][1]],
            div[sub[a][c]][sub[b][c]],
        ))
    # Build the "missing-pair" graph H on cands (vertices = M_{0,6}(F_q)!),
    # where x1 ~ x2 iff they share ANY of the 10 projections!
    # Wait: if G^{(3)}_{7,2}(F_q) is the punctured Rook graph on cands x cands,
    # let's check Aut(H) directly AND check G^{(3)}_{7,2}(F_q) directly!
    M = len(cands)
    H_adj = [set() for _ in range(M)]
    for coord in range(10):
        buckets = {}
        for idx, p in enumerate(proj):
            buckets.setdefault(p[coord], []).append(idx)
        for bkt in buckets.values():
            for i in range(len(bkt)):
                u = bkt[i]
                for j in range(i+1, len(bkt)):
                    v = bkt[j]
                    H_adj[u].add(v); H_adj[v].add(u)
    aut_H = nauty_aut_order(M, H_adj)
    ratio = f"{aut_H/(120*F.e):.4g}" if isinstance(aut_H, int) else "HUGE"
    print(f"X(4,7)(F_{q}): |U|=|X(4,6)|={M}, |E(H_forbid)|={sum(len(a) for a in H_adj)//2}, |Aut(H_forbid)|={aut_H}, |S_5 x Aut(F)|={120*F.e}, ratio={ratio}")
    # Also check fibre size in X(4,7): deg in complement of H
    degs = sorted({M - 1 - len(H_adj[u]) for u in range(M)})
    print(f"  X(4,7)(F_{q}) fibre sizes = {degs}, |V(X(4,7))| = {sum(M - 1 - len(H_adj[u]) for u in range(M))}")

def check_X37_F8_k3():
    F, verts = build_X3n(8, 7)
    N = len(verts)
    classes = forgetful_classes(F, verts, 7)
    fsizes = sorted({len(f) for f in classes[0].values()})
    print(f"=== X(3,7)(F_8): |V|={N}, fibre_sizes={fsizes} ===")
    for k in (3, 4):
        adj = [set() for _ in range(N)]
        for c in range(k):
            for fib in classes[c].values():
                for i in range(len(fib)):
                    u = fib[i]
                    for j in range(i + 1, len(fib)):
                        v = fib[j]
                        adj[u].add(v); adj[v].add(u)
        E = sum(len(a) for a in adj) // 2
        aut = nauty_aut_order(N, adj)
        nat = math.factorial(k) * math.factorial(7 - k) * F.e
        print(f"  k={k}: |E|={E}, |Aut|={aut}, |Gamma_(7,k)|={nat}, ratio={aut/nat:.4g}")

def inspect_X36_F7_extra():
    """Check what the extra index-2 automorphism of G^{(2)}_6(F_7) does to the 6 fibration classes."""
    F, verts = build_X3n(7, 6)
    N = len(verts)
    classes = forgetful_classes(F, verts, 6)
    adj = [set() for _ in range(N)]
    for c in range(6):
        for fib in classes[c].values():
            for i in range(len(fib)):
                u = fib[i]
                for j in range(i + 1, len(fib)):
                    v = fib[j]
                    adj[u].add(v); adj[v].add(u)
    # Count maximal cliques of size >= 7!
    # Wait: fibre size is 7. Check if there are non-fibre cliques of size 7!
    # A fibre is a 7-clique. Let's check for each vertex its neighborhood's cliques or triangles.
    fib_sets = {frozenset(fib) for c in range(6) for fib in classes[c].values()}
    # Check max non-fibre clique or non-fibre triangles:
    non_fib_tri = 0
    for u in range(N):
        nu = adj[u]
        for v in nu:
            if v <= u: continue
            common = nu & adj[v]
            # unique fibre containing u,v:
            if len(common) > 5:
                non_fib_tri += len(common) - 5
    # Check if Gale duality preserves adjacency on X(3,6)(F_7)!
    # Wait: for 6 points in P^2 normalized as [I_3 | 1 | x1 | x2],
    # the nullspace of A = [I_3 | B] (3x6) is [-B^T | I_3] (3x6),
    # which has columns [-1, -x1, -x2, e1, e2, e3]^T? Let's compute exact Gale dual!
    def gale_dual(v):
        (a1, b1), (a2, b2) = v
        # A = [[1,0,0, 1, a1, a2],
        #      [0,1,0, 1, b1, b2],
        #      [0,0,1, 1,  1,  1]]
        # Nullspace basis rows = [[-1, -1, -1, 1, 0, 0],
        #                         [-a1,-b1, -1, 0, 1, 0],
        #                         [-a2,-b2, -1, 0, 0, 1]]
        # Columns of nullspace matrix G (3x6) are the 6 Gale-dual points in P^2!
        neg = F.neg_t
        pts = [
            (neg[1], neg[a1], neg[a2]),
            (neg[1], neg[b1], neg[b2]),
            (neg[1], neg[1],  neg[1]),
            (1, 0, 0),
            (0, 1, 0),
            (0, 0, 1),
        ]
        from x_dn_explore import normalize_P2_tuple
        return normalize_P2_tuple(F, pts)
    v2i = {v: i for i, v in enumerate(verts)}
    gale_perm = [v2i[gale_dual(v)] for v in verts]
    preserves = all(gale_perm[w] in adj[gale_perm[u]] for u in range(N) for w in adj[u])
    is_inv = all(gale_perm[gale_perm[u]] == u for u in range(N))
    print(f"X(3,6)(F_7): extra_common_nbrs={non_fib_tri}, gale_is_involution={is_inv}, gale_preserves_G6={preserves}")
    # Also check Gale on F_8 and F_9!
    for q in (8, 9):
        Fq, vq = build_X3n(q, 6)
        cq = forgetful_classes(Fq, vq, 6)
        aq = [set() for _ in range(len(vq))]
        for c in range(6):
            for fib in cq[c].values():
                for i in range(len(fib)):
                    u = fib[i]
                    for j in range(i+1, len(fib)):
                        w = fib[j]; aq[u].add(w); aq[w].add(u)
        v2iq = {v: i for i, v in enumerate(vq)}
        def gdq(v):
            (a1, b1), (a2, b2) = v
            neg = Fq.neg_t
            pts = [(neg[1], neg[a1], neg[a2]), (neg[1], neg[b1], neg[b2]), (neg[1], neg[1], neg[1]), (1,0,0), (0,1,0), (0,0,1)]
            from x_dn_explore import normalize_P2_tuple
            return normalize_P2_tuple(Fq, pts)
        gp = [v2iq[gdq(v)] for v in vq]
        pres = all(gp[w] in aq[gp[u]] for u in range(len(vq)) for w in aq[u])
        print(f"X(3,6)(F_{q}): gale_preserves_G6={pres}")

if __name__ == "__main__":
    for q in (7, 8, 9):
        build_X47(q)
    inspect_X36_F7_extra()
    check_X37_F8_k3()
