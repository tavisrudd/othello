"""Verify key structural claims of the X(d+1,n)(F) d>=2 rigidity proof:
1. Why Gale duality preserves G^{(2)}_6(F_7) (check what it does to fibres & non-fibre 7-cliques!).
2. On H^{(3)}(F_q) (q=8,9): verify the 10 hyperplane pencils, disjointness <=> same pencil,
   and functional dependence <=> |A_1 cap A_2| = 2 (the 5 four-subsets of [5]).
3. Check G^{(2)}_6(F_q) max non-fibre clique size at q=7, 8.
"""
import sys
from itertools import combinations
sys.path.insert(0, "notes/C1267")
from x_dn_explore import GF, build_X3n, forgetful_classes, normalize_P2_tuple

def check_X36_F7_gale_detail():
    F, verts = build_X3n(7, 6)
    N = len(verts)
    classes = forgetful_classes(F, verts, 6)
    fib_sets = [frozenset(fib) for c in range(6) for fib in classes[c].values()]
    fib_set_lookup = set(fib_sets)
    v2i = {v: i for i, v in enumerate(verts)}
    def gale_dual(v):
        (a1, b1), (a2, b2) = v
        neg = F.neg_t
        pts = [(neg[1], neg[a1], neg[a2]), (neg[1], neg[b1], neg[b2]), (neg[1], neg[1], neg[1]), (1,0,0), (0,1,0), (0,0,1)]
        return normalize_P2_tuple(F, pts)
    gp = [v2i[gale_dual(v)] for v in verts]
    # How many vertices are fixed by Gale (i.e. 6 points on a conic)?
    fixed = sum(1 for i in range(N) if gp[i] == i)
    # Check what Gale does to a fibre!
    mapped_to_fib = sum(1 for fs in fib_sets if frozenset(gp[u] for u in fs) in fib_set_lookup)
    # Check max intersection between a Gale-image of a fibre and original fibres:
    max_int = 0
    for fs in fib_sets[:10]:
        img = frozenset(gp[u] for u in fs)
        mx = max(len(img & f2) for f2 in fib_sets)
        max_int = max(max_int, mx)
    print(f"X(3,6)(F_7) Gale: |V|={N}, fixed(on_conic)={fixed}, fibres_mapped_to_fibres={mapped_to_fib}/{len(fib_sets)}, max_int_with_orig_fibre={max_int}")

def check_H3_structure(q):
    """Verify pencil disjointness and functional dependence on H^{(3)}(F_q)."""
    F = GF(q)
    div, sub = F.div_t, F.sub_t
    cands = [(a, b, c) for a in range(2, q) for b in range(2, q) if b != a
             for c in range(2, q) if c != a and c != b]
    # 10 cross-ratios indexed by 3-subsets of {0, 1, x1, x2, x3} (labelled 0,1,2,3,4):
    # (0,1,2)->a, (0,1,3)->b, (0,1,4)->c,
    # (0,2,3)->a/b, (0,2,4)->a/c, (0,3,4)->b/c,
    # (1,2,3)->(a-1)/(b-1), (1,2,4)->(a-1)/(c-1), (1,3,4)->(b-1)/(c-1),
    # (2,3,4)->(a-c)/(b-c)
    labels = [(0,1,2),(0,1,3),(0,1,4),(0,2,3),(0,2,4),(0,3,4),(1,2,3),(1,2,4),(1,3,4),(2,3,4)]
    vals = []
    for (a, b, c) in cands:
        vals.append((
            a, b, c,
            div[a][b], div[a][c], div[b][c],
            div[sub[a][1]][sub[b][1]],
            div[sub[a][1]][sub[c][1]],
            div[sub[b][1]][sub[c][1]],
            div[sub[a][c]][sub[b][c]],
        ))
    # Build pencil hyperplanes:
    pencils = []
    for j in range(10):
        bkt = {}
        for idx, v in enumerate(vals):
            bkt.setdefault(v[j], set()).add(idx)
        pencils.append(list(bkt.values()))
    # 1. Check disjointness <=> same pencil:
    cross_disjoint = 0
    for i in range(10):
        for j in range(i+1, 10):
            for h1 in pencils[i]:
                for h2 in pencils[j]:
                    if not (h1 & h2):
                        cross_disjoint += 1
    # 2. Check functional dependence: for pair (i, j), which k != i, j have every nonempty h1 cap h2 contained in one h3?
    dep_matches = True
    for i in range(10):
        for j in range(i+1, 10):
            det_ks = []
            for k in range(10):
                if k == i or k == j: continue
                # Check if (vals[u][i], vals[u][j]) uniquely determines vals[u][k]
                mp = {}
                ok = True
                for v in vals:
                    key = (v[i], v[j])
                    if key in mp and mp[key] != v[k]:
                        ok = False; break
                    mp[key] = v[k]
                if ok:
                    det_ks.append(k)
            inter = len(set(labels[i]) & set(labels[j]))
            if inter == 2:
                Q = set(labels[i]) | set(labels[j])
                expected = [k for k in range(10) if k not in (i, j) and set(labels[k]).issubset(Q)]
                if sorted(det_ks) != sorted(expected):
                    dep_matches = False
            else:
                if det_ks:
                    dep_matches = False
    print(f"H^(3)(F_{q}): |U|={len(cands)}, pencil_sizes={[len(p) for p in pencils[:3]]}, cross_pencil_disjoint={cross_disjoint}, func_dep_exact_J53={dep_matches}")

if __name__ == "__main__":
    check_X36_F7_gale_detail()
    for q in (7, 8, 9):
        check_H3_structure(q)
