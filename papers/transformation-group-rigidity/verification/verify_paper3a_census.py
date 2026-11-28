"""Deterministic finite census bundle for Paper III-A:
Universal Combinatorial Rigidity of Forgetful-Map and Outlier-Consistency Graphs
on Transformation-Group Configuration Spaces.

Computes exact finite automorphism-group orders via nauty (dreadnaut) for:
1. Labeled f=1, n=5 groups: S_3 (720), C_7 (720), D_4 (960), Q_8 (2880).
2. r=2 outlier-consistency graphs (f=1, n=5): C_7 (720), D_4 (960), Q_8 (2880).
3. Unlabeled finite examples: C_13 (n=5, |Aut|=12), AGL(1,17) (n=6, |Aut|=1).
4. Non-transitive free action: C_3 on 6 points (2 orbits, f=1, n=5, |Aut|=1440).

Note: several of these small finite instances lie below the sufficient asymptotic
cutoffs of the general theorems and illustrate that rigidity already holds at
small orders.

Replay (working directory verification/):
  nix-shell -p nauty python3 --run 'python3 verify_paper3a_census.py --check verify_paper3a_census.json'
"""
import argparse, hashlib, json, math, re, subprocess, sys
from itertools import combinations, permutations

def nauty_aut_order(num_v, adj):
    lines = [f"n={num_v} g"]
    for u in range(num_v):
        lines.append(f"{u}: {' '.join(str(v) for v in sorted(adj[u]))};")
    lines += ["x", "q"]
    proc = subprocess.run(["dreadnaut"], input="\n".join(lines) + "\n", text=True, capture_output=True, check=True)
    m = re.search(r"grpsize=([0-9.eE+]+)", proc.stdout)
    assert m, proc.stdout
    s = m.group(1)
    try:
        f = float(s)
        if f < 1e18: return int(round(f))
    except Exception:
        pass
    return s

def build_groups():
    s3 = list(permutations([0,1,2])); s3i = {p:i for i,p in enumerate(s3)}
    s3m = [[s3i[tuple(p[q[k]] for k in range(3))] for q in s3] for p in s3]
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
    return [("S_3", s3m, 6), ("C_7", c7m, 6), ("D_4", d4m, 8), ("Q_8", q8m, 24)]

def run_f1_r(name, mul, aut_g, n=5, r=1):
    m = len(mul)
    inv = [next(b for b in range(m) if mul[a][b] == 0) for a in range(m)]
    verts = list(permutations(range(1, m), n - 1))
    N = len(verts)
    adj = [set() for _ in range(N)]
    for S in combinations(range(n), r):
        keep = [i for i in range(n) if i not in S]
        bkt = {}
        for idx, v in enumerate(verts):
            full = (0,) + v
            kept = [full[i] for i in keep]
            ik0 = inv[kept[0]]
            key = tuple(mul[ik0][x] for x in kept[1:])
            bkt.setdefault(key, []).append(idx)
        for fib in bkt.values():
            for i in range(len(fib)):
                u = fib[i]
                for j in range(i + 1, len(fib)):
                    w = fib[j]; adj[u].add(w); adj[w].add(u)
    aut = nauty_aut_order(N, adj)
    expected = math.factorial(n) * aut_g
    assert aut == expected
    return dict(group=name, order=m, n=n, r=r, vertices=N,
                edges=sum(len(a) for a in adj)//2, aut=aut, expected=expected)

def verify_unlabeled_and_nontransitive():
    def run_unlab(name, m, G, n, exp):
        cmap, orbs = {}, []
        for c in combinations(range(m), n):
            fs = frozenset(c)
            if fs in cmap: continue
            oid = len(orbs); orbs.append(c)
            for g in G: cmap[frozenset(g[x] for x in c)] = oid
        N = len(orbs); sc, fibs = {}, {}
        for oid, c in enumerate(orbs):
            for r in range(n):
                sub = frozenset(c[:r] + c[r+1:])
                if sub not in sc:
                    sid = len(sc)
                    for g in G: sc[frozenset(g[x] for x in sub)] = sid
                fibs.setdefault(sc[sub], set()).add(oid)
        adj = [set() for _ in range(N)]
        for f in fibs.values():
            fl = list(f)
            for i in range(len(fl)):
                for j in range(i+1, len(fl)): adj[fl[i]].add(fl[j]); adj[fl[j]].add(fl[i])
        aut = nauty_aut_order(N, adj)
        assert aut == exp
        return dict(name=name, m=m, n=n, vertices=N, edges=sum(len(a) for a in adj)//2, aut=aut)

    c13 = [tuple((x+a)%13 for x in range(13)) for a in range(13)]
    agl17 = [tuple((a*x+b)%17 for x in range(17)) for a in range(1,17) for b in range(17)]
    unlab = [run_unlab("C_13", 13, c13, 5, 12), run_unlab("AGL(1,17)", 17, agl17, 6, 1)]

    c3 = [(0,1,2,3,4,5), (1,2,0,4,5,3), (2,0,1,5,3,4)]
    oid_m, reps = {}, []
    for t in permutations(range(6), 5):
        if t in oid_m: continue
        oid = len(reps); reps.append(t)
        for g in c3: oid_m[tuple(g[x] for x in t)] = oid
    N = len(reps); adj = [set() for _ in range(N)]
    for i in range(5):
        sid_m, fibs = {}, {}
        for oid, t in enumerate(reps):
            sub = t[:i] + t[i+1:]
            if sub not in sid_m:
                sid = len(sid_m)
                for g in c3: sid_m[tuple(g[x] for x in sub)] = sid
            fibs.setdefault(sid_m[sub], []).append(oid)
        for fib in fibs.values():
            for a in range(len(fib)):
                for b in range(a+1, len(fib)): adj[fib[a]].add(fib[b]); adj[fib[b]].add(fib[a])
    aut_nt = nauty_aut_order(N, adj)
    assert aut_nt == 1440
    return dict(unlabeled=unlab, nontransitive_C3_6pts=dict(vertices=N, aut=aut_nt, expected=1440))

def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--out"); g.add_argument("--check")
    args = ap.parse_args()
    groups = build_groups()
    data = dict(
        schema="transformation-group-rigidity/2",
        f1_r1_groups=[run_f1_r(name, mul, aut_g, n=5, r=1) for (name, mul, aut_g) in groups],
        f1_r2_groups=[run_f1_r(name, mul, aut_g, n=5, r=2) for (name, mul, aut_g) in groups if name != "S_3"],
        unlabeled_and_nontransitive=verify_unlabeled_and_nontransitive(),
    )
    payload = json.dumps(data, sort_keys=True, indent=1) + "\n"
    if args.out:
        with open(args.out, "w") as fh: fh.write(payload)
    else:
        with open(args.check) as fh:
            if fh.read() != payload:
                print("DRIFT"); sys.exit(1)
    print("OK", hashlib.sha256(payload.encode()).hexdigest())

if __name__ == "__main__":
    main()
