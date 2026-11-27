"""Find exact maximum non-fibre clique sizes in G^{(2)}_6(F_q) on X(3,6)(F_q) for q=7,8,9."""
import sys
sys.path.insert(0, "notes/C1267")
from x_dn_explore import build_X3n, forgetful_classes

def max_non_fibre_cliques(q):
    F, verts = build_X3n(q, 6)
    N = len(verts)
    classes = forgetful_classes(F, verts, 6)
    adj = [set() for _ in range(N)]
    fib_of = [{} for _ in range(N)]  # fib_of[u][c] = set of vertices in u's fibre of class c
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
    # Every non-fibre clique C containing u has C subset {u} U N(u) and is NOT contained in any fib_of[u][c].
    # Since S_6 acts on X(3,6)(F_q), we can check all vertices (or orbit reps) using Bron-Kerbosch with pivot!
    # Actually let's compute S_6-orbits? Even simpler: check how fast BK is on a sample or all vertices.
    # Better: find orbit reps under S_6? For q=7 (N=140), q=8 (N=390), q=9 (N=882),
    # let's compute the exact S_6-orbits on verts first!
    from x_dn_explore import normalize_P2_tuple
    frame = [(1,0,0), (0,1,0), (0,0,1), (1,1,1)]
    v2i = {v: i for i, v in enumerate(verts)}
    # Generators of S_6: (0,1) and (0,1,2,3,4,5)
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

    best_sz = 0
    best_cliques = []
    for u in reps:
        u_fibs = [fib_of[u][c] for c in range(6)]
        # Bron-Kerbosch on N(u), pruning cliques contained in a single fibre of u
        # To find non-fibre cliques containing u, we only need to track if R is still inside some fibre of u.
        # Actually standard BK with pivot on P = adj[u]:
        def bk(R, P, X):
            nonlocal best_sz, best_cliques
            if not P and not X:
                sz = len(R) + 1
                if sz >= best_sz:
                    Rfull = R | {u}
                    if not any(Rfull <= f for f in u_fibs):
                        if sz > best_sz:
                            best_sz = sz
                            best_cliques = [Rfull]
                        elif len(best_cliques) < 5:
                            best_cliques.append(Rfull)
                return
            if len(R) + 1 + len(P) < best_sz:
                return
            # Pivot from P | X maximizing |P & adj[v]|
            px = P | X
            piv = max(px, key=lambda v: len(P & adj[v]))
            for v in list(P - adj[piv]):
                bk(R | {v}, P & adj[v], X & adj[v])
                P.remove(v)
                X.add(v)
        bk(set(), set(adj[u]), set())

    # Inspect fibre-size profile of best clique
    prof = None
    if best_cliques:
        C = best_cliques[0]
        # for each class c, partition C by fibres of class c
        profs = []
        for c in range(6):
            counts = {}
            for w in C:
                f = fib_of[w][c]
                counts[f] = counts.get(f, 0) + 1
            profs.append(sorted(counts.values(), reverse=True))
        prof = profs
    print(f"X(3,6)(F_{q}): |V|={N}, S_6_orbits={len(reps)}, fibre_size={len(fib_of[0][0])}, max_non_fibre_clique={best_sz}, profiles={prof}")

if __name__ == "__main__":
    for q in (7, 8, 9):
        max_non_fibre_cliques(q)
