import sys, json
sys.argv = sys.argv[:1] + ["/home/tavis/src/othello/notes/C1404", "7"]
src = sys.argv[1]
exec(open("orbits.py").read().split("for g_ in gens:")[0])
parent = list(range(len(states)))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
for g_ in gens:
    pi, e = eps_of(g_)
    assert check_aut(pi, e)
    W = act(pi, e, S)
    for i, w in enumerate(W):
        a, b = find(i), find(key[tuple(w)])
        if a != b: parent[a] = b
# line unions: N is union of 3 lines of one direction; lines of direction v: {x : x - t v}
def is_line_union(N):
    Ns = {els[i] for i in N}
    for v in els:
        if v == (0, 0): continue
        cls = {}
        for x in els:
            # coset of the F_p-line through 0 spanned by v
            key_ = min(((x[0] + t * v[0]) % p, (x[1] + t * v[1]) % p) for t in range(p))
            cls.setdefault(key_, set()).add(x)
        if all(c <= Ns or not (c & Ns) for c in cls.values()):
            return True
    return False
from collections import Counter
cnt = Counter()
for i, N in enumerate(d["negative_sets"]):
    cnt[(find(i), is_line_union(N))] += 1
sizes = Counter(find(i) for i in range(len(states)))
for (r, lu), c in sorted(cnt.items(), key=lambda t: sizes[t[0][0]]):
    print("orbit size", sizes[r], "line-union" if lu else "other", c)
# carry family per C1404 definition: line counts affine permutation on exactly 3 square directions, constant on the rest
dirs = []
seen = set()
for dv in sorted(sq):
    k_ = min(((dv[0] * t) % p, (dv[1] * t) % p) for t in range(1, p))
    if k_ not in seen:
        seen.add(k_); dirs.append(dv)
assert len(dirs) == (p + 1) // 2
cc = Counter()
for i, N in enumerate(d["negative_sets"]):
    kinds = []
    for dv in dirs:
        phi = [(dv[1] * e[0] - dv[0] * e[1]) % p for e in els]
        cn = Counter(phi[j] for j in N)
        vals = [cn.get(u, 0) for u in range(p)]
        if sorted(vals) == list(range(p)):
            a = (vals[1] - vals[0]) % p
            kinds.append("aff" if all(vals[u] == (vals[0] + a * u) % p for u in range(p)) else "perm")
        elif len(set(vals)) == 1: kinds.append("const")
        elif sorted(set(vals)) == [0, p]: kinds.append("lines")
        else: kinds.append("other")
    k = Counter(kinds)
    fam = "lines" if (k["lines"] == 1 and k["const"] == len(dirs) - 1) else ("carry" if (k["aff"] == 3 and k["const"] == len(dirs) - 3) else "other")
    cc[(sizes[find(i)], fam)] += 1
print(sorted(cc.items()))
