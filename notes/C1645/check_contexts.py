#!/usr/bin/env python3
"""Finite control for notes/C1645/report.org. Standard library only.

Readings are brute-force maxima over outside choices. Closed criteria are
compared with them and are never used to produce the reference side.
"""
from itertools import combinations, permutations, product


def box(B):
    return list(product(*[range(r + 1) for r in B]))


def le(x, y):
    return all(a <= b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def outside(families, B):
    """g(b): best reward at load at most b. A family is a tuple of (load, reward)."""
    g = {b: 0 for b in box(B)}
    for F in families:
        g = {b: max([g[b]] + [g[sub(b, w)] + s for w, s in F if le(w, b)]) for b in g}
    return g


def read(V, g, B):
    return max(V[i] + g[sub(B, i)] for i in V)


def tables(B, H):
    cells = box(B)
    zero = cells[0]
    for vals in product(range(H + 1), repeat=len(cells) - 1):
        V = dict(zip(cells, (0,) + vals))
        if all(V[x] <= V[y] for x in cells for y in cells if le(x, y)):
            yield V
    assert zero == tuple(0 for _ in B)


def criterion(V, W, jobs, B):
    """Theorem 2, in one direction: V can beat W."""
    by = {}
    for w, s in jobs:
        by.setdefault(w, []).append(s)
    loads = list(by)
    for w in loads:
        by[w].sort(reverse=True)
    for n in product(*[range(len(by[w]) + 1) for w in loads]):
        tot = tuple(sum(c * w[k] for c, w in zip(n, loads)) for k in range(len(B)))
        if not le(tot, B):
            continue
        i = sub(B, tot)
        ok = True
        for j in product(*[range(c + 1) for c in n]):
            drop = tuple(sum(c * w[k] for c, w in zip(j, loads)) for k in range(len(B)))
            worth = sum(sum(by[w][c - d:c]) for w, c, d in zip(loads, n, j))
            if not worth > W[add(i, drop)] - V[i]:
                ok = False
                break
        if ok:
            return True
    return False


def check_criterion(B, H, jobs):
    tabs = list(tables(B, H))
    subs = [c for k in range(len(jobs) + 1) for c in combinations(range(len(jobs)), k)]
    vec = []
    gs = [outside([(jobs[j],) for j in c], B) for c in subs]
    for V in tabs:
        vec.append([read(V, g, B) for g in gs])
    sep = same = worst = 0
    for a, b in combinations(range(len(tabs)), 2):
        sizes = [len(c) for c, p, q in zip(subs, vec[a], vec[b]) if p != q]
        assert bool(sizes) == (criterion(tabs[a], tabs[b], jobs, B)
                               or criterion(tabs[b], tabs[a], jobs, B))
        if sizes:
            sep, worst = sep + 1, max(worst, min(sizes))
        else:
            same += 1
    assert worst <= sum(B) - 1
    print(f"criterion B={B} scores<={H}: {sep} separated, {same} masked pairs, "
          f"all match; longest shortest test {worst}, bound {sum(B) - 1}")


def check_delay(N):
    V, W = {(0,): 0, (1,): 0, (2,): 1}, {(0,): 0, (1,): 1, (2,): 1}
    lst = [(((2,), j),) for j in range(2, N + 2)] + [(((1,), N + 2),)]
    out = [(read(V, g, (2,)), read(W, g, (2,)))
           for g in (outside(lst[:m], (2,)) for m in range(N + 2))]
    assert out == [(j + 1, j + 1) for j in range(N + 1)] + [(N + 2, N + 3)]
    g = outside(lst[-1:], (2,))
    assert read(V, g, (2,)) != read(W, g, (2,))
    print(f"prefix delay: first separation at {N + 1}, one free job suffices")


def cell_pairs(B):
    cells = box(B)
    for a in cells[1:]:
        A = {x: int(x != cells[0] and (x == a or not le(x, a))) for x in cells}
        yield a, A, {**A, a: 0}


def check_test_count(B):
    """Each permitted test separates at most one of the cell pairs."""
    units = [tuple(int(k == j) for k in range(len(B))) for j in range(len(B))]
    pairs, hit = list(cell_pairs(B)), set()
    menu = [((w, s),) for w in box(B)[1:] for s in (1, 2)]
    tests = [c for k in range(4) for c in combinations(menu, k)]
    tests += [[((u, 1),) for u, c in zip(units, n) for _ in range(c)] for n in box(B)]
    for T in tests:
        g = outside(T, B)
        got = [a for a, V, W in pairs if read(V, g, B) != read(W, g, B)]
        assert len(got) <= 1
        hit.update(got)
    assert hit == {a for a, _, _ in pairs}
    print(f"test family B={B}: {len(pairs)} cell pairs, no test separates two, "
          "unit jobs worth 1 separate each")


def check_lists(h, rewards, length):
    """B = (1,1). Can prefixes of one list tell 'either route' from each single route?"""
    B, e1, e2 = (1, 1), (1, 0), (0, 1)
    mk = lambda on: {(0, 0): 0, e1: h * (e1 in on), e2: h * (e2 in on), B: h}
    both, one, two = mk({e1, e2}), mk({e1}), mk({e2})
    opts = [((e1, a), (e2, b), (B, c)) for a in (0, *rewards) for b in (0, *rewards)
            for c in (0, *rewards) if a or b or c]
    for k in range(length + 1):
        for lst in permutations(opts, k):
            s1 = s2 = False
            for m in range(k + 1):
                g = outside(lst[:m], B)
                x = read(both, g, B)
                s1 |= x != read(one, g, B)
                s2 |= x != read(two, g, B)
            if s1 and s2:
                return [[(w, s) for w, s in F if s] for F in lst]
    return None


if __name__ == "__main__":
    check_criterion((4,), 3, [((1,), 1), ((1,), 1), ((1,), 2), ((2,), 1), ((2,), 3), ((3,), 2)])
    check_criterion((2, 1), 2, [((1, 0), 1), ((1, 0), 2), ((0, 1), 1), ((0, 1), 3),
                                ((1, 1), 2), ((2, 0), 2)])
    check_criterion((2, 2), 1, [((1, 0), 1)] * 2 + [((0, 1), 1)] * 2)
    check_delay(50)
    for B in ((4,), (1, 1), (2, 1), (2, 2)):
        check_test_count(B)
    assert check_lists(1, (1, 2, 3), 2) is None
    assert check_lists(1, (1, 2), 3) is None
    assert check_lists(2, (2, 3), 3) is None
    print("ordered lists B=(1,1): none works when every reward is at least the route score;"
          f" route score 2 with a reward 1 allowed: {check_lists(2, (1, 2), 2)}")
