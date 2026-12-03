#!/usr/bin/env python3
"""Independent checks for the eight-slot theorem (codimension four).

Self-contained (numpy only).  Nothing here is imported from the other
generators.  Subcommands:

  split   P [RADIUS] [NRANDOM] [SEED]   combinatorial case split on the tree
  hubs    P                             P = H on hub / double-fork shapes
  scan    P RADIUS N SEED               G = H by sampling on random octets
  scan-distinct P RADIUS N SEED         the same on eight distinct vertices
  replay  P RADIUS N SEED               replay the zero-excess proof (no sampling)
  exhaust P RADIUS N SEED JOBS          end-to-end G = H (N = 0: every multiset in the ball)
  replay-misses FILE                    proof replay on octets a scan failed to hit by sampling
  fivepin                               rank counts of the five-pin kernel

Conventions.  A tree vertex is (d, kind, a): the lattice O u + p^d O^2 with
u = (1, a) for kind 0 and u = (p a, 1) for kind 1.  The root is (0, 0, 0).
H is the saturated lattice of invariant multilinear forms that are integral
on the slot lattices; coordinates are values on words in the slot bases.
Because H is saturated, a set of elements of H spans H locally at p exactly
when its reductions modulo p have rank 14 in F_p^256.
"""
import itertools
import json
import random
import sys

import numpy as np

ROOT = (0, 0, 0)


# ---------------------------------------------------------------- tree
def anc(p, v, j):
    d, k, a = v
    if j == 0:
        return ROOT
    if k == 0:
        return (j, 0, a % p**j)
    return (j, 1, a % p ** (j - 1))


def children(p, v):
    d, k, a = v
    if d == 0:
        return [(1, 0, i) for i in range(p)] + [(1, 1, 0)]
    if k == 0:
        return [(d + 1, 0, a + i * p**d) for i in range(p)]
    return [(d + 1, 1, a + i * p ** (d - 1)) for i in range(p)]


def ball(p, r):
    out, layer = [ROOT], [ROOT]
    for _ in range(r):
        layer = [c for v in layer for c in children(p, v)]
        out += layer
    return out


def contact(p, v, w):
    m = min(v[0], w[0])
    j = 0
    while j < m and anc(p, v, j + 1) == anc(p, w, j + 1):
        j += 1
    return j


def dist(p, v, w):
    return v[0] + w[0] - 2 * contact(p, v, w)


def direction(p, v, w):
    """Edge at v leading to w (w != v)."""
    d = v[0]
    if w[0] > d and anc(p, w, d) == v:
        return anc(p, w, d + 1)
    return "up"


def basis(p, v):
    d, k, a = v
    if k == 0:
        return [[1, a], [0, p**d]]
    return [[p * a, 1], [p**d, 0]]


def leaves(p, cfg):
    U = sorted(set(cfg))
    if len(U) == 1:
        return 1
    return sum(1 for u in U if len({direction(p, u, w) for w in U if w != u}) == 1)


# ---------------------------------------------------------------- case split
def demand(p, v, pins):
    k = sum(1 for w in pins if w == v)
    t = len({direction(p, v, w) for w in pins if w != v})
    return k + t


def max_demand(p, pins):
    return max(demand(p, v, pins) for v in set(pins))


def optimal_triples(p, cfg):
    n = len(cfg)
    D = [[dist(p, cfg[i], cfg[j]) for j in range(n)] for i in range(n)]
    best, arg = None, []
    for I in itertools.combinations(range(n), 3):
        Q = [i for i in range(n) if i not in I]
        s = sum(D[a][b] for a, b in itertools.combinations(I, 2)) + sum(
            D[a][b] for a, b in itertools.combinations(Q, 2)
        )
        if best is None or s > best:
            best, arg = s, [I]
        elif s == best:
            arg.append(I)
    return arg


def W(p, cfg, S):
    n = len(cfg)
    Sc = [i for i in range(n) if i not in S]
    c = lambda T: sum(contact(p, cfg[a], cfg[b]) for a, b in itertools.combinations(T, 2))
    return sum(cfg[i][0] for i in S) + c(S) + c(Sc)


def hub_pattern(p, cfg):
    """Hub shapes of the dyadic report (lifting by singleton brackets)."""
    for v in set(cfg):
        m = cfg.count(v)
        if m < 3:
            continue
        dirs = {}
        for w in cfg:
            if w != v:
                dirs[direction(p, v, w)] = dirs.get(direction(p, v, w), 0) + 1
        pat = sorted(dirs.values())
        if m == 3 and pat == [1, 1, 3]:
            return True
        if m == 4 and pat in ([1, 1, 2], [1, 3]):
            return True
        if m == 5 and len(pat) <= 2:
            return True
        if m >= 6:
            return True
    return False


def double_fork(p, cfg):
    mult = {v: cfg.count(v) for v in set(cfg)}
    hubs = [v for v, m in mult.items() if m == 2]
    if len(hubs) != 2 or sorted(mult.values()) != [1, 1, 1, 1, 2, 2]:
        return False
    for v, x in (hubs, hubs[::-1]):
        dirs = {}
        for w in mult:
            if w != v:
                dirs.setdefault(direction(p, v, w), []).append(w)
        bridge = direction(p, v, x)
        if sorted(len(s) for s in dirs.values()) != [1, 1, 3]:
            return False
        if len(dirs[bridge]) != 3:
            return False
    return True


def classify(p, cfg):
    """Label by the first clause of the claimed dichotomy that applies."""
    opt = optimal_triples(p, cfg)
    n = len(cfg)
    for I in opt:
        pins = [cfg[i] for i in range(n) if i not in I]
        if max_demand(p, pins) <= p + 1:
            return "A"
    if p >= 5:
        return None
    if p == 3:
        mult = sorted(cfg.count(v) for v in set(cfg))
        if mult[-1] >= 4 and all(m == 1 for m in mult[:-1]):
            return "E"
        return None
    if leaves(p, cfg) <= 3:
        return "B"
    if hub_pattern(p, cfg):
        return "C"
    if double_fork(p, cfg):
        return "D"
    return None


def cmd_split(p, radius, nrandom, seed):
    rng = random.Random(seed)
    counts, bad, bad4 = {}, [], 0

    def one(cfg):
        nonlocal bad4
        lab = classify(p, cfg)
        counts[str(lab)] = counts.get(str(lab), 0) + 1
        if lab is None and len(bad) < 5:
            bad.append(cfg)
        return lab

    B2 = ball(p, 2)
    exhaustive = 0
    if p == 2:
        for cfg in itertools.combinations_with_replacement(B2, 8):
            one(list(cfg))
            exhaustive += 1
    Br = ball(p, radius)
    tested4 = 0
    for it in range(nrandom):
        k = rng.choice([3, 4, 5, 6, 8])
        pool = rng.sample(Br, min(k, len(Br))) if rng.random() < 0.7 else Br
        cfg = [rng.choice(pool) for _ in range(8)]
        one(cfg)
        if it % 10 == 0:
            m3 = min(W(p, cfg, S) for S in itertools.combinations(range(8), 3))
            m4 = min(W(p, cfg, S) for S in itertools.combinations(range(8), 4))
            tested4 += 1
            if m4 < m3:
                bad4 += 1
    print(json.dumps({"cmd": "split", "p": p, "radius": radius, "exhaustive_radius2": exhaustive,
                      "random": nrandom, "seed": seed, "labels": counts,
                      "unclassified_examples": bad, "four_set_tests": tested4,
                      "four_set_violations": bad4}))


# ---------------------------------------------------------------- lattices
def noncrossing(slots):
    if not slots:
        yield []
        return
    a = slots[0]
    for j in range(1, len(slots), 2):
        for left in noncrossing(slots[1:j]):
            for right in noncrossing(slots[j + 1:]):
                yield [(a, slots[j])] + left + right


def matching_tensor(n, M):
    T = np.zeros((2,) * n, dtype=object)
    for eps in itertools.product((0, 1), repeat=n):
        val = 1
        for a, b in M:
            if eps[a] == eps[b]:
                val = 0
                break
            if eps[a] == 1:
                val = -val
        T[eps] = val
    return T


def transform(T, bases):
    for i, B in enumerate(bases):
        Bm = np.array(B, dtype=object)
        T = np.moveaxis(np.tensordot(Bm, T, axes=([1], [i])), 0, i)
    return T


def val(p, x):
    if x == 0:
        return 10**9
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def primitive(p, vec):
    m = min(val(p, int(x)) for x in vec)
    if m >= 10**9:
        return None
    q = p**m
    return [int(x) // q for x in vec]


def left_dependency(p, rows):
    """A vector c mod p, not zero, with sum c_i rows_i = 0 mod p, or None."""
    r = len(rows)
    work = [([x % p for x in row], [1 if i == j else 0 for j in range(r)]) for i, row in enumerate(rows)]
    piv = []
    for row, comb in work:
        for prow, pcomb, pc in piv:
            f = row[pc]
            if f:
                for j in range(len(row)):
                    row[j] = (row[j] - f * prow[j]) % p
                for j in range(r):
                    comb[j] = (comb[j] - f * pcomb[j]) % p
        nz = next((j for j, x in enumerate(row) if x), None)
        if nz is None:
            return comb
        inv = pow(row[nz], -1, p)
        for j in range(len(row)):
            row[j] = row[j] * inv % p
        for j in range(r):
            comb[j] = comb[j] * inv % p
        piv.append((row, comb, nz))
    return None


def saturate(p, rows):
    rows = [primitive(p, r) for r in rows]
    while True:
        c = left_dependency(p, rows)
        if c is None:
            return rows
        j = max(i for i, x in enumerate(c) if x)
        new = [sum(c[i] * rows[i][t] for i in range(len(rows))) for t in range(len(rows[0]))]
        assert all(x % p == 0 for x in new)
        rows[j] = primitive(p, [x // p for x in new])


_HS = {}


def HS(p, verts):
    """Saturated basis of H on the given slot vertices, as int lists."""
    key = (p, tuple(verts))
    if key not in _HS:
        n = len(verts)
        bases = [basis(p, v) for v in verts]
        rows = [list(transform(matching_tensor(n, M), bases).reshape(-1)) for M in noncrossing(list(range(n)))]
        _HS[key] = saturate(p, rows)
    return _HS[key]


def sub_index(n, S):
    idx = np.zeros(2**n, dtype=np.int64)
    for w in range(2**n):
        bits = [(w >> (n - 1 - i)) & 1 for i in range(n)]
        x = 0
        for i in S:
            x = 2 * x + bits[i]
        idx[w] = x
    return idx


_IDX = {}


def idx8(S):
    if S not in _IDX:
        _IDX[S] = sub_index(8, S)
    return _IDX[S]


class Ech:
    def __init__(self, p):
        self.p, self.rows, self.piv = p, [], []

    def add(self, v):
        p = self.p
        v = np.array(v, dtype=np.int64) % p
        for r, pv in zip(self.rows, self.piv):
            if v[pv]:
                v = (v - v[pv] * r) % p
        nz = np.nonzero(v)[0]
        if len(nz) == 0:
            return False
        v = v * pow(int(v[nz[0]]), -1, p) % p
        self.rows.append(v)
        self.piv.append(int(nz[0]))
        return True

    @property
    def rank(self):
        return len(self.rows)


def proper_products(p, cfg, ech, sizes=(2, 4)):
    """Add all products of saturated lattices on complementary proper supports."""
    n = 8
    for k in sizes:
        for S in itertools.combinations(range(n), k):
            if k == 4 and 0 not in S:
                continue
            T = tuple(i for i in range(n) if i not in S)
            hS = [np.array([x % p for x in r], dtype=np.int64) for r in HS(p, [cfg[i] for i in S])]
            hT = [np.array([x % p for x in r], dtype=np.int64) for r in HS(p, [cfg[i] for i in T])]
            iS, iT = idx8(S), idx8(T)
            for a in hS:
                for b in hT:
                    ech.add(a[iS] * b[iT] % p)
                    if ech.rank == 14:
                        return


def divisor_products(p, cfg, ech):
    n = 8
    prim = {}
    for a, b in itertools.combinations(range(n), 2):
        prim[(a, b)] = np.array([x % p for x in HS(p, [cfg[a], cfg[b]])[0]], dtype=np.int64)

    def matchings(slots):
        if not slots:
            yield []
            return
        a = slots[0]
        for j in range(1, len(slots)):
            rest = slots[1:j] + slots[j + 1:]
            for m in matchings(rest):
                yield [(a, slots[j])] + m

    for M in matchings(list(range(n))):
        v = np.ones(256, dtype=np.int64)
        for a, b in M:
            v = v * prim[(a, b)][idx8((a, b))] % p
        ech.add(v)


def det_int(M):
    """Fraction-free Bareiss determinant of an integer matrix."""
    M = [list(r) for r in M]
    n, sign, prev = len(M), 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k]), None)
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[-1][-1]


def association_tensor(rows):
    """Standard-coordinate tensor of det(rows_i (x) w_i), rows of length 4."""
    T = np.zeros((2,) * 8, dtype=object)
    for I in itertools.combinations(range(8), 4):
        eps = tuple(0 if i in I else 1 for i in range(8))
        M = [list(rows[i]) + [0] * 4 if eps[i] == 0 else [0] * 4 + list(rows[i]) for i in range(8)]
        T[eps] = det_int(M)
    return T


def association_vector(p, cfg, rows):
    T = transform(association_tensor(rows), [basis(p, v) for v in cfg])
    return primitive(p, list(T.reshape(-1)))


def nu3(y):
    a, b = y
    return [a**3, a * a * b, a * b * b, b**3]


def nu3_coefficients(y, w):
    """Rows c_0..c_3 with nu3(a y + b w) = sum_k a^(3-k) b^k c_k."""
    def mul(f, g):
        h = [0] * (len(f) + len(g) - 1)
        for i, x in enumerate(f):
            for j, z in enumerate(g):
                h[i + j] += x * z
        return h
    s, t = [y[0], w[0]], [y[1], w[1]]
    comps = [mul(mul(s, s), s), mul(mul(s, s), t), mul(mul(s, t), t), mul(mul(t, t), t)]
    return [[comps[c][k] for c in range(4)] for k in range(4)]


def ray_rows(p, cfg, rng):
    """Veronese rows on primitive continuations of the slot rays, or single
    coefficient rows of such a Veronese row (the family used in the proofs)."""
    rows = []
    for v in cfg:
        B = basis(p, v)
        c0 = rng.choice([c for c in range(-5, 6) if c % p])
        c1 = rng.randint(-8, 8)
        y = [c0 * B[0][0] + c1 * B[1][0], c0 * B[0][1] + c1 * B[1][1]]
        if rng.random() < 0.6:
            rows.append(nu3(y))
        else:
            rows.append(nu3_coefficients(y, B[1])[rng.randrange(4)])
    return rows


def kernel_rows(p, cfg, rng):
    """The linear family of the five-pin kernel theorem on a random quintet."""
    Q = rng.sample(range(8), 5)
    rest = [i for i in range(8) if i not in Q]
    rows = [None] * 8
    for i, r in zip(rest, ([1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 0])):
        rows[i] = r
    for i in Q:
        B = basis(p, cfg[i])
        c0 = rng.choice([c for c in range(-5, 6) if c % p])
        c1 = rng.randint(-8, 8)
        u = [c0 * B[0][0] + c1 * B[1][0], c0 * B[0][1] + c1 * B[1][1]]
        rows[i] = [rng.randint(-3, 3) * p ** rng.randint(0, 3), rng.randint(-3, 3) * p ** rng.randint(0, 3)] + u
    return rows


def random_rows(p, cfg, rng):
    mode = rng.random()
    if mode < 0.35:
        return ray_rows(p, cfg, rng)
    if mode < 0.7:
        return kernel_rows(p, cfg, rng)
    mode = rng.random()
    if mode < 0.5:
        return [[rng.randint(-4, 4) for _ in range(4)] for _ in range(8)]
    rows = []
    for v in cfg:
        B = basis(p, v)
        c0, c1 = rng.randint(-3, 3), rng.randint(-3, 3)
        y = [c0 * B[0][0] + c1 * B[1][0], c0 * B[0][1] + c1 * B[1][1]]
        if y == [0, 0]:
            y = B[0]
        rows.append(nu3(y) if mode < 0.8 else [rng.randint(-4, 4) * t + rng.randint(-1, 1) for t in nu3(y)])
    return rows


def generation(p, cfg, rng, max_assoc=3000):
    """(rank of proper products, associations used to reach 14 or None)."""
    ech = Ech(p)
    proper_products(p, cfg, ech)
    r0 = ech.rank
    used = 0
    while ech.rank < 14 and used < max_assoc:
        vec = association_vector(p, cfg, random_rows(p, cfg, rng))
        used += 1
        if vec is not None:
            ech.add([x % p for x in vec])
    return r0, (used if ech.rank == 14 else None)


def descend(p, v, word):
    for i in word:
        v = children(p, v)[i]
    return v


def cmd_hubs(p):
    """P = H on the hub shapes and on double forks (dyadic report)."""
    rng = random.Random(11)
    R = ROOT
    kids = children(p, R)
    out = {"cmd": "hubs", "p": p, "tested": 0, "failures": [], "divisor_only_rank_double_fork": []}

    def arm(first, rng, size):
        """size vertices inside the arm through child `first`, random shape."""
        vs = []
        for _ in range(size):
            v = first
            for _ in range(rng.randint(0, 3)):
                v = rng.choice(children(p, v))
            vs.append(v)
        return vs

    shapes = [(3, [3, 1, 1]), (4, [2, 1, 1]), (4, [3, 1]), (5, [2, 1]), (5, [3]), (6, [2])]
    if p == 3:
        # the ternary residual case: one vertex of multiplicity >= 4, the rest single
        shapes = []
        B3 = [v for v in ball(p, 3) if v != R]
        for m in (4, 5, 6):
            for _ in range(150):
                cfg = [R] * m + rng.sample(B3, 8 - m)
                ech = Ech(p)
                proper_products(p, cfg, ech)
                out["tested"] += 1
                if ech.rank != 14:
                    out["failures"].append({"shape": ["E", m], "cfg": cfg, "rank": ech.rank})
    for m, pat in shapes:
        for _ in range(40):
            ds = rng.sample(kids, len(pat))
            cfg = [R] * m
            for d0, size in zip(ds, pat):
                cfg += arm(d0, rng, size)
            ech = Ech(p)
            proper_products(p, cfg, ech)
            out["tested"] += 1
            if ech.rank != 14:
                out["failures"].append({"shape": [m, pat], "cfg": cfg, "rank": ech.rank})
    if p == 2:
        for D in (1, 2, 3, 4):
            for trial in range(12):
                x = R
                for _ in range(D):
                    x = children(p, x)[0] if x == R else rng.choice(children(p, x))
                first = direction(p, R, x)
                la, lb = [k for k in kids if k != first]
                a = descend(p, la, [rng.randrange(p) for _ in range(rng.randint(0, 3))])
                b = descend(p, lb, [rng.randrange(p) for _ in range(rng.randint(0, 3))])
                cx = children(p, x)
                c = descend(p, cx[0], [rng.randrange(p) for _ in range(rng.randint(0, 3))])
                d = descend(p, cx[1], [rng.randrange(p) for _ in range(rng.randint(0, 3))])
                cfg = [R, R, x, x, a, b, c, d]
                assert double_fork(p, cfg) and leaves(p, cfg) == 4
                ech = Ech(p)
                proper_products(p, cfg, ech)
                out["tested"] += 1
                if ech.rank != 14:
                    out["failures"].append({"shape": "double-fork", "cfg": cfg, "rank": ech.rank})
                if trial == 0:
                    e2 = Ech(p)
                    divisor_products(p, cfg, e2)
                    out["divisor_only_rank_double_fork"].append([D, e2.rank])
    print(json.dumps(out))


def cmd_scan(p, radius, n, seed, distinct=False):
    rng = random.Random(seed)
    Br = ball(p, radius)
    hist, fails, needs = {}, [], 0
    for _ in range(n):
        k = rng.choice([2, 3, 4, 5, 6, 8])
        pool = rng.sample(Br, min(k, len(Br))) if rng.random() < 0.75 else Br
        cfg = [rng.choice(pool) for _ in range(8)]
        if distinct:
            cfg = rng.sample(Br, 8)
        r0, used = generation(p, cfg, rng)
        hist[r0] = hist.get(r0, 0) + 1
        if r0 < 14:
            needs += 1
        if used is None:
            fails.append({"cfg": cfg, "rankP": r0, "label": classify(p, cfg)})
        _HS.clear()
    print(json.dumps({"cmd": "scan-distinct" if distinct else "scan", "p": p, "radius": radius, "n": n, "seed": seed,
                      "rank_of_proper_products_histogram": {str(k): v for k, v in sorted(hist.items())},
                      "octets_needing_a_fourfold_class": needs,
                      "not_generated_within_sample": fails[:5], "n_not_generated": len(fails)}))


# ---------------------------------------------------------------- proof replay
def vertex_of(p, M):
    """Tree vertex of the Z_p-lattice spanned by the rows of an integer matrix."""
    c = min(val(p, x) for r in M for x in r)
    M = [[x // p**c for x in r] for r in M]
    d = val(p, M[0][0] * M[1][1] - M[0][1] * M[1][0])
    if d == 0:
        return ROOT
    u = M[0] if (M[0][0] % p or M[0][1] % p) else M[1]
    q = p**d
    if u[0] % p:
        return (d, 0, u[1] * pow(u[0], -1, q) % q)
    return (d, 1, (u[0] * pow(u[1], -1, q) % q) // p)


def reroot(p, cfg, v0):
    """The same configuration in coordinates where v0 is the root."""
    B0 = basis(p, v0)
    adj = [[B0[1][1], -B0[0][1]], [-B0[1][0], B0[0][0]]]
    out = []
    for v in cfg:
        B = basis(p, v)
        out.append(vertex_of(p, [[sum(B[i][k] * adj[k][j] for k in range(2)) for j in range(2)] for i in range(2)]))
    return out


def br(a, b):
    return a[0] * b[1] - a[1] * b[0]


def replay_A(p, cfg, rng):
    """Replay the zero-excess proof: coefficient determinants + five-pin kernel.

    Returns a dict; 'rank' == 14 certifies G = H for this octet using only
    single association determinants (no proper products are added)."""
    n = 8
    choice = None
    for I in optimal_triples(p, cfg):
        pins = [cfg[i] for i in range(n) if i not in I]
        if max_demand(p, pins) <= p + 1:
            choice = I
            break
    if choice is None:
        return {"status": "no zero-excess optimal triple"}
    I = choice
    Q = [i for i in range(n) if i not in I]
    c2 = reroot(p, cfg, cfg[Q[0]])
    assert [dist(p, c2[a], c2[b]) for a in range(n) for b in range(n)] == \
        [dist(p, cfg[a], cfg[b]) for a in range(n) for b in range(n)]
    Bs = [basis(p, v) for v in c2]
    # pinned continuations with exact truncated contacts
    for _ in range(20000):
        y = {}
        for j in Q:
            c1 = rng.randint(-40, 40)
            y[j] = [Bs[j][0][0] + c1 * Bs[j][1][0], Bs[j][0][1] + c1 * Bs[j][1][1]]
        if all(val(p, br(y[a], y[b])) == contact(p, c2[a], c2[b]) for a, b in itertools.combinations(Q, 2)):
            break
    else:
        return {"status": "no exact pinned continuation found"}
    w = W(p, c2, list(I))
    ech = Ech(p)
    integral = True
    coeff = {i: nu3_coefficients(Bs[i][0], Bs[i][1]) for i in I}
    for ks in itertools.product(range(4), repeat=3):
        rows = [None] * n
        for j in Q:
            rows[j] = nu3(y[j])
        for i, k in zip(I, ks):
            rows[i] = coeff[i][k]
        T = transform(association_tensor(rows), Bs).reshape(-1)
        if any(int(x) % p**w for x in T):
            integral = False
            continue
        ech.add([(int(x) // p**w) % p for x in T])
    r_coeff = ech.rank
    fam = []
    for t in range(10):
        xy = [0] * 10
        xy[t] = 1
        rows = [None] * n
        for a, j in enumerate(Q):
            rows[j] = [xy[a], xy[5 + a]] + y[j]
        for i, r in zip(I, ([1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 0])):
            rows[i] = r
        fam.append([int(x) for x in transform(association_tensor(rows), Bs).reshape(-1)])
    q = 2**61 - 1
    indep = []
    for f in fam:
        if rank_mod(indep + [f], q) > len(indep):
            indep.append(f)
    ker = saturate(p, indep)
    for k in ker:
        ech.add([x % p for x in k])
    return {"status": "ok", "integral": integral, "coefficient_rank": r_coeff,
            "kernel_rank": len(ker), "rank": ech.rank}


def cmd_replay(p, radius, n, seed):
    rng = random.Random(seed)
    Br = ball(p, radius)
    tally, bad = {}, []
    for it in range(n):
        if it % 2:
            cfg = rng.sample(Br, 8)
        else:
            pool = rng.sample(Br, rng.choice([3, 4, 5, 6, 8]))
            cfg = [rng.choice(pool) for _ in range(8)]
        res = replay_A(p, cfg, rng)
        key = res["status"] if res["status"] != "ok" else \
            "ok" if (res["rank"] == 14 and res["integral"] and res["coefficient_rank"] >= 8 and res["kernel_rank"] == 6) else "FAIL"
        tally[key] = tally.get(key, 0) + 1
        if key in ("FAIL", "no exact pinned continuation found") and len(bad) < 5:
            bad.append({"cfg": cfg, "res": res})
    print(json.dumps({"cmd": "replay", "p": p, "radius": radius, "n": n, "seed": seed,
                      "tally": tally, "bad": bad}))


def verify(args):
    """End-to-end: 'P' if proper products generate, 'assoc' if the replayed
    determinants generate, otherwise a failure record."""
    p, cfg, seed = args
    cfg = list(cfg)
    ech = Ech(p)
    proper_products(p, cfg, ech)
    _HS.clear()
    if ech.rank == 14:
        return "P"
    res = replay_A(p, cfg, random.Random(seed))
    if res["status"] == "ok" and res["rank"] == 14 and res["integral"]:
        return "assoc"
    return json.dumps({"cfg": cfg, "rankP": ech.rank, "res": res})


def cmd_exhaust(p, radius, n, seed, jobs):
    from multiprocessing import Pool
    Br = ball(p, radius)
    rng = random.Random(seed)
    if n == 0:
        work = [(p, cfg, seed) for cfg in itertools.combinations_with_replacement(Br, 8)]
    else:
        work = []
        for it in range(n):
            pool = Br if it % 2 else rng.sample(Br, rng.choice([3, 4, 5, 6, 8]))
            work.append((p, tuple(rng.choice(pool) for _ in range(8)), seed + it))
    tally, bad = {}, []
    with Pool(jobs) as P:
        for r in P.imap_unordered(verify, work, chunksize=64):
            key = r if r in ("P", "assoc") else "FAIL"
            tally[key] = tally.get(key, 0) + 1
            if key == "FAIL" and len(bad) < 5:
                bad.append(json.loads(r))
    print(json.dumps({"cmd": "exhaust", "p": p, "radius": radius, "n": n or len(work),
                      "exhaustive": n == 0, "seed": seed, "tally": tally, "failures": bad}))


# ---------------------------------------------------------------- five pins
def rank_mod(rows, q):
    rows = [[x % q for x in r] for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        pr = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if pr is None:
            continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        inv = pow(rows[rk][c], -1, q)
        rows[rk] = [x * inv % q for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(x - f * y) % q for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def pin_eval(T, pins):
    """Evaluate slots 0..4 of an 8-slot tensor at the pins; flat length 8."""
    for u in pins:
        T = np.tensordot(np.array(u, dtype=object), T, axes=([0], [0]))
    return [int(x) for x in T.reshape(-1)]


def cmd_fivepin():
    q = 2**61 - 1
    inv = [matching_tensor(8, M) for M in noncrossing(list(range(8)))]
    tests = [
        [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3)],
        [(1, 0), (1, 2), (1, 4), (1, 8), (1, 16)],
        [(1, 1), (1, 3), (1, 5), (1, 9), (1, 17)],
        [(3, 1), (1, 1), (9, 1), (27, 1), (0, 1)],
        [(1, -1), (1, 1), (1, 0), (0, 1), (2, 1)],
    ]
    rng = random.Random(5)
    for _ in range(5):
        while True:
            t = [(rng.randint(-9, 9), rng.randint(-9, 9)) for _ in range(5)]
            if all(a[0] * b[1] - a[1] * b[0] for a, b in itertools.combinations(t, 2)):
                break
        tests.append(t)
    out = []
    for pins in tests:
        ev_rank = rank_mod([pin_eval(T, pins) for T in inv], q)
        fam, all_zero = [], True
        for j in range(10):
            xy = [0] * 10
            xy[j] = 1
            rows = [[xy[i], xy[5 + i], pins[i][0], pins[i][1]] for i in range(5)]
            rows += [[1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 0]]
            T = association_tensor(rows)
            # linear part in the parameters: subtract the value at zero parameters
            rows0 = [[0, 0, pins[i][0], pins[i][1]] for i in range(5)] + rows[5:]
            T = T - association_tensor(rows0)
            if any(pin_eval(T, pins)):
                all_zero = False
            fam.append([int(x) for x in T.reshape(-1)])
        out.append({"pins": pins, "evaluation_rank": ev_rank,
                    "association_family_rank": rank_mod(fam, q),
                    "family_vanishes_on_pins": all_zero})
    ok = all(o["evaluation_rank"] == 8 and o["association_family_rank"] == 6 and o["family_vanishes_on_pins"] for o in out)
    print(json.dumps({"cmd": "fivepin", "all_ok": ok, "cases": out}))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "split":
        p = int(sys.argv[2])
        cmd_split(p, int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif cmd == "hubs":
        cmd_hubs(int(sys.argv[2]))
    elif cmd == "scan":
        cmd_scan(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif cmd == "scan-distinct":
        cmd_scan(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), distinct=True)
    elif cmd == "replay":
        cmd_replay(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif cmd == "exhaust":
        cmd_exhaust(*[int(x) for x in sys.argv[2:7]])
    elif cmd == "replay-misses":
        # proof replay on the octets a scan record lists as missed by random sampling
        out = []
        for line in open(sys.argv[2]):
            d = json.loads(line)
            if d["cmd"].startswith("scan"):
                for m in d["not_generated_within_sample"]:
                    cfg = [tuple(v) for v in m["cfg"]]
                    res = replay_A(d["p"], cfg, random.Random(1))
                    out.append({"p": d["p"], "cfg": m["cfg"], "replay": res})
        print(json.dumps({"cmd": "replay-misses", "n": len(out),
                          "all_generated": all(o["replay"].get("rank") == 14 and o["replay"].get("integral") for o in out),
                          "cases": out}))
    elif cmd == "fivepin":
        cmd_fivepin()
    else:
        raise SystemExit("unknown subcommand")
