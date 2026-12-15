#!/usr/bin/env python3
"""Brute-force controls for C1645 Theorems 5 and 7, C1647 Theorem 5 and C1642 A, B, D.

Standard library only. Each reference side is computed from raw readings.
"""
import random
import sys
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
    print(f"C1642 Thm A quotient: r={r} S={S}, every k")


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
