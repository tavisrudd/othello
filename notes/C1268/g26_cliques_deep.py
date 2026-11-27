"""Inspect max non-fibre cliques of G^(2)_6(F_q) at q=11, and inspect the 9-clique at q=9."""
import sys
sys.path.insert(0, "notes/C1267")
from x_dn_explore import build_X3n, forgetful_classes, normalize_P2_tuple

def inspect_q(q, max_reps=None):
    F, verts = build_X3n(q, 6)
    N = len(verts)
    classes = forgetful_classes(F, verts, 6)
    adj = [set() for _ in range(N)]
    fib_of = [{} for _ in range(N)]
    for c in range(6):
        for fib in classes[c].values():
            fset = frozenset(fib)
            for u in fib:
                fib_of[u][c] = fset
            for i in range(len(fib)):
                u = fib[i]
                for j in range(i + 1, len(fib)):
                    v = fib[j]
                    adj[u].add(v); adj[v].add(u)
    frame = [(1,0,0), (0,1,0), (0,0,1), (1,1,1)]
    v2i = {v: i for i, v in enumerate(verts)}
    def apply_perm(v, perm):
        pts = frame + [(a, b, 1) for (a, b) in v]
        npts = [pts[p] for p in perm]
        return v2i[normalize_P2_tuple(F, npts)]
    gens = [(1,0,2,3,4,5), (1,2,3,4,5,0)]
    seen = [False] * N
    reps = []
    for u in range(N):
        if seen[u]: continue
        reps.append(u)
        st = [u]; seen[u] = True
        while st:
            x = st.pop()
            for g in gens:
                y = apply_perm(verts[x], g)
                if not seen[y]:
                    seen[y] = True; st.append(y)
    if max_reps:
        reps = reps[:max_reps]

    best_sz = 0
    best_cliques = []
    for u in reps:
        u_fibs = [fib_of[u][c] for c in range(6)]
        # To avoid exploring giant single-fibre cliques of size f=43,
        # notice every non-fibre clique containing u has at most 5 vertices in any single fibre of u!
        # Even simpler: branch on a non-fibre pair (u, v1, v2) or just let BK run with pruning:
        # Wait: if R is empty and we pick v1 in fib c1, then ANY v2 in a DIFFERENT fibre c2
        # restricts P & adj[v1] & adj[v2] to size <= 24!!
        # That makes exact search 1000x faster!
        for c1 in range(6):
            for v1 in fib_of[u][c1]:
                if v1 == u: continue
                for c2 in range(c1 + 1, 6):
                    for v2 in (fib_of[u][c2] & adj[v1]):
                        if v2 == u: continue
                        # Now {u, v1, v2} is already a non-fibre triangle!
                        cand = adj[u] & adj[v1] & adj[v2]
                        if 3 + len(cand) < best_sz:
                            continue
                        def bk(R, P, X):
                            nonlocal best_sz, best_cliques
                            if not P and not X:
                                sz = len(R)
                                if sz > best_sz:
                                    best_sz = sz
                                    best_cliques = [frozenset(R)]
                                elif sz == best_sz and len(best_cliques) < 3:
                                    fs = frozenset(R)
                                    if fs not in best_cliques:
                                        best_cliques.append(fs)
                                return
                            if len(R) + len(P) < best_sz:
                                return
                            piv = max(P | X, key=lambda v: len(P & adj[v]))
                            for v in list(P - adj[piv]):
                                bk(R | {v}, P & adj[v], X & adj[v])
                                P.remove(v)
                                X.add(v)
                        bk({u, v1, v2}, set(cand), set())
    profs = []
    if best_cliques:
        C = best_cliques[0]
        for c in range(6):
            counts = {}
            for w in C:
                f = fib_of[w][c]
                counts[f] = counts.get(f, 0) + 1
            profs.append(sorted(counts.values(), reverse=True))
    print(f"X(3,6)(F_{q}): |V|={N}, orbits={len(reps)}, fib_sz={len(fib_of[0][0])}, max_non_fibre={best_sz}, profiles={profs}")

if __name__ == "__main__":
    for q in (7, 8, 9, 11):
        inspect_q(q)
