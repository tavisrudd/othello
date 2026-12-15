#!/usr/bin/env python3
"""Brute-force controls for C1645 Theorems 5 and 7, C1647 Theorem 5 and C1642 A, B, D.

Standard library only. Each reference side is computed from raw readings.
"""
import random
import sys
from math import comb
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "C1645"))
from check_contexts import box, le, outside, read, sub, tables  # noqa: E402


def ordered_lists(s, r):
    job = lambda a, b, v: (((a, b), v),)
    units = [job(0, 1, 1)] * r
    out = [units]
    for i in range(1, s // 2 + 1):
        x = s + 1 - i
        out.append([job(x, j, j + 1) for j in range(r + 1)] + [job(i, 0, r + 2)] + units)
    if s % 2:
        out.append([job((s + 1) // 2, 0, 1)] + units)
    return out


def binary(s, r):
    """All 0/1 monotone tables that vanish at the origin, as column thresholds."""
    for low in combinations_with_replacement(range(r + 2), s + 1):
        low = low[::-1]
        if low[0] >= 1:
            yield {(i, j): int(j >= low[i]) for i in range(s + 1) for j in range(r + 1)}


def check_lists(s, r):
    B, L = (s, r), ordered_lists(s, r)
    assert len(L) == (s + 1) // 2 + 1
    gs = [outside(l[:m], B) for l in L for m in range(len(l) + 1)]
    T = list(binary(s, r))
    assert len({tuple(read(V, g, B) for g in gs) for V in T}) == len(T)
    print(f"C1645 Thm 5: B={B}, {len(L)} lists identify all {len(T)} binary components")


def check_classes(B, H, rng, trials, nfam):
    """Theorem 7: class count and minimum number of tests, by exhaustive search."""
    cells = box(B)[1:]
    tabs = list(tables(B, H))
    most = 0
    for _ in range(trials):
        fams = []
        for _ in range(nfam):
            loads = rng.sample(cells, rng.randint(1, min(2, len(cells))))
            fams.append(tuple((w, rng.randint(1, 3)) for w in loads))
        tests = [c for k in range(nfam + 1) for c in combinations(fams, k)]
        tests = rng.sample(tests, min(len(tests), 7))       # arbitrary permitted family
        gs = [outside(T, B) for T in tests]
        sig = [tuple(read(V, g, B) for V in tabs) for g in gs]
        full = len(set(zip(*sig)))
        brute = next(k for k in range(len(tests) + 1) for c in combinations(sig, k)
                     if (len(set(zip(*c))) if c else 1) == full)
        Z = {frozenset((x, a) for x in cells for a in range(1, H + 1)
                       if a >= j + g[B] - g[sub(B, x)]) for g in gs for j in range(1, H + 1)}
        Z.discard(frozenset())
        unions = {frozenset()}
        for z in Z:
            unions |= {u | z for u in unions}
        irr = {z for z in Z if frozenset().union(*[y for y in Z if y < z]) != z}
        shift = lambda z: frozenset((x, a + 1) for x, a in z if a < H)
        reach = set()
        for z in irr:
            y = shift(z)
            while y:
                reach.add(y)
                y = shift(y)
        assert len(unions) == full and len(irr - reach) == brute
        most = max(most, brute)
    print(f"C1645 Thm 7: B={B} H={H}, {trials} random menu catalogues match, up to {most} tests")


def check_delay(r):
    """C1647 Theorem 5: shortest delay from raw edits equals equality of H_k."""
    cells = box((r, r))[1:]
    n = len(cells)
    idx = {a: i for i, a in enumerate(cells)}
    below = [sum(1 << idx[c] for c in cells if c != a and le(c, a)) for a in cells]
    read_all = lambda x: tuple(bool(x & (below[i] | 1 << i)) for i in range(n))
    cls = [read_all(x) for x in range(1 << n)]
    num = {}
    cls = [num.setdefault(c, len(num)) for c in cls]
    for k in range(n + 1):
        H = [sum(1 << i for i in range(n) if x >> i & 1 and (x & below[i]).bit_count() <= k)
             for x in range(1 << n)]
        pairs = set(zip(cls, H))
        assert len(pairs) == len(set(cls)) == len(set(H))
        if len(set(H)) == 1 << n:
            assert k == n - 1
            break
        num = {}
        cls = [num.setdefault((cls[x],) + tuple(cls[x | 1 << i] for i in range(n))
                              + tuple(cls[x & ~(1 << i)] for i in range(n)), len(num))
               for x in range(1 << n)]
    print(f"C1647 Thm 5: r={r}, k-edit classes equal H_k for every k, first full at k={n - 1}")


def refine(states, obs, edits, step):
    """Yield the raw classes after 0, 1, 2, ... further edits."""
    def number(keys):
        num = {}
        return {x: num.setdefault(v, len(num)) for x, v in keys.items()}
    cls = number({x: obs(x) for x in states})
    while True:
        yield cls
        cls = number({x: (cls[x],) + tuple(cls[step(x, e)] for e in edits) for x in states})


def check_regions(n, rng, trials):
    """C1642 Theorem B: OR tests on regions, one availability bit per label."""
    for _ in range(trials):
        W = [rng.randrange(1, 1 << n) for _ in range(rng.randint(1, 5))]
        seen = 0
        for w in W:
            seen |= w
        horizon = max(min(w.bit_count() for w in W if w >> i & 1) - 1
                      for i in range(n) if seen >> i & 1)
        edits = [(i, v) for i in range(n) for v in (0, 1)]
        step = lambda x, e: x | 1 << e[0] if e[1] else x & ~(1 << e[0])
        run = refine(range(1 << n), lambda x: tuple(bool(x & w) for w in W), edits, step)
        for k, cls in zip(range(n), run):
            U = {0}
            for w in W:
                labs = [i for i in range(n) if w >> i & 1]
                for m in range(min(k, len(labs)) + 1):
                    for D in combinations(labs, m):
                        z = w & ~sum(1 << i for i in D)
                        U |= {u | z for u in U}
            assert len(U) == len(set(cls.values()))
            assert (len(U) == 1 << seen.bit_count()) == (k >= horizon)
    print(f"C1642 Thm B: {trials} random region families on {n} labels, every k")


def check_scores(r, S):
    """C1642 Theorem A: exact quotient for one editable score per cell."""
    cells = box((r, r))[1:]
    n = len(cells)
    down = [[j for j in range(n) if le(cells[j], cells[i])] for i in range(n)]
    states = list(product(range(S + 1), repeat=n))
    edits = [(i, v) for i in range(n) for v in range(S + 1)]
    step = lambda x, e: x[:e[0]] + (e[1],) + x[e[0] + 1:]
    run = refine(states, lambda x: tuple(max(x[j] for j in d) for d in down), edits, step)
    for k, cls in zip(range(n), run):
        kept = {x: tuple(x[i] if x[i] and sum(j != i and x[j] >= x[i] for j in down[i]) <= k
                         else 0 for i in range(n)) for x in states}
        assert len({(cls[x], kept[x]) for x in states}) == len(set(cls.values())) \
            == len(set(kept.values()))
        top = {x: tuple(tuple(sorted((x[j] for j in d), reverse=True)[:k + 1]) for d in down)
               for x in states}
        assert len({(cls[x], top[x]) for x in states}) == len(set(top.values())) \
            == len(set(cls.values()))
    print(f"C1642 Thm A quotient and top-(k+1) table: r={r} S={S}, every k")


def check_cover(rng, trials):
    """C1642 Theorem D: two-resource menus realize arbitrary subsets of an antichain."""
    for _ in range(trials):
        n = rng.randint(2, 5)
        B = (n, n)
        anti = [(i + 1, n - i) for i in range(n)]
        A = {a for a in anti if rng.random() < .5} or {anti[0]}
        g = outside([tuple((sub(B, a), 1) for a in A)], B)
        Z = {x for x in box(B) if g[sub(B, x)] == g[B]}
        assert Z & set(anti) == A and Z == {x for x in box(B) if any(le(x, a) for a in A)}
    print(f"C1642 Thm D gadget: {trials} random subsets realized exactly")


def check_one_edit(rng, trials, q, n):
    """C1642 Theorem E: with k = q - 2 edits, fewest tests = fewest q-cliques covering edges."""
    k, hard = q - 2, 0
    edits = [(i, v) for i in range(n) for v in (0, 1)]
    step = lambda x, e: x | 1 << e[0] if e[1] else x & ~(1 << e[0])

    def classes(W):
        run = refine(range(1 << n), lambda x: tuple(bool(x & w) for w in W), edits, step)
        for j, cls in enumerate(run):
            if j == k:
                return len(set(cls.values()))

    for _ in range(trials):
        cliques = [sum(1 << i for i in c) for c in combinations(range(n), q)]
        W = rng.sample(cliques, rng.randint(2, min(6, len(cliques))))
        pairs = lambda F: {(i, j) for w in F for i, j in combinations(range(n), 2)
                           if w >> i & 1 and w >> j & 1}
        full = classes(W)
        for m in range(1, len(W) + 1):
            for F in combinations(W, m):
                assert (classes(F) == full) == (pairs(F) == pairs(W))
            if any(pairs(F) == pairs(W) for F in combinations(W, m)):
                hard += m < len(W)
                break
    print(f"C1642 Thm E: {trials} random families, q={q} k={k} n={n}; {hard} allow dropping a test")


def unions(regions, k):
    """Distinct unions of regions with at most k labels removed (Theorem B)."""
    U = {0}
    for w in regions:
        labs = [i for i in range(w.bit_length()) if w >> i & 1]
        for m in range(min(k, len(labs)) + 1):
            for D in combinations(labs, m):
                z = w & ~sum(1 << i for i in D)
                if z not in U:
                    U |= {u | z for u in U}
    return U


def check_free_combination(rng, trials, q, n):
    """C1642 Theorem E with every union of clique menus also permitted as a test."""
    k = q - 2
    M = 2 * n + 1
    B, cell = (M, M), lambda i: (i + 1, n - i)
    for _ in range(trials):
        cl = rng.sample(list(combinations(range(n), q)), rng.randint(2, 4))
        # Raw menu readings: the combined test is 1 + OR over the union.
        g = outside([tuple((sub(B, cell(i)), 1) for i in c) for c in cl], B)
        assert g[B] == 1
        assert {i for i in range(n) if g[sub(B, cell(i))] == 1} == set().union(*cl)
        base = [sum(1 << i for i in c) for c in cl]
        tests = set()
        for m in range(1, len(base) + 1):
            for F in combinations(base, m):
                w = 0
                for f in F:
                    w |= f
                tests.add(w)
        full = len(unions(tests, k))
        pairs = lambda F: {e for w in F for e in combinations(range(n), 2)
                           if w >> e[0] & 1 and w >> e[1] & 1}
        cover = next(m for m in range(1, 9) for F in combinations(base, m)
                     if pairs(F) == pairs(base))
        best = next(m for m in range(1, 9) for F in combinations(tests, m)
                    if len(unions(F, k)) == full)
        assert full == len(unions(base, k)) and best == cover
    print(f"C1642 Thm E, free combination: {trials} families, q={q} k={k} n={n}")


def check_padding(rng, trials, n, k):
    """C1642 Theorem G: padded k-edit counts recover the static count."""
    for _ in range(trials):
        W = [rng.randrange(1, 1 << n) for _ in range(rng.randint(1, 5))]
        N = [len(unions(W, j)) for j in range(k + 1)]
        C = []
        for m in range(k + 1):
            pad = ((1 << m) - 1) << n
            C.append(len(unions([w | pad for w in W] + [1 << n + i for i in range(m)], k)))
            assert C[m] == sum(comb(m, d) * N[k - d] for d in range(m + 1))
        for m in range(k + 1):
            C[m] -= sum(comb(m, d) * C[d] for d in range(m))
        assert C[k] == N[0]
    print(f"C1642 Thm G: {trials} random families, n={n} k={k}, static count recovered")


def unit_distance(fam, x, y, S, B):
    """C1642 Theorem H. x, y map options to (availability, score)."""
    best = float("inf")
    for t in range(1, S + 1):
        table = {(0, 0): 0}
        for F in fam:
            state = {(0, 0): 0}
            for l in F:
                cost = {}
                for a in (None, 0, 1):
                    for v in [None] + list(range(S + 1)):
                        o = tuple(int((u[l][0] if a is None else a)
                                      and (u[l][1] if v is None else v) >= t) for u in (x, y))
                        c = (a is not None) + (v is not None)
                        cost[o] = min(cost.get(o, 9), c)
                new = {}
                for (p, r_), c in state.items():
                    for (u, v), d in cost.items():
                        o = (p | u, r_ | v)
                        new[o] = min(new.get(o, 10 ** 9), c + d)
                state = new
            new = {}
            for (p, r_), c in table.items():
                for (u, v), d in state.items():
                    o = (min(B, p + u), min(B, r_ + v))
                    new[o] = min(new.get(o, 10 ** 9), c + d)
            table = new
        best = min([best] + [c for (p, r_), c in table.items() if p != r_])
    return best


def check_unit(fam, S, B):
    n = sum(map(len, fam))
    states = list(product(product((0, 1), range(S + 1)), repeat=n))
    edits = [(l, j, v) for l in range(n) for j, vs in ((0, (0, 1)), (1, range(S + 1))) for v in vs]

    def step(x, e):
        l, j, v = e
        return x[:l] + ((v, x[l][1]) if j == 0 else (x[l][0], v),) + x[l + 1:]

    def obs(x):
        top = sorted((max([0] + [x[l][1] for l in F if x[l][0]]) for F in fam), reverse=True)
        return tuple(sum(top[:b]) for b in range(1, B + 1))

    first = {}
    todo = list(combinations(states, 2))
    for k, cls in enumerate(refine(states, obs, edits, step)):
        rest = [p for p in todo if cls[p[0]] == cls[p[1]]]
        first.update((p, k) for p in todo if cls[p[0]] != cls[p[1]])
        todo = rest
        if not todo:
            break
    assert all(unit_distance(fam, x, y, S, B) == k for (x, y), k in first.items())
    print(f"C1642 Thm H: families {fam}, S={S} B={B}, {len(first)} pairs, longest {max(first.values())}")


def preserves(F, R, k):
    """Is every W minus D, with W in R and |D| <= k, a union of such sets from F?

    A label v of z is recovered exactly when some region in F contains v and
    has at most k labels outside z.
    """
    for w in R:
        z = w
        while z:
            if (w & ~z).bit_count() <= k:
                got = 0
                for f in F:
                    if (f & ~z).bit_count() <= k:
                        got |= f & z
                if got != z:
                    return False
            z = (z - 1) & w
    return True


def check_growing_k(rng, trials, n, full_grid):
    """C1642 Theorem E': a common base P under triangle regions, k = |P| + 1."""
    M = n + 2
    B, anti = (M, M), [(i + 1, n - i) for i in range(n)]
    P = [x for x in box(B)[1:] if any(le(x, a) and x != a for a in anti)]
    if full_grid:
        labels = anti + P
    else:
        P = rng.sample(P, 2)                 # restricted catalogue, any base
        labels = anti + P
    k, idx = len(P) + 1, {x: i for i, x in enumerate(labels)}
    for _ in range(trials):
        tri = rng.sample(list(combinations(range(n), 3)), rng.randint(2, 4))
        menus = [tuple((sub(B, x), 1) for x in P + [anti[i] for i in t]) for t in tri]
        regions = {}
        for m in range(1, len(tri) + 1):
            for F in combinations(range(len(tri)), m):
                g = outside([menus[f] for f in F], B)
                assert g[B] == 1
                w = sum(1 << idx[x] for x in labels if g[sub(B, x)] == 1)
                want = {anti[i] for f in F for i in tri[f]} | set(P)
                if full_grid:
                    assert {x for x in labels if w >> idx[x] & 1} == want
                regions[F] = w
        R = list(dict.fromkeys(regions.values()))
        pairs = lambda F: {e for t in F for e in combinations(t, 2)}
        cover = next(m for m in range(1, 9) for F in combinations(tri, m)
                     if pairs(F) == pairs(tri))
        best = next(m for m in range(1, 9) for F in combinations(R, m)
                    if preserves(F, R, k))
        assert best == cover
    print(f"C1642 Thm E': {trials} families, n={n}, |P|={len(P)} k={k}, full grid {full_grid}")


if __name__ == "__main__":
    for s, r in ((1, 1), (1, 3), (2, 2), (2, 4), (3, 3), (3, 5), (4, 4), (5, 5)):
        check_lists(s, r)
    rng = random.Random(1645)
    for B, H, trials in (((3,), 1, 150), ((3,), 3, 150), ((1, 1), 3, 150), ((2, 1), 2, 100)):
        check_classes(B, H, rng, trials, 4)
    check_delay(1)
    check_delay(2)
    check_delay(3)
    check_regions(6, rng, 60)
    check_scores(1, 4)
    check_scores(2, 2)
    check_cover(rng, 200)
    check_one_edit(rng, 60, 3, 5)
    check_one_edit(rng, 25, 4, 6)
    check_free_combination(rng, 40, 3, 6)
    check_free_combination(rng, 25, 4, 7)
    check_growing_k(rng, 12, 5, False)
    check_growing_k(rng, 2, 4, True)
    for k in (1, 2, 3):
        check_padding(rng, 30, 5, k)
    check_unit([[0, 1], [2]], 2, 1)
    check_unit([[0, 1], [2]], 2, 2)
    check_unit([[0], [1], [2]], 2, 2)
    check_unit([[0, 1], [2, 3]], 1, 1)
