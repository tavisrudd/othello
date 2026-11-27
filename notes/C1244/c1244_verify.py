#!/usr/bin/env python3
"""C1244: exact checks of the C1223 audit claims for continuation-graph-rigidity.

Independent of papers/continuation-graph-rigidity/verification (no imports from it).
Sections of the certificate:
  fields         GF(q) models used (irreducible polynomial, primitive element)
  algebra        number of tuples (alpha,beta,gamma,delta) of permutations of D solving
                 (mult)+(shift), computed as a colour-preserving automorphism group order
                 with nauty (dreadnaut); plus the cyclic exponent check (1-z)^m+z^n=1
  aut            |Aut(G_K)| by nauty; ambient S4 x C_e closure size; equality flag
  geometric      G_K rebuilt from raw projective incidence for a frame in the audit's
                 affine position; certified isomorphic to the normal form by the recognizer
  cliques        maximum size of a clique not contained in a tangent trace; number of
                 such 5-cliques; audit item-2 explicit 5-point construction success count
  threshold      local common-neighbour separation (audit item 3.1)
  coverage       traces hit by the audit's literal scheme vs the corrected scheme
  recognition    corrected O(n^2) recognizer (supplied field and fieldless) on relabelled
                 frame graphs (accept + certified) and on degree-preserving 2-switches (reject)
  fieldless      identifiability: number of h in Aut(F^*) with s_h(x)=h(1-x) a field "1-x"

Usage:  python3 c1244_verify.py --out c1244_certificate.json
        python3 c1244_verify.py --check c1244_certificate.json
Requires dreadnaut (nauty) on PATH.
"""
import argparse, hashlib, itertools, json, random, re, subprocess, sys
from math import gcd

QS = [4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 32]

# ---------------------------------------------------------------- finite fields
def factor_pp(q):
    for p in range(2, q + 1):
        if q % p == 0:
            e, r = 0, q
            while r % p == 0:
                r //= p; e += 1
            assert r == 1, "not a prime power"
            return p, e

class GF:
    def __init__(self, q):
        self.q = q
        self.p, self.e = factor_pp(q)
        p, e = self.p, self.e
        def to_vec(a):
            v = []
            for _ in range(e):
                v.append(a % p); a //= p
            return v
        def to_int(v):
            return sum(c * p**i for i, c in enumerate(v))
        self.to_vec, self.to_int = to_vec, to_int
        # smallest monic irreducible of degree e (by integer code of lower coeffs)
        self.poly = None
        if e == 1:
            self.poly = [0, 1]
        else:
            for code in range(p**e):
                low = to_vec(code)
                f = low + [1]
                if self._irreducible(f):
                    self.poly = f; break
        assert self.poly is not None
        self.add = [[to_int([(x + y) % p for x, y in zip(to_vec(a), to_vec(b))]) for b in range(q)] for a in range(q)]
        self.mul = [[self._mulint(a, b) for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(1, q) if self.mul[a][b] == 1) for a in range(1, q)]
        self.one = 1
        # primitive element: smallest of order q-1
        self.prim = next(g for g in range(1, q) if self.order(g) == q - 1)
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]

    def _polymulmod(self, a, b, f):
        p = self.p
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
        d = len(f) - 1
        for k in range(len(r) - 1, d - 1, -1):
            c = r[k]
            if c:
                for i in range(d + 1):
                    r[k - d + i] = (r[k - d + i] - c * f[i]) % p
        r = r[:d] + [0] * max(0, d - len(r))
        return r[:d]

    def _irreducible(self, f):
        # brute force: no root-free factorisation needed for e<=3; check all monic divisors deg<=e/2
        p, e = self.p, len(f) - 1
        for d in range(1, e // 2 + 1):
            for code in range(p**d):
                g = [(code // p**i) % p for i in range(d)] + [1]
                # polynomial remainder f mod g
                r = list(f)
                for k in range(len(r) - 1, d - 1, -1):
                    c = r[k]
                    if c:
                        for i in range(d + 1):
                            r[k - d + i] = (r[k - d + i] - c * g[i]) % p
                if all(x == 0 for x in r[:d]):
                    return False
        return True

    def _mulint(self, a, b):
        if self.e == 1:
            return (a * b) % self.p
        return self.to_int(self._polymulmod(self.to_vec(a), self.to_vec(b), self.poly))

    def order(self, g):
        x, k = g, 1
        while x != 1:
            x = self.mul[x][g]; k += 1
        return k

    def div(self, a, b):
        return self.mul[a][self.inv[b]]

    def pw(self, a, m):
        r = 1
        for _ in range(m):
            r = self.mul[r][a]
        return r

    def frob(self, a):
        return self.pw(a, self.p)

# ---------------------------------------------------------------- normal-form graph
def normal_form(F):
    q = F.q
    D = [x for x in range(q) if x not in (0, 1)]
    verts = [(x, y) for x in D for y in D if x != y]
    def word(v):
        x, y = v
        return (x, y, F.div(x, y), F.div(F.sub[x][1], F.sub[y][1]))
    words = [word(v) for v in verts]
    assert len(set(words)) == len(words)
    n = len(verts)
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            agree = sum(1 for a, b in zip(words[i], words[j]) if a == b)
            assert agree <= 1
            if agree == 1:
                adj[i] |= 1 << j; adj[j] |= 1 << i
    return D, verts, words, adj

def nbrs(adj, i):
    a, out = adj[i], []
    while a:
        b = a & -a
        out.append(b.bit_length() - 1); a ^= b
    return out

def popcount(x):
    return bin(x).count("1")

# ---------------------------------------------------------------- nauty
def dreadnaut_grpsize(n, adjlists, partition=None):
    lines = ["n=%d g" % n]
    for i in range(n):
        lines.append(" ".join(str(j) for j in adjlists[i]) + (";" if i < n - 1 else "."))
    cmd = "-a -m\n" + "\n".join(lines) + "\n"
    if partition:
        cmd += "f=[" + "|".join(",".join(str(v) for v in cell) for cell in partition) + "]\n"
    cmd += "x\nq\n"
    out = subprocess.run(["dreadnaut"], input=cmd, capture_output=True, text=True, check=True).stdout
    m = re.search(r"grpsize=([0-9.e+]+)", out)
    assert m, out[-500:]
    s = m.group(1)
    if "e" in s:
        mant, ex = s.split("e")
        val = float(mant) * 10 ** int(ex)
    else:
        val = float(s)
    iv = int(round(val))
    assert abs(iv - val) < 1e-6 * max(1, val) and iv < 10**12, s
    return iv

# ---------------------------------------------------------------- algebra checks
def algebra_check(F):
    """Count tuples of permutations of D solving (mult)+(shift) = colour-preserving automorphisms
    of the incidence graph Omega -- symbols (4 colour classes)."""
    q = F.q
    D, verts, words, _ = normal_form(F)
    n = len(verts)
    Q = len(D)
    idx = {d: k for k, d in enumerate(D)}
    N = n + 4 * Q
    adj = [[] for _ in range(N)]
    for i, w in enumerate(words):
        for c in range(4):
            s = n + c * Q + idx[w[c]]
            adj[i].append(s); adj[s].append(i)
    part = [list(range(n))] + [list(range(n + c * Q, n + (c + 1) * Q)) for c in range(4)]
    tuples = dreadnaut_grpsize(N, adj, part)
    tuples_mult_only = None
    # (mult) alone: drop the 4th colour class symbols' edges
    adj3 = [[] for _ in range(n + 3 * Q)]
    for i, w in enumerate(words):
        for c in range(3):
            s = n + c * Q + idx[w[c]]
            adj3[i].append(s); adj3[s].append(i)
    part3 = [list(range(n))] + [list(range(n + c * Q, n + (c + 1) * Q)) for c in range(3)]
    tuples_mult_only = dreadnaut_grpsize(n + 3 * Q, adj3, part3)
    # cyclic exponent check: pairs (m,n) coprime to q-1 with (1-z)^m + z^n = 1 on D
    sols = []
    for m in range(1, q - 1):
        if gcd(m, q - 1) != 1: continue
        for k in range(1, q - 1):
            if gcd(k, q - 1) != 1: continue
            if all(F.add[F.pw(F.sub[1][z], m)][F.pw(z, k)] == 1 for z in D):
                sols.append([m, k])
    frob_exps = sorted({pow(F.p, r, q - 1) if q > 2 else 1 for r in range(F.e)})
    phi = sum(1 for m in range(1, q) if gcd(m, q - 1) == 1)
    return {
        "tuples_mult_shift": tuples,
        "tuples_mult_only": tuples_mult_only,
        "expected_e": F.e,
        "expected_mult_only_phi_q_minus_1": phi,
        "exponent_solutions": sols,
        "frobenius_exponents": frob_exps,
        "exponent_solutions_are_frobenius": sorted(s[0] for s in sols) == frob_exps and all(s[0] == s[1] for s in sols),
    }

# ---------------------------------------------------------------- ambient group
def solve3(F, M, b):
    """Solve M x = b over F (3x3, invertible) by Gaussian elimination."""
    A = [list(M[i]) + [b[i]] for i in range(3)]
    for c in range(3):
        r = next(r for r in range(c, 3) if A[r][c] != 0)
        A[c], A[r] = A[r], A[c]
        iv = F.inv[A[c][c]]
        A[c] = [F.mul[iv][x] for x in A[c]]
        for r2 in range(3):
            if r2 != c and A[r2][c] != 0:
                f = A[r2][c]
                A[r2] = [F.sub[x][F.mul[f][y]] for x, y in zip(A[r2], A[c])]
    return [A[i][3] for i in range(3)]

def normalize(F, v):
    for c in v:
        if c != 0:
            iv = F.inv[c]
            return tuple(F.mul[iv][x] for x in v)
    raise ValueError

def canon(F, v):
    """Point representative with last nonzero coordinate 1 (matches projective_points)."""
    for c in reversed(v):
        if c != 0:
            iv = F.inv[c]
            return tuple(F.mul[iv][x] for x in v)
    raise ValueError

def matvec(F, M, v):
    out = []
    for i in range(3):
        s = 0
        for j in range(3):
            s = F.add[s][F.mul[M[i][j]][v[j]]]
        out.append(s)
    return out

def ambient_order(F):
    D, verts, words, adj = normal_form(F)
    index = {v: i for i, v in enumerate(verts)}
    frame = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    gens = []
    for perm in itertools.permutations(range(4)):
        img = [frame[perm[i]] for i in range(4)]
        Mcols = [[img[j][i] for j in range(3)] for i in range(3)]  # columns = img[0..2]
        lam = solve3(F, Mcols, list(img[3]))
        M = [[F.mul[Mcols[i][j]][lam[j]] for j in range(3)] for i in range(3)]
        g = []
        for (x, y) in verts:
            w = normalize(F, matvec(F, M, [x, y, 1]))
            assert w[2] != 0
            w = normalize(F, (w[0], w[1], w[2]))
            iz = F.inv[w[2]]
            g.append(index[(F.mul[w[0]][iz], F.mul[w[1]][iz])])
        gens.append(tuple(g))
    gens.append(tuple(index[(F.frob(x), F.frob(y))] for (x, y) in verts))
    # check generators are automorphisms
    n = len(verts)
    for g in gens:
        for i in range(n):
            for j in nbrs(adj, i):
                assert (adj[g[i]] >> g[j]) & 1
    ident = tuple(range(n))
    seen = {ident}
    frontier = [ident]
    while frontier:
        new = []
        for h in frontier:
            for g in gens:
                c = tuple(g[h[i]] for i in range(n))
                if c not in seen:
                    seen.add(c); new.append(c)
        frontier = new
    return len(seen)

def aut_check(F):
    D, verts, words, adj = normal_form(F)
    n = len(verts)
    al = [nbrs(adj, i) for i in range(n)]
    if n == 0:
        g = 1
    else:
        g = dreadnaut_grpsize(n, al)
    amb = ambient_order(F) if n > 0 else 1
    return {"n": n, "aut_order": g, "ambient_closure_order": amb, "expected_24e": 24 * F.e,
            "aut_equals_ambient_faithful": g == amb == 24 * F.e}

# ---------------------------------------------------------------- raw geometric construction
def projective_points(F):
    q = F.q
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    return pts

def cross(F, a, b):
    m, s = F.mul, F.sub
    return normalize(F, (s[m[a[1]][b[2]]][m[a[2]][b[1]]], s[m[a[2]][b[0]]][m[a[0]][b[2]]], s[m[a[0]][b[1]]][m[a[1]][b[0]]]))

def on(F, P, L):
    s = 0
    for a, b in zip(P, L):
        s = F.add[s][F.mul[a][b]]
    return s == 0

def geometric_graph(F, K):
    pts = projective_points(F)
    Kn = [canon(F, k) for k in K]
    sec = [cross(F, Kn[i], Kn[j]) for i in range(4) for j in range(i + 1, 4)]
    legal = [P for P in pts if P not in Kn and not any(on(F, P, L) for L in sec)]
    n = len(legal)
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            L = cross(F, legal[i], legal[j])
            c = sum(1 for k in Kn if on(F, k, L))
            if c >= 1:
                assert c == 1
                adj[i] |= 1 << j; adj[j] |= 1 << i
    return legal, adj

def audit_frame(F):
    """Audit affine normalisation u=(0,0), v=(1,0), w=(0,1), t ideal and not a side direction."""
    sides = {canon(F, (1, 0, 0)), canon(F, (0, 1, 0)), canon(F, (1, F.neg[1], 0))}
    ts = [canon(F, (x, 1, 0)) for x in range(F.q)] + [(1, 0, 0)]
    ts = [t for t in ts if t not in sides]
    return ts

# ---------------------------------------------------------------- cliques (item 2 context)
def in_trace(words, S):
    return any(len({words[i][c] for i in S}) == 1 for c in range(4))

def nontangent_cliques(F):
    D, verts, words, adj = normal_form(F)
    n = len(verts)
    found = {3: set(), 4: set(), 5: set(), 6: set()}
    maxsize = 0
    for a in range(n):
        for b in nbrs(adj, a):
            if b <= a: continue
            common_ab = adj[a] & adj[b]
            for c in nbrs(adj, a):
                if c <= b or not (common_ab >> c) & 1: continue
                if in_trace(words, [a, b, c]): continue
                base = [a, b, c]
                cand = common_ab & adj[c]
                stack = [(base, cand, -1)]
                while stack:
                    S, C, last = stack.pop()
                    if not in_trace(words, S):
                        k = len(S)
                        found.setdefault(k, set()).add(tuple(sorted(S)))
                        maxsize = max(maxsize, k)
                    x = C
                    while x:
                        bit = x & -x; z = bit.bit_length() - 1; x ^= bit
                        if z > last:
                            stack.append((S + [z], C & adj[z], z))
    return {"max_nontangent_clique": maxsize,
            "nontangent_5_cliques": len(found.get(5, ())),
            "nontangent_6_cliques": len(found.get(6, ()))}

def item2_construction(F):
    """Audit item 2: P=(a,a), Q=(1-a,1-a), (1:1)_inf, (a-1:a)_inf, (a:a-1)_inf with frame
    u=(0,0), v=(1,0), w=(0,1), t ideal."""
    q = F.q
    two = F.add[1][1]
    ok, tried, illegal_11 = 0, 0, 0
    for t in audit_frame(F):
        if t == canon(F, (1, 1, 0)):
            continue
        K = [(0, 0, 1), (1, 0, 1), (0, 1, 1), t]
        legal, adj = geometric_graph(F, K)
        li = {P: i for i, P in enumerate(legal)}
        for a in range(q):
            if a in (0, 1) or (two != 0 and F.mul[two][a] == 1):
                continue
            am1 = F.sub[a][1]
            ideal2, ideal3 = canon(F, (am1, a, 0)), canon(F, (a, am1, 0))
            if t in (ideal2, ideal3):
                continue
            tried += 1
            pts = [(a, a, 1), (F.sub[1][a], F.sub[1][a], 1), canon(F, (1, 1, 0)), ideal2, ideal3]
            if canon(F, (1, 1, 0)) not in li:
                illegal_11 += 1
                continue
            if not all(P in li for P in pts) or len(set(pts)) < 5:
                continue
            ids = [li[P] for P in pts]
            if all((adj[i] >> j) & 1 for i, j in itertools.combinations(ids, 2)):
                # not contained in a trace: not collinear
                L = cross(F, pts[0], pts[1])
                if not all(on(F, P, L) for P in pts):
                    ok += 1
    return {"configs_tried": tried, "configs_valid_5clique": ok, "configs_with_(1:1)_illegal": illegal_11}

# ---------------------------------------------------------------- recognizer (corrected O(n^2))
class Reject(Exception):
    pass

def local_traces(adj, v, q, thr):
    """Partition N(v) by: u~w and |N(v) & N(u) & N(w)| >= thr (q>=13), else 4-clique seeds."""
    Nv = adj[v]
    nv = nbrs(adj, v)
    parent = {u: u for u in nv}
    def find(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]; u = parent[u]
        return u
    if thr is not None:
        for u in nv:
            for w in nbrs(adj, u):
                if w > u and (Nv >> w) & 1:
                    if popcount(Nv & adj[u] & adj[w]) >= thr:
                        parent[find(u)] = find(w)
        groups = {}
        for u in nv:
            groups.setdefault(find(u), []).append(u)
        parts = [sorted(g) for g in groups.values()]
    else:
        parts = []
        seen = set()
        for u1, u2, u3 in itertools.combinations(nv, 3):
            if not ((adj[u1] >> u2) & 1 and (adj[u1] >> u3) & 1 and (adj[u2] >> u3) & 1):
                continue
            clo = Nv & adj[u1] & adj[u2] & adj[u3]
            S = frozenset([u1, u2, u3] + nbrs([clo], 0))
            if len(S) == q - 4 and S not in seen and all(
                    (adj[a] >> b) & 1 for a, b in itertools.combinations(S, 2)):
                seen.add(S); parts.append(sorted(S))
    if len(parts) != 4 or any(len(p) != q - 4 for p in parts):
        raise Reject("local partition at vertex")
    traces = []
    for p in parts:
        T = frozenset(p + [v])
        for a, b in itertools.combinations(T, 2):
            if not (adj[a] >> b) & 1:
                raise Reject("local trace not a clique")
        traces.append(T)
    return traces

def complete_division(rows_alpha, cell):
    """Generic punctured-division completion (paper's procedure).
    rows_alpha: list of labels D; cell[(x,y)] = symbol in D for distinct x,y.
    Returns div table on A = D + ['E']."""
    D = list(rows_alpha)
    E = "E"
    div = {}
    for (x, y), s in cell.items():
        div[(x, y)] = s
    for x in D:
        div[(x, x)] = E; div[(x, E)] = x
    for y in D:
        present = {cell[(x, y)] for x in D if x != y}
        miss = [s for s in D if s not in present]
        if len(miss) != 1:
            raise Reject("column missing symbol not unique")
        div[(E, y)] = miss[0]
    div[(E, E)] = E
    return [E] + D, div

def cyclic_witness(A, div):
    """mult ab = a/(1/b). Find generator g with powers exhausting A and div(g^i,g^j)=g^(i-j)."""
    E = "E"
    inv = {b: div[(E, b)] for b in A}
    def mul(a, b):
        return div[(a, inv[b])]
    m = len(A)
    for g in A:
        pw = [E]
        for _ in range(m - 1):
            pw.append(mul(pw[-1], g))
        if len(set(pw)) != m:
            continue
        ok = all(div[(pw[i], pw[j])] == pw[(i - j) % m] for i in range(m) for j in range(m))
        if ok:
            return pw  # pw[k] = g^k
    raise Reject("no cyclic witness")

def recognize(adj, q, F=None, fieldless=False, literal_audit_cover=False):
    """Returns coordinate certificate dict or raises Reject.  F supplied => field mode."""
    n = len(adj)
    if n != (q - 2) * (q - 3):
        raise Reject("vertex count")
    d = 4 * (q - 4)
    if any(popcount(adj[i]) != d or (adj[i] >> i) & 1 for i in range(n)):
        raise Reject("degree")
    thr = 7 if q >= 13 else None
    v0 = 0
    T0 = local_traces(adj, v0, q, thr)
    traces = set(T0)
    B1 = T0[0]
    if literal_audit_cover:
        for v in B1:
            traces.update(local_traces(adj, v, q, thr))
        w = next(iter(T0[1] - {v0}))
        traces.update(local_traces(adj, w, q, thr))
        return {"literal_cover_traces": len(traces), "needed": 4 * (q - 2)}
    B2 = T0[1]
    for v in sorted(B1 | B2):
        traces.update(local_traces(adj, v, q, thr))
    traces = sorted(traces, key=lambda T: sorted(T))
    if len(traces) > 4 * (q - 2):
        raise Reject("too many traces")
    # classes via disjointness-graph edge-seed closures (partial classes allowed)
    m = len(traces)
    dis = [[not (traces[i] & traces[j]) for j in range(m)] for i in range(m)]
    closures = set()
    for i in range(m):
        for j in range(i + 1, m):
            if not dis[i][j]: continue
            S = {i, j} | {k for k in range(m) if dis[i][k] and dis[j][k]}
            if len(S) > 4 and all(dis[a][b] for a in S for b in S if a != b):
                closures.add(frozenset(S))
    if len(closures) != 4:
        raise Reject("class count")
    allV = frozenset(range(n))
    classes = []
    for C in sorted(closures, key=lambda S: sorted(S)):
        Ts = [traces[k] for k in sorted(C)]
        if len(Ts) == q - 3:
            rest = allV - frozenset().union(*Ts)
            if len(rest) != q - 3 or any(not (adj[a] >> b) & 1 for a, b in itertools.combinations(rest, 2)):
                raise Reject("class completion")
            Ts.append(rest)
        if len(Ts) != q - 2 or frozenset().union(*Ts) != allV or sum(len(T) for T in Ts) != n:
            raise Reject("class not a partition")
        classes.append(Ts)
    # order classes: v0's traces order (T0[c] in class c)
    order = []
    for T in T0:
        order.append(next(c for c in range(4) if T in classes[c]))
    if sorted(order) != [0, 1, 2, 3]:
        raise Reject("class order")
    classes = [classes[c] for c in order]
    lab = [[None] * n for _ in range(4)]
    for c in range(4):
        for k, T in enumerate(classes[c]):
            for v in T:
                lab[c][v] = k
    Q = q - 2
    # rows/cols: row r misses exactly one column
    cellv = {}
    for v in range(n):
        key = (lab[0][v], lab[1][v])
        if key in cellv: raise Reject("cell collision")
        cellv[key] = v
    miss_col = {}
    for r in range(Q):
        mc = [c for c in range(Q) if (r, c) not in cellv]
        if len(mc) != 1: raise Reject("row missing column")
        miss_col[r] = mc[0]
    if len(set(miss_col.values())) != Q: raise Reject("column pairing")
    col_label = {c: r for r, c in miss_col.items()}
    def missing_symbol(cls):
        out = {}
        for r in range(Q):
            present = {lab[cls][cellv[(r, c)]] for c in range(Q) if (r, c) in cellv}
            ms = [s for s in range(Q) if s not in present]
            if len(ms) != 1: raise Reject("row missing symbol")
            out[r] = ms[0]
        if len(set(out.values())) != Q: raise Reject("symbol pairing")
        return {s: r for r, s in out.items()}
    sym3_label = missing_symbol(2)
    XY = [(lab[0][v], col_label[lab[1][v]]) for v in range(n)]
    cell = {}
    for v in range(n):
        x, y = XY[v]
        if x == y: raise Reject("diagonal")
        cell[(x, y)] = sym3_label[lab[2][v]]
    A, div = complete_division(range(Q), cell)
    pw = cyclic_witness(A, div)
    expo = {a: k for k, a in enumerate(pw)}
    result = {"classes_ok": True}
    if F is not None:
        # supplied field: try primitive images, O(n) fourth-partition test each, one O(n^2) check
        prims = [g for g in range(1, q) if F.order(g) == q - 1]
        chosen = None
        tested = 0
        for z in prims:
            tested += 1
            zp = [1]
            for _ in range(q - 2):
                zp.append(F.mul[zp[-1]][z])
            f = {a: zp[expo[a]] for a in A}
            coords = [(f[x], f[y]) for (x, y) in XY]
            fib = {}
            okp = True
            for v in range(n):
                X, Y = coords[v]
                val = F.div(F.sub[X][1], F.sub[Y][1])
                k = lab[3][v]
                if fib.setdefault(k, val) != val:
                    okp = False; break
            if okp and len(set(fib.values())) == Q:
                chosen = coords; break
        if chosen is None:
            raise Reject("no generator image passes fourth partition")
        certify_field(adj, chosen, F)
        result.update({"field_mode": "supplied", "generator_images_tested": tested, "certified": True})
    if fieldless:
        # s: row x <-> class-4 trace missing from row x; x <> y := rho^{-1}(sym4)
        rho_inv = missing_symbol(3)
        cell4 = {}
        for v in range(n):
            x, y = XY[v]
            cell4[(x, y)] = rho_inv[lab[3][v]]
        A2, div2 = complete_division(range(Q), cell4)
        pw2 = cyclic_witness(A2, div2)
        m_ = Q + 1
        gens = [k for k in range(1, m_) if gcd(k, m_) == 1]
        passing = []
        for k in gens:
            s = {pw2[i]: pw[(i * k) % m_] for i in range(m_)}  # s~: A2 -> A, E->E
            tables = abstract_field(A, div, pw, {x: s[x] for x in range(Q)})
            if tables is not None:
                passing.append((k, tables))
        if len(passing) != 1:
            raise Reject("fieldless: %d candidate fields" % len(passing))
        k, (elems, add, mul, sub, dv) = passing[0]
        coords = XY
        certify_abstract(adj, coords, add, mul, sub, dv)
        result.update({"fieldless_candidates_passing": len(passing), "fieldless_certified": True})
    return result

def abstract_field(A, div, pw, s):
    """Elements: 'Z' (zero), 'E' (one), D labels.  1 - x := s(x) on D.  Returns tables or None."""
    E, Z = "E", "Z"
    m_ = len(A)
    inv = {b: div[(E, b)] for b in A}
    def mul(a, b):
        if a == Z or b == Z: return Z
        return div[(a, inv[b])]
    one_minus = dict(s); one_minus[Z] = E; one_minus[E] = Z
    if m_ % 2 == 1:
        minus1 = E
    else:
        minus1 = pw[m_ // 2]
    def neg(a):
        return mul(minus1, a)
    def add(a, b):
        if a == Z: return b
        if b == Z: return a
        t = div[(b, a)]
        return mul(a, one_minus[neg(t)])  # a(1 + b/a), 1 + t = 1 - (-t)
    elems = [Z] + list(A)
    addt = {(a, b): add(a, b) for a in elems for b in elems}
    mult = {(a, b): mul(a, b) for a in elems for b in elems}
    # field axioms (multiplicative group already certified cyclic)
    for a in elems:
        if addt[(a, Z)] != a: return None
        if sum(1 for b in elems if addt[(a, b)] == Z) != 1: return None
        for b in elems:
            if addt[(a, b)] != addt[(b, a)]: return None
            for c in elems:
                if addt[(addt[(a, b)], c)] != addt[(a, addt[(b, c)])]: return None
                if mult[(a, addt[(b, c)])] != addt[(mult[(a, b)], mult[(a, c)])]: return None
    negt = {a: next(b for b in elems if addt[(a, b)] == Z) for a in elems}
    subt = {(a, b): addt[(a, negt[b])] for a in elems for b in elems}
    # consistency: 1 - x equals s(x)
    for x in s:
        if subt[(E, x)] != s[x]: return None
    def dv(a, b):
        return mult[(a, inv[b])]
    return elems, addt, mult, subt, dv

def certify_field(adj, coords, F):
    n = len(adj)
    q = F.q
    D = {x for x in range(q) if x not in (0, 1)}
    if len(set(coords)) != n or any(x not in D or y not in D or x == y for x, y in coords):
        raise Reject("not a bijection onto Omega")
    words = [(x, y, F.div(x, y), F.div(F.sub[x][1], F.sub[y][1])) for x, y in coords]
    for i in range(n):
        for j in range(i + 1, n):
            ag = sum(1 for a, b in zip(words[i], words[j]) if a == b)
            if (ag == 1) != bool((adj[i] >> j) & 1) or ag > 1:
                raise Reject("adjacency mismatch")

def certify_abstract(adj, coords, add, mul, sub, dv):
    n = len(adj)
    if len(set(coords)) != n or any(x == y for x, y in coords):
        raise Reject("not a bijection (abstract)")
    E = "E"
    words = [(x, y, dv(x, y), dv(sub[(x, E)], sub[(y, E)])) for x, y in coords]
    for i in range(n):
        for j in range(i + 1, n):
            ag = sum(1 for a, b in zip(words[i], words[j]) if a == b)
            if (ag == 1) != bool((adj[i] >> j) & 1) or ag > 1:
                raise Reject("adjacency mismatch (abstract)")

def relabel(adj, perm):
    n = len(adj)
    new = [0] * n
    for i in range(n):
        for j in nbrs(adj, i):
            new[perm[i]] |= 1 << perm[j]
    return new

def two_switch(adj, rng):
    n = len(adj)
    adj = list(adj)
    while True:
        a = rng.randrange(n); b = rng.choice(nbrs(adj, a))
        c = rng.randrange(n); dd = rng.choice(nbrs(adj, c))
        if len({a, b, c, dd}) < 4: continue
        if (adj[a] >> c) & 1 or (adj[b] >> dd) & 1: continue
        for x, y in ((a, b), (c, dd)):
            adj[x] &= ~(1 << y); adj[y] &= ~(1 << x)
        for x, y in ((a, c), (b, dd)):
            adj[x] |= 1 << y; adj[y] |= 1 << x
        return adj

def threshold_stats(F):
    D, verts, words, adj = normal_form(F)
    n = len(verts)
    min_same, max_diff = 10**9, -1
    for v in range(n):
        Nv = adj[v]
        for u in nbrs(adj, v):
            for w in nbrs(adj, u):
                if w > u and (Nv >> w) & 1:
                    cnt = popcount(Nv & adj[u] & adj[w])
                    same = any(words[u][c] == words[v][c] == words[w][c] for c in range(4))
                    if same: min_same = min(min_same, cnt)
                    else: max_diff = max(max_diff, cnt)
    return {"min_common_same_trace": min_same, "max_common_diff_trace": max_diff,
            "audit_bound_same_q_minus_6": F.q - 6, "audit_bound_diff": 6}

# ---------------------------------------------------------------- driver
def run():
    cert = {"schema": "c1244-v1", "qs": QS, "per_q": {}}
    for q in QS:
        F = GF(q)
        r = {"field": {"p": F.p, "e": F.e, "poly_low_to_high": F.poly, "primitive": F.prim}}
        r["algebra"] = algebra_check(F) if q >= 4 else None
        r["aut"] = aut_check(F)
        if q >= 7:
            r["cliques"] = nontangent_cliques(F) if q <= 16 else None
            r["item2_construction"] = item2_construction(F) if q <= 16 else None
        if q >= 9:
            r["threshold"] = threshold_stats(F)
            D, verts, words, adj = normal_form(F)
            n = len(verts)
            rng = random.Random(1244 * 1000 + q)
            perm = list(range(n)); rng.shuffle(perm)
            G = relabel(adj, perm)
            rec = {}
            if q >= 13:
                rec["literal_audit_cover"] = recognize(G, q, literal_audit_cover=True)
            rec["accept"] = recognize(G, q, F=F, fieldless=True)
            # geometric construction, audit affine position, first admissible t
            t = audit_frame(F)[0]
            legal, gadj = geometric_graph(F, [(0, 0, 1), (1, 0, 1), (0, 1, 1), t])
            rec["geometric_graph"] = {"t": list(t), "n": len(legal),
                                      "result": recognize(gadj, q, F=F)}
            rejects = []
            for s in range(3):
                H = two_switch(G, random.Random(7 * q + s))
                try:
                    recognize(H, q, F=F, fieldless=True)
                    rejects.append("ACCEPTED")
                except Reject as ex:
                    rejects.append("reject: " + str(ex))
            rec["two_switch_rejections"] = rejects
            # certificate checker soundness probe: true coordinates pass, a transposed pair fails
            coords = [None] * n
            for i in range(n):
                coords[perm[i]] = verts[i]
            certify_field(G, coords, F)
            bad = list(coords)
            bad[0], bad[1] = bad[1], bad[0]
            try:
                certify_field(G, bad, F)
                rec["corrupted_certificate"] = "ACCEPTED"
            except Reject as ex:
                rec["corrupted_certificate"] = "reject: " + str(ex)
            r["recognition"] = rec
        if q >= 5:
            # fieldless identifiability in the true field: h in Aut(F^*) with s_h(x)=h(1-x)
            # giving a field with the same multiplication
            A = ["E"] + list(range(q - 2))
            # build abstract tables from F directly: label D elements by index
            Dl = [x for x in range(q) if x not in (0, 1)]
            li = {x: k for k, x in enumerate(Dl)}
            def L(x): return "E" if x == 1 else li[x]
            div = {(L(a), L(b)): L(F.div(a, b)) for a in range(1, q) for b in range(1, q)}
            g = F.prim
            pw = [L(F.pw(g, k)) for k in range(q - 1)]
            count = 0
            for m in range(1, q - 1):
                if gcd(m, q - 1) != 1: continue
                s = {li[x]: L(F.pw(F.sub[1][x], m)) for x in Dl}
                if abstract_field(A, div, pw, s) is not None:
                    count += 1
            r["fieldless_identifiability_candidates_passing"] = count
        cert["per_q"][str(q)] = r
        print("q=%d done" % q, file=sys.stderr)
    return cert

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--check")
    a = ap.parse_args()
    cert = run()
    blob = json.dumps(cert, sort_keys=True, indent=1) + "\n"
    if a.out:
        open(a.out, "w").write(blob)
        print(hashlib.sha256(blob.encode()).hexdigest())
    if a.check:
        old = open(a.check).read()
        if old != blob:
            print("MISMATCH", file=sys.stderr); sys.exit(1)
        print("OK", hashlib.sha256(blob.encode()).hexdigest())

if __name__ == "__main__":
    main()
