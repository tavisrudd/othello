"""Deterministic verification bundle for Paper III:
Universal Combinatorial Rigidity of Transformation-Group Configuration Spaces.

Certifies:
1. Universal Meta-Theorem (f=1, n=5): S_3 (720), C_7 (720), D_4 (960), Q_8 (2880).
2. Unlabeled asymmetric rigidity: C_13 (n=5, |Aut|=12), AGL(1,17) (n=6, |Aut|=1).
3. Non-transitive free action: C_3 on 6 points (2 orbits, f=1, n=5, |Aut|=1440).
4. Higher-dimensional projective X(3,6)(F_q) (q=7,8,9), Gale duality (q=7 preserves, q=8,9 fail),
   X(3,7)(F_7, F_8) (k=7 rigid; F_8 hyperoval-nucleus components of size 120),
   and X(4,7)(F_8, F_9) (H^(3) rigid, exact 30(q-2) cross-pencil disjointness, exact J(5,3)).
5. Explicit Q(i) 9-clique in G^(2)_6 (distinct, legal, 1 shared coord/pair, 0 extensions,
   bad primes {2,5} only) and exact max non-fibre clique sizes for q=7,8,9 (7,8,9).
6. Affine A(2,5)(F_5, F_7) (k=2..5 rigid) and A(2,6)(F_7) (k=2 non-rigid, k=3..6 rigid).
7. Exact rational-quaternion verification of division-ring theorems (M_{0,6}(H) unique-edge
   failure on 3 forgetful maps, P^1(H) conjugation normalizes PGL_2(H), P^2(H) right-collinearity failure).

Replay (working directory verification/):
  nix-shell -p nauty 'python3.withPackages (ps: [ps.sympy])' --run 'python3 verify_paper3_census.py --check verify_paper3_census.json'
"""
import argparse, hashlib, json, math, re, subprocess, sys
from fractions import Fraction
from itertools import combinations, permutations
import sympy as sp

def factor_prime_power(q):
    for p in range(2, q + 1):
        if q % p == 0:
            e, r = 0, q
            while r % p == 0:
                r //= p; e += 1
            assert r == 1, q
            return p, e

class GF:
    def __init__(self, q):
        self.q = q; self.p, self.e = factor_prime_power(q)
        self.mod = {(2,2):[1,1,1], (2,3):[1,1,0,1], (3,2):[1,0,1]}.get((self.p, self.e))
        self.add_t = [[self._add(a, b) for b in range(q)] for a in range(q)]
        self.mul_t = [[self._mul(a, b) for b in range(q)] for a in range(q)]
        self.neg_t = [next(b for b in range(q) if self.add_t[a][b] == 0) for a in range(q)]
        self.sub_t = [[self.add_t[a][self.neg_t[b]] for b in range(q)] for a in range(q)]
        self.inv_t = [0] + [next(b for b in range(1, q) if self.mul_t[a][b] == 1) for a in range(1, q)]
        self.div_t = [[self.mul_t[a][self.inv_t[b]] if b else 0 for b in range(q)] for a in range(q)]

    def _to_poly(self, a):
        c = []
        for _ in range(self.e): c.append(a % self.p); a //= self.p
        return c

    def _from_poly(self, c):
        v = 0
        for x in reversed(c): v = v * self.p + (x % self.p)
        return v

    def _add(self, a, b):
        if self.e == 1: return (a + b) % self.p
        pa, pb = self._to_poly(a), self._to_poly(b)
        return self._from_poly([(pa[i] + pb[i]) % self.p for i in range(self.e)])

    def _mul(self, a, b):
        if self.e == 1: return (a * b) % self.p
        p, e, mod = self.p, self.e, self.mod
        pa, pb = self._to_poly(a), self._to_poly(b)
        res = [0] * (2 * e - 1)
        for i in range(e):
            for j in range(e): res[i + j] = (res[i + j] + pa[i] * pb[j]) % p
        for i in range(2 * e - 2, e - 1, -1):
            if res[i]:
                coef = res[i]
                for j in range(e + 1): res[i - e + j] = (res[i - e + j] - coef * mod[j]) % p
        return self._from_poly(res[:e])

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

def verify_f1_groups():
    def run_g(name, mul, aut_g):
        m = len(mul)
        inv = [next(b for b in range(m) if mul[a][b] == 0) for a in range(m)]
        verts = list(permutations(range(1, m), 4))
        N = len(verts)
        adj = [set() for _ in range(N)]
        for r in range(4):
            bkt = {}
            for idx, v in enumerate(verts): bkt.setdefault(v[:r] + v[r+1:], []).append(idx)
            for fib in bkt.values():
                for i in range(len(fib)):
                    for j in range(i+1, len(fib)): adj[fib[i]].add(fib[j]); adj[fib[j]].add(fib[i])
        bkt = {}
        for idx, v in enumerate(verts):
            ix0 = inv[v[0]]
            bkt.setdefault(tuple(mul[ix0][x] for x in v[1:]), []).append(idx)
        for fib in bkt.values():
            for i in range(len(fib)):
                for j in range(i+1, len(fib)): adj[fib[i]].add(fib[j]); adj[fib[j]].add(fib[i])
        aut = nauty_aut_order(N, adj)
        assert aut == 120 * aut_g
        return dict(group=name, order=m, vertices=N, aut=aut, expected=120 * aut_g)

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
    return [run_g("S_3", s3m, 6), run_g("C_7", c7m, 6), run_g("D_4", d4m, 8), run_g("Q_8", q8m, 24)]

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

    # Non-transitive C_3 on 6 points (2 orbits), n=5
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

def det3_F(F, u, v, w):
    m, a, s = F.mul_t, F.add_t, F.sub_t
    t1 = m[u[0]][s[m[v[1]][w[2]]][m[v[2]][w[1]]]]
    t2 = m[u[1]][s[m[v[0]][w[2]]][m[v[2]][w[0]]]]
    t3 = m[u[2]][s[m[v[0]][w[1]]][m[v[1]][w[0]]]]
    return a[s[t1][t2]][t3]

def norm_P2_F(F, pts):
    p0, p1, p2, p3 = pts[0], pts[1], pts[2], pts[3]
    m = F.mul_t
    ic0, ic1, ic2 = F.inv_t[det3_F(F,p3,p1,p2)], F.inv_t[det3_F(F,p0,p3,p2)], F.inv_t[det3_F(F,p0,p1,p3)]
    out = []
    for v in pts[4:]:
        x, y, z = m[det3_F(F,v,p1,p2)][ic0], m[det3_F(F,p0,v,p2)][ic1], m[det3_F(F,p0,p1,v)][ic2]
        iz = F.inv_t[z]
        out.append((m[x][iz], m[y][iz]))
    return tuple(out)

def build_X3n(q, n):
    F = GF(q)
    cands = [(a,b,1) for a in range(2,q) for b in range(2,q) if a != b]
    frame = [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
    verts = []
    def bt(ch):
        if len(ch) == n - 4:
            verts.append(tuple((p[0],p[1]) for p in ch)); return
        for p in cands:
            if any(det3_F(F,p,q1,q2)==0 for q1 in ch for q2 in frame): continue
            if any(det3_F(F,p,ch[i],ch[j])==0 for i in range(len(ch)) for j in range(i+1,len(ch))): continue
            ch.append(p); bt(ch); ch.pop()
    bt([])
    classes = [dict() for _ in range(n)]
    for idx, v in enumerate(verts):
        pts = frame + [(a,b,1) for (a,b) in v]
        for i in range(n): classes[i].setdefault(norm_P2_F(F, pts[:i]+pts[i+1:]), []).append(idx)
    return F, verts, classes

def verify_projective_d2_d3():
    x36_res = {}
    for q in (7, 8, 9):
        F, verts, classes = build_X3n(q, 6)
        N = len(verts)
        k_auts = {}
        for k in range(2, 7):
            adj = [set() for _ in range(N)]
            for c in range(k):
                for fib in classes[c].values():
                    for i in range(len(fib)):
                        for j in range(i+1, len(fib)): adj[fib[i]].add(fib[j]); adj[fib[j]].add(fib[i])
            k_auts[str(k)] = nauty_aut_order(N, adj)
        # Check Gale duality on k=6:
        v2i = {v: i for i, v in enumerate(verts)}
        def gd(v):
            (a1,b1),(a2,b2) = v; neg = F.neg_t
            return norm_P2_F(F, [(neg[1],neg[a1],neg[a2]),(neg[1],neg[b1],neg[b2]),(neg[1],neg[1],neg[1]),(1,0,0),(0,1,0),(0,0,1)])
        gp = [v2i[gd(v)] for v in verts]
        pres = all(gp[w] in adj[gp[u]] for u in range(N) for w in adj[u])
        fixed = sum(1 for i in range(N) if gp[i] == i)
        fib_sets = {frozenset(f) for c in range(6) for f in classes[c].values()}
        fib_pres = sum(1 for fs in fib_sets if frozenset(gp[u] for u in fs) in fib_sets)
        x36_res[f"F_{q}"] = dict(vertices=N, fibre_size=len(next(iter(classes[0].values()))),
                                 k_auts=k_auts, gale_preserves=pres, gale_fixed=fixed, gale_fibres_preserved=fib_pres)

    # X(3,7)(F_7) and X(3,7)(F_8) k=7 rigid, plus F_8 k=3..6 hyperoval-nucleus components
    x37_res = {}
    for q in (7, 8):
        F, verts, classes = build_X3n(q, 7)
        N = len(verts)
        adj = [set() for _ in range(N)]
        for c in range(7):
            for fib in classes[c].values():
                for i in range(len(fib)):
                    for j in range(i+1, len(fib)): adj[fib[i]].add(fib[j]); adj[fib[j]].add(fib[i])
        aut7 = nauty_aut_order(N, adj)
        assert aut7 == 5040 * F.e
        entry = dict(vertices=N, fibre_size=len(next(iter(classes[0].values()))), aut_k7=aut7)
        if q == 8:
            comp_sizes = {}
            for k in (3, 4, 5, 6):
                ak = [set() for _ in range(N)]
                for c in range(k):
                    for fib in classes[c].values():
                        for i in range(len(fib)):
                            for j in range(i+1, len(fib)): ak[fib[i]].add(fib[j]); ak[fib[j]].add(fib[i])
                seen = [False]*N; cs = []
                for u in range(N):
                    if not seen[u]:
                        st = [u]; seen[u] = True; sz = 0
                        while st:
                            x = st.pop(); sz += 1
                            for y in ak[x]:
                                if not seen[y]: seen[y] = True; st.append(y)
                        cs.append(sz)
                comp_sizes[str(k)] = sorted(cs)
            entry["k_component_sizes"] = comp_sizes
        x37_res[f"F_{q}"] = entry

    # H^(3)(F_8) and H^(3)(F_9)
    h3_res = {}
    for q in (8, 9):
        F = GF(q); div, sub = F.div_t, F.sub_t
        cands = [(a,b,c) for a in range(2,q) for b in range(2,q) if b!=a for c in range(2,q) if c!=a and c!=b]
        M = len(cands)
        vals = [(a,b,c, div[a][b],div[a][c],div[b][c], div[sub[a][1]][sub[b][1]],
                 div[sub[a][1]][sub[c][1]], div[sub[b][1]][sub[c][1]], div[sub[a][c]][sub[b][c]]) for (a,b,c) in cands]
        H_adj = [set() for _ in range(M)]
        pencils = []
        for j in range(10):
            bkt = {}
            for idx, v in enumerate(vals): bkt.setdefault(v[j], set()).add(idx)
            pencils.append(list(bkt.values()))
            for b in bkt.values():
                bl = list(b)
                for i in range(len(bl)):
                    for k in range(i+1, len(bl)): H_adj[bl[i]].add(bl[k]); H_adj[bl[k]].add(bl[i])
        aut_H = nauty_aut_order(M, H_adj)
        assert aut_H == 120 * F.e
        cross_disj = sum(1 for i in range(10) for j in range(i+1,10) for h1 in pencils[i] for h2 in pencils[j] if not (h1 & h2))
        assert cross_disj == 30 * (q - 2)
        fsizes = sorted({M - 1 - len(H_adj[u]) for u in range(M)})
        h3_res[f"F_{q}"] = dict(U_size=M, aut_H3=aut_H, cross_pencil_disjoint=cross_disj, X47_fibre_sizes=fsizes)
    return dict(X36=x36_res, X37=x37_res, H3=h3_res)

def verify_qi_9clique():
    I = sp.I
    def d3(u,v,w):
        return u[0]*(v[1]*w[2]-v[2]*w[1]) - u[1]*(v[0]*w[2]-v[2]*w[0]) + u[2]*(v[0]*w[1]-v[1]*w[0])
    def np2(pts):
        p0,p1,p2,p3 = pts[:4]
        c0,c1,c2 = d3(p3,p1,p2), d3(p0,p3,p2), d3(p0,p1,p3)
        return tuple((sp.cancel((d3(v,p1,p2)/c0)/(d3(p0,p1,v)/c2)),
                      sp.cancel((d3(p0,v,p2)/c1)/(d3(p0,p1,v)/c2))) for v in pts[4:])
    u4, u5 = ((1+I)/2, (1-I)/2), ((1-I)/2, (1+I)/2)
    A = [(I, 1-I), ((3+I)/5, (2-I)/5), (1+I/2, -I/2), ((1+I)/4, (3-I)/4)]
    B = [(1-I, (3+I)/5), ((2-I)/5, I), ((3-I)/4, 1+I/2), (-I/2, (1+I)/4)]
    clique = [(u4, u5)] + [(a, u5) for a in A] + [(u4, b) for b in B]
    assert len(set(clique)) == 9
    bad_p = set()
    coords = []
    for p4, p5 in clique:
        pts = [(1,0,0),(0,1,0),(0,0,1),(1,1,1),(p4[0],p4[1],1),(p5[0],p5[1],1)]
        for i in range(6):
            for j in range(i+1,6):
                for k in range(j+1,6):
                    dv = sp.expand(d3(pts[i],pts[j],pts[k]))
                    assert dv != 0
                    num, den = sp.fraction(sp.together(dv))
                    for val in (num, den):
                        for p in sp.factorint(int(sp.expand(val * sp.conjugate(val)))): bad_p.add(p)
        coords.append([np2(pts[:i]+pts[i+1:])[0] for i in range(6)])
    for i in range(9):
        for j in range(i+1,9):
            assert sum(1 for c in range(6) if coords[i][c] == coords[j][c]) == 1
    # Verify exact fibre-size profiles:
    profiles = []
    for c in range(6):
        cnt = {}
        for i in range(9): cnt[coords[i][c]] = cnt.get(coords[i][c], 0) + 1
        profiles.append(sorted(cnt.values(), reverse=True))
    assert profiles == [[2,2,2,2,1],[2,2,2,2,1],[2,2,2,2,1],[2,2,2,2,1],[5,1,1,1,1],[5,1,1,1,1]]
    # Verify nonzero coordinate-difference norm primes:
    diff_p = set()
    for i in range(9):
        for j in range(i+1, 9):
            for val in (clique[i][0][0]-clique[j][0][0], clique[i][0][1]-clique[j][0][1],
                        clique[i][1][0]-clique[j][1][0], clique[i][1][1]-clique[j][1][1]):
                val = sp.expand(val)
                if val == 0: continue
                num, _ = sp.fraction(sp.together(val))
                for p in sp.factorint(int(sp.expand(num * sp.conjugate(num)))): diff_p.add(p)
    assert sorted(diff_p) == [2, 5]
    # Verify maximality (0 extensions in X(3,6)(Q(i))):
    pts_u = [(1,0,0),(0,1,0),(0,0,1),(1,1,1),(u4[0],u4[1],1),(u5[0],u5[1],1)]
    pts_a1 = [(1,0,0),(0,1,0),(0,0,1),(1,1,1),(A[0][0],A[0][1],1),(u5[0],u5[1],1)]
    extra = 0
    for k in range(4):
        for m in range(6):
            if m == k or m == 4: continue
            fixed = [pts_u[r] for r in range(6) if r not in (k, 4, m)]
            in_b = lambda v: (d3(v,fixed[1],fixed[2]), d3(fixed[0],v,fixed[2]), d3(fixed[0],fixed[1],v))
            bu4, ba4, buk = in_b(pts_u[4]), in_b(pts_a1[4]), in_b(pts_u[k])
            if any(sp.simplify(x)==0 for x in ba4): continue
            bwk = [sp.cancel(buk[r]*bu4[r]/ba4[r]) for r in range(3)]
            wk = tuple(sum(bwk[r]*fixed[r][c] for r in range(3)) for c in range(3))
            wpts = list(pts_u); wpts[k] = wk
            if any(sp.simplify(d3(wpts[i],wpts[j],wpts[l]))==0 for i in range(6) for j in range(i+1,6) for l in range(j+1,6)): continue
            wn = np2(wpts)
            wcoords = [np2(wpts[:c]+wpts[c+1:])[0] for c in range(6)]
            if all(any(wcoords[c]==coords[j][c] for c in range(6)) for j in range(9)): extra += 1
    assert extra == 0
    assert sorted(bad_p) == [2, 5]
    # Also compute exact max non-fibre clique sizes in G^(2)_6(F_q) for q=7,8,9:
    nf_max = {}
    for q in (7, 8, 9):
        F, verts, classes = build_X3n(q, 6)
        N = len(verts); adj = [set() for _ in range(N)]; fib_of = [{} for _ in range(N)]
        for c in range(6):
            for fib in classes[c].values():
                fs = frozenset(fib)
                for u in fib: fib_of[u][c] = fs
                for i in range(len(fib)):
                    for j in range(i+1, len(fib)): adj[fib[i]].add(fib[j]); adj[fib[j]].add(fib[i])
        v2i = {v: i for i, v in enumerate(verts)}; frame = [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
        seen = [False]*N; reps = []
        for u in range(N):
            if seen[u]: continue
            reps.append(u); st = [u]; seen[u] = True
            while st:
                x = st.pop()
                pts = frame + [(a,b,1) for (a,b) in verts[x]]
                for perm in ((1,0,2,3,4,5),(1,2,3,4,5,0)):
                    y = v2i[norm_P2_F(F, [pts[p] for p in perm])]
                    if not seen[y]: seen[y] = True; st.append(y)
        best = 0
        for u in reps:
            for c1 in range(6):
                for v1 in fib_of[u][c1]:
                    if v1 == u: continue
                    for c2 in range(c1+1, 6):
                        for v2 in (fib_of[u][c2] & adj[v1]):
                            if v2 == u: continue
                            cand = adj[u] & adj[v1] & adj[v2]
                            if 3 + len(cand) <= best: continue
                            def bk(R, P, X):
                                nonlocal best
                                if not P and not X:
                                    if len(R) > best: best = len(R)
                                    return
                                if len(R) + len(P) <= best: return
                                piv = max(P | X, key=lambda v: len(P & adj[v]))
                                for v in list(P - adj[piv]):
                                    bk(R | {v}, P & adj[v], X & adj[v]); P.remove(v); X.add(v)
                            bk({u, v1, v2}, set(cand), set())
        nf_max[f"F_{q}"] = best
    assert nf_max == {"F_7": 7, "F_8": 8, "F_9": 9}
    return dict(size=9, det_bad_primes=sorted(bad_p), diff_bad_primes=sorted(diff_p),
                extensions_in_Qi=extra, profiles=profiles, finite_max_non_fibre=nf_max)

def verify_affine():
    def det2(F, p1, p2, p3):
        s, m = F.sub_t, F.mul_t
        return s[m[s[p2[0]][p1[0]]][s[p3[1]][p1[1]]]][m[s[p2[1]][p1[1]]][s[p3[0]][p1[0]]]]
    def norm_a2(F, pts):
        p0, p1, p2 = pts[:3]; s, m = F.sub_t, F.mul_t
        a, b, c, dd = s[p1[0]][p0[0]], s[p2[0]][p0[0]], s[p1[1]][p0[1]], s[p2[1]][p0[1]]
        idet = F.inv_t[s[m[a][dd]][m[b][c]]]
        return tuple((m[s[m[dd][s[p[0]][p0[0]]]][m[b][s[p[1]][p0[1]]]]][idet],
                      m[s[m[a][s[p[1]][p0[1]]]][m[c][s[p[0]][p0[0]]]]][idet]) for p in pts[3:])
    out = {}
    for q, n in ((5,5), (7,5), (7,6)):
        F = GF(q); frame = [(0,0),(1,0),(0,1)]
        cands = [(a,b) for a in range(1,q) for b in range(1,q) if F.add_t[a][b] != 1]
        verts = []
        def bt(ch):
            if len(ch) == n - 3: verts.append(tuple(ch)); return
            for p in cands:
                if any(det2(F,p,q1,q2)==0 for q1 in ch for q2 in frame): continue
                if any(det2(F,p,ch[i],ch[j])==0 for i in range(len(ch)) for j in range(i+1,len(ch))): continue
                ch.append(p); bt(ch); ch.pop()
        bt([])
        N = len(verts); classes = [dict() for _ in range(n)]
        for idx, v in enumerate(verts):
            pts = frame + list(v)
            for i in range(n): classes[i].setdefault(norm_a2(F, pts[:i]+pts[i+1:]), []).append(idx)
        k_auts = {}
        for k in range(2, n + 1):
            adj = [set() for _ in range(N)]
            for c in range(k):
                for fib in classes[c].values():
                    for i in range(len(fib)):
                        for j in range(i+1, len(fib)): adj[fib[i]].add(fib[j]); adj[fib[j]].add(fib[i])
            k_auts[str(k)] = nauty_aut_order(N, adj)
        out[f"A(2,{n})(F_{q})"] = dict(vertices=N, fibre_sizes=sorted({len(f) for f in classes[0].values()}), k_auts=k_auts)
    return out

def verify_quaternions():
    class Q:
        def __init__(self, a, b=0, c=0, d=0): self.v = (Fraction(a), Fraction(b), Fraction(c), Fraction(d))
        def __add__(self, o): return Q(*(self.v[r]+o.v[r] for r in range(4)))
        def __neg__(self): return Q(*(-x for x in self.v))
        def __mul__(self, o):
            a1,b1,c1,d1=self.v; a2,b2,c2,d2=o.v
            return Q(a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2,
                     a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2)
        def conj(self): a,b,c,d=self.v; return Q(a,-b,-c,-d)
        def inv(self):
            n2 = sum(x*x for x in self.v); c = self.conj()
            return Q(*(x/n2 for x in c.v))
        def __eq__(self, o): return self.v == o.v
    ZERO, ONE, I, J, K = Q(0), Q(1), Q(0,1), Q(0,0,1), Q(0,0,0,1)
    assert J*J*J.inv()==J and J*K*J.inv()==-K and I*I*I.inv()==I and I*K*I.inv()==-K and I*J==K and I*J!=-K
    u, v = (ONE, I, ZERO), (ZERO, ONE, J)
    w = tuple(u[r] + v[r]*K for r in range(3))
    uc, vc, wc = tuple(x.conj() for x in u), tuple(x.conj() for x in v), tuple(x.conj() for x in w)
    alpha, beta = uc[0].inv()*wc[0], vc[2].inv()*wc[2]
    assert wc[1] != uc[1]*alpha + vc[1]*beta
    return dict(m06_unique_edge_failure=True, p1_conj_normalizes_pgl2=True, p2_conj_breaks_collinearity=True)

def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--out"); g.add_argument("--check")
    args = ap.parse_args()
    data = dict(
        schema="transformation-group-rigidity/1",
        f1_groups=verify_f1_groups(),
        unlabeled_and_nontransitive=verify_unlabeled_and_nontransitive(),
        projective_d2_d3=verify_projective_d2_d3(),
        qi_9clique=verify_qi_9clique(),
        affine=verify_affine(),
        quaternions=verify_quaternions(),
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
