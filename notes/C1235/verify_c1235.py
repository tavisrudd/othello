"""C1235 exact checks for the dihedral Schreier Node-Kayles paper.

Builds the conic-only residual graph R_S of the paper (Section 2, eq. (DS)) directly from
selected off-conic points of PG(2,q), q odd, with C: XZ = Y^2 and sigma_x(t) = (bt-a)/(ct-b),
and computes exact Node-Kayles Grundy values.

Checks:
  wild   -- every pair {s, s'} whose product has order p (q = p^k):
            R_S = P_p + ((p^{k-1}-1)/2) C_{2p}, Grundy = A002187(p).
  pairs  -- every tame pair with m = ord(ss') >= 3: rho mod 2 = 1 - delta,
            Grundy = 0 (m odd) or (1-delta) G(P_m) (m even); records whether rho = 0 with
            delta = 1 occurs (the all-nonsplit class missed by the proof of thm:pair-closed).
  triples-- every legal generating triple {z, s, s'} of D_{4n} (n >= 2), tame: Grundy equals the
            triple orbit formula; for even d, P <=> same splitting type <=> 4n | q -+ 1
            (eq:geometric-P); for odd d with 4n | q -+ 1, the t=0 and t=2 classes have opposite
            outcomes; the Section 6 closed formulas hold on the branch t in {1,2}.

By PGL_2(q)-equivariance (the conic stabilizer acts transitively on external and on internal
points and preserves incidence), the first selected point s is fixed to one external and one
internal representative; the other selected points range over all off-conic points.

Replay: uv run --no-project --with networkx==3.4.2 python notes/C1235/verify_c1235.py
"""

from __future__ import annotations

import itertools
import sys
from collections import Counter
from functools import lru_cache

import networkx as nx


# ---------------------------------------------------------------- finite fields GF(p^k)

def find_irreducible(p: int, k: int) -> list[int]:
    """Monic irreducible polynomial of degree k over F_p (coefficients low..high)."""
    if k == 1:
        return [0, 1]
    for tail in itertools.product(range(p), repeat=k):
        poly = list(tail) + [1]
        if poly[0] == 0:
            continue
        # no roots suffices for k <= 3
        if k <= 3 and all(sum(c * pow(x, i, p) for i, c in enumerate(poly)) % p for x in range(p)):
            return poly
    raise ValueError("only k <= 3 supported")


class Field:
    def __init__(self, p: int, k: int):
        self.p, self.k, self.q = p, k, p**k
        q = self.q
        mod = find_irreducible(p, k)

        def to_vec(a):
            return [(a // p**i) % p for i in range(k)]

        def to_int(v):
            return sum(c * p**i for i, c in enumerate(v))

        def mul(a, b):
            va, vb = to_vec(a), to_vec(b)
            prod = [0] * (2 * k - 1)
            for i, x in enumerate(va):
                for j, y in enumerate(vb):
                    prod[i + j] = (prod[i + j] + x * y) % p
            for d in range(2 * k - 2, k - 1, -1):
                c = prod[d]
                if c:
                    for i in range(k + 1):
                        prod[d - k + i] = (prod[d - k + i] - c * mod[i]) % p
            return to_int(prod[:k])

        self.add = [[to_int([(x + y) % p for x, y in zip(to_vec(a), to_vec(b))]) for b in range(q)] for a in range(q)]
        self.mul = [[mul(a, b) for b in range(q)] for a in range(q)]
        self.neg = [to_int([(-x) % p for x in to_vec(a)]) for a in range(q)]
        self.inv = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == 1:
                    self.inv[a] = b
        self.squares = {self.mul[a][a] for a in range(q)}

    def sub(self, a, b):
        return self.add[a][self.neg[b]]


# ---------------------------------------------------------------- geometry

def projective_points(F: Field):
    q = F.q
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((a, b, 1))
    for a in range(q):
        pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    return pts


def sigma_perm(F: Field, x):
    """Permutation of P^1(q) = {0..q-1} + {q = infinity} induced by off-conic x=[a:b:c]."""
    a, b, c = x
    q = F.q
    M = F.mul
    perm = []
    for t in range(q + 1):
        if t == q:  # infinity -> b/c
            num, den = b, c
        else:
            num = F.sub(M[b][t], a)
            den = F.sub(M[c][t], b)
        perm.append(q if den == 0 else M[num][F.inv[den]])
    return tuple(perm)


def det3(F: Field, x, y, z):
    M, A, S = F.mul, F.add, F.sub
    t1 = M[x[0]][S(M[y[1]][z[2]], M[y[2]][z[1]])]
    t2 = M[x[1]][S(M[y[0]][z[2]], M[y[2]][z[0]])]
    t3 = M[x[2]][S(M[y[0]][z[1]], M[y[1]][z[0]])]
    return A[S(t1, t2)][t3]


def compose(f, g):  # f after g
    return tuple(f[i] for i in g)


def perm_order(f):
    ident = tuple(range(len(f)))
    g, k = f, 1
    while g != ident:
        g, k = compose(f, g), k + 1
    return k


def fixed(f):
    return [i for i, v in enumerate(f) if v == i]


def closure(gens):
    ident = tuple(range(len(gens[0])))
    G, frontier = {ident}, [ident]
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                k = compose(h, g)
                if k not in G:
                    G.add(k)
                    new.append(k)
        frontier = new
    return G


def orbits(G, npts):
    seen, out = set(), []
    for v in range(npts):
        if v not in seen:
            orb = {g[v] for g in G}
            seen |= orb
            out.append(orb)
    return out


# ---------------------------------------------------------------- residual graph and Grundy

def residual_graph(perms):
    npts = len(perms[0])
    dead = set()
    for f, g in itertools.combinations(perms, 2):
        dead |= set(fixed(compose(f, g)))
    G = nx.Graph()
    live = [v for v in range(npts) if v not in dead]
    G.add_nodes_from(live)
    for f in perms:
        for u in live:
            w = f[u]
            if w != u and w not in dead:
                G.add_edge(u, w)
    return G


def _grundy_connected(H: nx.Graph) -> int:
    nodes = list(H.nodes())
    idx = {v: i for i, v in enumerate(nodes)}
    nbr = [0] * len(nodes)
    for v in nodes:
        nbr[idx[v]] = (1 << idx[v]) | sum(1 << idx[w] for w in H[v])

    @lru_cache(maxsize=None)
    def g(mask: int) -> int:
        if not mask:
            return 0
        # split into components
        comps, rest = [], mask
        while rest:
            start = rest & -rest
            comp, front = start, start
            while front:
                b = front & -front
                front ^= b
                i = b.bit_length() - 1
                new = nbr[i] & mask & ~comp
                comp |= new
                front |= new
            comps.append(comp)
            rest &= ~comp
        if len(comps) > 1:
            out = 0
            for c in comps:
                out ^= g(c)
            return out
        opts = set()
        m = mask
        while m:
            b = m & -m
            m ^= b
            opts.add(g(mask & ~nbr[b.bit_length() - 1]))
        k = 0
        while k in opts:
            k += 1
        return k

    return g((1 << len(nodes)) - 1)


_memo: dict[str, list[tuple[nx.Graph, int]]] = {}


def grundy_component(H: nx.Graph) -> int:
    key = nx.weisfeiler_lehman_graph_hash(H, iterations=4)
    for rep, val in _memo.get(key, []):
        if nx.is_isomorphic(rep, H):
            return val
    val = _grundy_connected(H)
    _memo.setdefault(key, []).append((nx.Graph(H), val))
    return val


def grundy(G: nx.Graph) -> int:
    out = 0
    for comp in nx.connected_components(G):
        out ^= grundy_component(G.subgraph(comp))
    return out


def shape(H: nx.Graph) -> str:
    v, e = H.number_of_nodes(), H.number_of_edges()
    degs = {d for _, d in H.degree()}
    if v == 1:
        return "P1"
    if degs <= {1, 2} and e == v - 1:
        return f"P{v}"
    if degs == {2} and e == v:
        return f"C{v}"
    return f"other(v={v},e={e})"


def path_grundy(m: int) -> int:
    return grundy_component(nx.path_graph(m)) if m else 0


# ---------------------------------------------------------------- experiment drivers

def setup(p, k):
    F = Field(p, k)
    pts = projective_points(F)
    off = [x for x in pts if F.mul[x[0]][x[2]] != F.mul[x[1]][x[1]]]
    perm = {x: sigma_perm(F, x) for x in off}
    split = {x: len(fixed(perm[x])) == 2 for x in off}
    ext = next(x for x in off if split[x])
    inn = next(x for x in off if not split[x])
    return F, off, perm, split, (ext, inn)


def check_wild(p, k, fails):
    F, off, perm, split, reps = setup(p, k)
    q = F.q
    expect_cycles = (p ** (k - 1) - 1) // 2
    target = Counter({f"P{p}": 1})
    if expect_cycles:
        target[f"C{2 * p}"] = expect_cycles
    count, values = 0, Counter()
    for s in reps:
        for y in off:
            if y == s:
                continue
            r = compose(perm[s], perm[y])
            if perm_order(r) != p:
                continue
            count += 1
            G = residual_graph([perm[s], perm[y]])
            shapes = Counter(shape(G.subgraph(c)) for c in nx.connected_components(G))
            val = grundy(G)
            values[val] += 1
            if shapes != target or val != path_grundy(p):
                fails.append(f"wild q={q} s={s} y={y}: {dict(shapes)} G={val}")
    print(f"wild  q={q:>2}=({p}^{k}): {count} pairs, residual P{p}"
          + (f" + {expect_cycles} C{2*p}" if expect_cycles else "")
          + f" expected; Grundy values {dict(values)}; A002187({p})={path_grundy(p)}")


def check_pairs(p, k, fails):
    F, off, perm, split, reps = setup(p, k)
    q = F.q
    stats = Counter()
    for s in reps:
        for y in off:
            if y == s:
                continue
            r = compose(perm[s], perm[y])
            m = perm_order(r)
            if m < 3 or m % p == 0:
                continue
            torus_split = len(fixed(r)) == 2
            delta = int((q - 1 if torus_split else q + 1) % (2 * m) == 0)
            Gp = closure([perm[s], perm[y]])
            orbs = orbits(Gp, q + 1)
            rho = sum(1 for o in orbs if len(o) == m)
            G = residual_graph([perm[s], perm[y]])
            val = grundy(G)
            pred = 0 if m % 2 else (1 - delta) * path_grundy(m)
            if val != pred or (rho % 2) != (1 - delta):
                fails.append(f"pair q={q} m={m} rho={rho} delta={delta} G={val} pred={pred}")
            if m % 2 == 0 and delta == 1:
                stats[f"m even, delta=1, rho={rho}"] += 1
            stats["total"] += 1
    print(f"pairs q={q:>2}: {dict(sorted(stats.items()))}")


def check_triples(p, k, fails, rows):
    F, off, perm, split, reps = setup(p, k)
    q = F.q
    idx = {x: i for i, x in enumerate(off)}
    seen = set()
    for s in reps:
        for y in off:
            if y == s:
                continue
            r = compose(perm[s], perm[y])
            o = perm_order(r)
            if o < 2:
                continue
            if o % 2 == 0:
                zc = [x for x in off if perm[x] == _power(r, o // 2)]
                d_odd = True
                n = o // 2
            else:
                zc = [x for x in off if x not in (s, y)
                      and compose(perm[x], perm[s]) == compose(perm[s], perm[x])
                      and compose(perm[x], perm[y]) == compose(perm[y], perm[x])]
                d_odd = False
                n = o
            for z in zc:
                if n < 2 or (4 * n) % p == 0:
                    continue
                if det3(F, s, y, z) == 0:
                    continue  # collinear: not legal
                key = frozenset((idx[s], idx[y], idx[z]))
                if key in seen:
                    continue
                seen.add(key)
                gens = [perm[s], perm[y], perm[z]]
                Gp = closure(gens)
                if len(Gp) != 4 * n:
                    continue
                rot = _power(r, 1) if d_odd else compose(perm[z], r)  # an element of order 2n
                if perm_order(rot) != 2 * n:
                    fails.append(f"triple q={q}: rotation order mismatch")
                    continue
                torus_split = len(fixed(rot)) == 2
                hden = q - 1 if torus_split else q + 1
                h, delta = hden // (2 * n), int(hden % (4 * n) == 0)
                zp = perm[z]
                refl = [g for g in Gp if perm_order(g) == 2 and g != zp and compose(g, rot) != compose(rot, g)]
                classes = []
                for g in refl:
                    if not any(g in c for c in classes):
                        classes.append({compose(compose(x, g), _inverse(x)) for x in Gp})
                t = sum(1 for c in classes if len(fixed(next(iter(c)))) == 2)
                orbs = orbits(Gp, q + 1)
                f = sum(1 for o_ in orbs if len(o_) == 4 * n)
                G = residual_graph(gens)
                val = grundy(G)
                if d_odd:
                    pred = (f % 2) ^ (int(n % 2 == 0) * (t % 2))
                else:
                    pred = t % 2
                if val != pred:
                    fails.append(f"triple orbit formula q={q} n={n} d_odd={d_odd} t={t} G={val} pred={pred}")
                # Section 6 closed formulas (stated for the branch containing a split class).
                if t >= 1:
                    if d_odd:
                        closed = ((h - 1 - delta) // 2 % 2) ^ (int(n % 2 == 0) * (1 - delta))
                    else:
                        closed = 1 - delta
                    if val != closed:
                        fails.append(f"closed formula q={q} n={n} t={t} G={val} closed={closed}")
                if not d_odd:
                    # corrected eq:geometric-P: P <=> same splitting type <=> 4n | q -+ 1
                    if (val == 0) != (t % 2 == 0) or (val == 0) != (delta == 1):
                        fails.append(f"geometric-P q={q} n={n} t={t} delta={delta} G={val}")
                    if val == 0 and t != 2:
                        rows["even d, P with neither class split (t=0)"] += 1
                rows[(q, "split" if torus_split else "nonsplit", n, "odd" if d_odd else "even", h % 4, t, val)] += 1


def _power(f, e):
    g = tuple(range(len(f)))
    for _ in range(e):
        g = compose(f, g)
    return g


def _inverse(f):
    inv = [0] * len(f)
    for i, v in enumerate(f):
        inv[v] = i
    return tuple(inv)


def main():
    fails: list[str] = []
    print("== wild boundary (p | m) ==")
    for p, k in [(3, 1), (5, 1), (7, 1), (3, 2), (5, 2), (3, 3), (7, 2)]:
        check_wild(p, k, fails)
    print("== tame pairs ==")
    for p, k in [(7, 1), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1)]:
        check_pairs(p, k, fails)
    print("== tame triples D_{4n} ==")
    rows: Counter = Counter()
    for p, k in [(7, 1), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1)]:
        check_triples(p, k, fails, rows)
    special = rows.pop("even d, P with neither class split (t=0)", 0)
    # For each (q, torus, n, d parity): which t occur and with which values.
    summary: dict = {}
    for (q, tor, n, dpar, hm4, t, val), cnt in rows.items():
        summary.setdefault((q, tor, n, dpar, hm4), {}).setdefault(t, set()).add(val)
    for key in sorted(summary):
        q, tor, n, dpar, hm4 = key
        tv = ", ".join(f"t={t}:G={sorted(v)}" for t, v in sorted(summary[key].items()))
        print(f"  q={q:>2} {tor:<8} n={n} d {dpar:<4} h%4={hm4}: {tv}")
    print(f"even-d triple instances that are P with t=0: {special}")
    if fails:
        print(f"FAIL ({len(fails)}):")
        for line in fails[:20]:
            print("  " + line)
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
