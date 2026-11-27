"""Exploratory census of forgetful-map graphs G^{(d)}_{n,k}(F_q) on X(d+1,n)(F_q) for d=2."""
import re, subprocess, sys
from itertools import combinations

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
        p, e = self.p, self.e
        self.mod = self._irreducible() if e > 1 else None
        self.add_t = [[self._add(a, b) for b in range(q)] for a in range(q)]
        self.mul_t = [[self._mul(a, b) for b in range(q)] for a in range(q)]
        self.neg_t = [0] * q
        for a in range(q):
            for b in range(q):
                if self.add_t[a][b] == 0:
                    self.neg_t[a] = b; break
        self.sub_t = [[self.add_t[a][self.neg_t[b]] for b in range(q)] for a in range(q)]
        self.inv_t = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul_t[a][b] == 1:
                    self.inv_t[a] = b; break
        self.div_t = [[self.mul_t[a][self.inv_t[b]] if b else 0 for b in range(q)] for a in range(q)]

    def _to_poly(self, a):
        c = []
        for _ in range(self.e):
            c.append(a % self.p); a //= self.p
        return c

    def _from_poly(self, c):
        v = 0
        for x in reversed(c):
            v = v * self.p + (x % self.p)
        return v

    def _add(self, a, b):
        if self.e == 1: return (a + b) % self.p
        pa, pb = self._to_poly(a), self._to_poly(b)
        return self._from_poly([(pa[i] + pb[i]) % self.p for i in range(self.e)])

    def _poly_mul_mod(self, pa, pb, mod):
        p, e = self.p, self.e
        res = [0] * (2 * e - 1)
        for i in range(e):
            for j in range(e):
                res[i + j] = (res[i + j] + pa[i] * pb[j]) % p
        for i in range(2 * e - 2, e - 1, -1):
            if res[i]:
                coef = res[i]
                for j in range(e + 1):
                    res[i - e + j] = (res[i - e + j] - coef * mod[j]) % p
        return res[:e]

    def _irreducible(self):
        p, e = self.p, self.e
        # Lexicographically smallest monic irreducible poly of degree e over F_p
        known = {
            (2, 2): [1, 1, 1],
            (2, 3): [1, 1, 0, 1],
            (3, 2): [1, 0, 1],
            (2, 4): [1, 1, 0, 0, 1],
            (5, 2): [2, 0, 1],
        }
        return known[(p, e)]

    def _mul(self, a, b):
        if self.e == 1: return (a * b) % self.p
        return self._from_poly(self._poly_mul_mod(self._to_poly(a), self._to_poly(b), self.mod))

def det3(F, u, v, w):
    m, a, s = F.mul_t, F.add_t, F.sub_t
    t1 = m[u[0]][s[m[v[1]][w[2]]][m[v[2]][w[1]]]]
    t2 = m[u[1]][s[m[v[0]][w[2]]][m[v[2]][w[0]]]]
    t3 = m[u[2]][s[m[v[0]][w[1]]][m[v[1]][w[0]]]]
    return a[s[t1][t2]][t3]

def normalize_P2_tuple(F, pts):
    """Given >=4 points in general position in P^2(F), normalize first 4 to e1,e2,e3,1."""
    # Solve M * [c0, c1, c2]^T = pts[3] where M = [pts[0], pts[1], pts[2]]
    # Then T = diag(c0, c1, c2)^{-1} M^{-1} maps pts[0..3] to e1, e2, e3, [1,1,1].
    p0, p1, p2, p3 = pts[0], pts[1], pts[2], pts[3]
    m, a, s, d = F.mul_t, F.add_t, F.sub_t, F.div_t
    # Cofactors of M = [p0 p1 p2]
    # M^{-1} * v = (1/det M) * [det(v, p1, p2), det(p0, v, p2), det(p0, p1, v)]
    c0 = det3(F, p3, p1, p2)
    c1 = det3(F, p0, p3, p2)
    c2 = det3(F, p0, p1, p3)
    inv_c0, inv_c1, inv_c2 = F.inv_t[c0], F.inv_t[c1], F.inv_t[c2]
    out = []
    for v in pts[4:]:
        x = m[det3(F, v, p1, p2)][inv_c0]
        y = m[det3(F, p0, v, p2)][inv_c1]
        z = m[det3(F, p0, p1, v)][inv_c2]
        iz = F.inv_t[z]
        out.append((m[x][iz], m[y][iz]))
    return tuple(out)

def build_X3n(q, n):
    F = GF(q)
    # Candidate points in general position with e1,e2,e3,e4=[1,1,1]:
    # [a, b, 1] with a, b in F \ {0, 1}, a != b.
    cands = [(a, b, 1) for a in range(2, q) for b in range(2, q) if a != b]
    frame = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    m_extra = n - 4
    verts = []
    def bt(chosen):
        if len(chosen) == m_extra:
            verts.append(tuple((p[0], p[1]) for p in chosen))
            return
        all_prev = frame + chosen
        for p in cands:
            ok = True
            # check p not collinear with any pair in all_prev
            # p already avoids all pairs in frame!
            for q1 in chosen:
                for q2 in frame:
                    if det3(F, p, q1, q2) == 0:
                        ok = False; break
                if not ok: break
            if not ok: continue
            for i in range(len(chosen)):
                for j in range(i + 1, len(chosen)):
                    if det3(F, p, chosen[i], chosen[j]) == 0:
                        ok = False; break
                if not ok: break
            if ok:
                chosen.append(p)
                bt(chosen)
                chosen.pop()
    bt([])
    return F, verts

def forgetful_classes(F, verts, n):
    """Return list of n partitions; partition i maps vertex idx -> fibre key for pi_i."""
    frame = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    classes = [dict() for _ in range(n)]
    for idx, v in enumerate(verts):
        pts = frame + [(a, b, 1) for (a, b) in v]
        for i in range(n):
            sub = pts[:i] + pts[i+1:]
            key = normalize_P2_tuple(F, sub)
            classes[i].setdefault(key, []).append(idx)
    return classes

def nauty_aut_order(num_v, adj):
    lines = [f"n={num_v} g"]
    for u in range(num_v):
        nbrs = " ".join(str(v) for v in sorted(adj[u]))
        lines.append(f"{u}: {nbrs};")
    lines.append("x")
    lines.append("q")
    inp = "\n".join(lines) + "\n"
    proc = subprocess.run(["dreadnaut"], input=inp, text=True, capture_output=True, check=True)
    m = re.search(r"grpsize=([0-9.eE+]+)", proc.stdout)
    assert m, proc.stdout
    s = m.group(1)
    try:
        f = float(s)
        if f < 1e18:
            return int(round(f))
    except Exception:
        pass
    return s

def analyze(q, n, ks=None):
    F, verts = build_X3n(q, n)
    N = len(verts)
    if N == 0:
        print(f"X(3,{n})(F_{q}): EMPTY")
        return
    classes = forgetful_classes(F, verts, n)
    fsizes = sorted({len(f) for f in classes[0].values()})
    if ks is None:
        ks = list(range(1, n + 1))
    print(f"=== X(3,{n})(F_{q}): |V|={N}, fibre_sizes={fsizes}, |S_n x Aut|={__import__('math').factorial(n)*F.e} ===")
    for k in ks:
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
        import math
        nat = math.factorial(k) * math.factorial(n - k) * F.e
        ratio = f"{aut / nat:.4g}" if isinstance(aut, int) else "HUGE"
        print(f"  k={k}: |E|={E}, |Aut|={aut}, |Gamma_(n,k)|={nat}, ratio={ratio}")

if __name__ == "__main__":
    for q in (7, 8, 9):
        analyze(q, 6, ks=[2, 3, 4, 5, 6])
    analyze(7, 7, ks=[2, 3, 4, 5, 6, 7])
