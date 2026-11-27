"""Verify C1273 (Unlabeled forgetful-map graph Gamma_n(X,G)/S_n) and C1274 (Non-transitive free action)."""
import math, sys
from itertools import combinations, permutations
sys.path.insert(0, "notes/C1267")
from x_dn_explore import nauty_aut_order

def test_unlabeled_group(name, m, G_perms, n, expected_aut):
    """Build unlabeled Gamma_n(X, G)/S_n on n-subsets of {0..m-1} modulo G."""
    # Canonicalize each n-subset under G:
    canon_map = {}
    orbits = []
    for comb in combinations(range(m), n):
        cset = frozenset(comb)
        if cset in canon_map:
            continue
        oid = len(orbits)
        orbits.append(comb)
        for g in G_perms:
            img = frozenset(g[x] for x in comb)
            canon_map[img] = oid
    N = len(orbits)
    # Canonicalize (n-1)-subsets under G to build fibres!
    sub_canon = {}
    fibres = {}
    for oid, comb in enumerate(orbits):
        for r in range(n):
            sub = frozenset(comb[:r] + comb[r+1:])
            if sub not in sub_canon:
                sid = len(sub_canon)
                for g in G_perms:
                    sub_canon[frozenset(g[x] for x in sub)] = sid
            sid = sub_canon[sub]
            fibres.setdefault(sid, set()).add(oid)
    adj = [set() for _ in range(N)]
    for fib in fibres.values():
        fl = list(fib)
        for i in range(len(fl)):
            u = fl[i]
            for j in range(i + 1, len(fl)):
                v = fl[j]; adj[u].add(v); adj[v].add(u)
    aut = nauty_aut_order(N, adj)
    print(f"UNLABELED {name} (m={m}, n={n}): |V|={N}, |E|={sum(len(a) for a in adj)//2}, |Aut|={aut}, expected={expected_aut}, MATCH={aut == expected_aut}")

def test_nontransitive_f1(name, m, G_perms, n, expected_norm_quot):
    """Test labeled Gamma_n(X, G) for a FREE but NON-TRANSITIVE action of G on {0..m-1} (f=1)."""
    # Vertices: ordered n-tuples of distinct elements of {0..m-1} modulo G!
    # Canonicalize each n-tuple by choosing minimum tuple in its G-orbit:
    orbit_id = {}
    reps = []
    for tup in permutations(range(m), n):
        if tup in orbit_id:
            continue
        oid = len(reps)
        reps.append(tup)
        for g in G_perms:
            orbit_id[tuple(g[x] for x in tup)] = oid
    N = len(reps)
    # Build fibres for each coordinate i in 0..n-1:
    adj = [set() for _ in range(N)]
    for i in range(n):
        sub_id = {}
        fibres = {}
        for oid, tup in enumerate(reps):
            sub = tup[:i] + tup[i+1:]
            if sub not in sub_id:
                sid = len(sub_id)
                for g in G_perms:
                    sub_id[tuple(g[x] for x in sub)] = sid
            fibres.setdefault(sub_id[sub], []).append(oid)
        for fib in fibres.values():
            for a in range(len(fib)):
                u = fib[a]
                for b in range(a + 1, len(fib)):
                    v = fib[b]; adj[u].add(v); adj[v].add(u)
    aut = nauty_aut_order(N, adj)
    expected = math.factorial(n) * expected_norm_quot
    print(f"NON-TRANSITIVE {name} (m={m}, n={n}): |V|={N}, |Aut|={aut}, expected S_{n}x(N/G)={expected}, MATCH={aut == expected}")

if __name__ == "__main__":
    # C1273 Test 1: Unlabeled C_13 (m=13, n=5), N/G = Aut(C_13) = 12
    c13 = [tuple((x + a) % 13 for x in range(13)) for a in range(13)]
    test_unlabeled_group("C_13", 13, c13, n=5, expected_aut=12)

    # C1273 Test 2: Unlabeled AGL(1, F_17) (m=17, n=6), N/G = Aut(F_17) = 1 (COMPLETELY ASYMMETRIC!)
    agl17 = [tuple((a * x + b) % 17 for x in range(17)) for a in range(1, 17) for b in range(17)]
    test_unlabeled_group("AGL(1,17)", 17, agl17, n=6, expected_aut=1)

    # C1274 Test 1: Non-transitive free C_3 on 6 points (2 orbits of size 3), n=5
    # N_{S_6}(C_3)/C_3 has order 36/3 = 12 -> expected S_5 * 12 = 1440!
    c3_6 = [
        (0,1,2,3,4,5),
        (1,2,0,4,5,3),
        (2,0,1,5,3,4),
    ]
    test_nontransitive_f1("C_3 on 6 pts (2 orbits)", 6, c3_6, n=5, expected_norm_quot=12)
