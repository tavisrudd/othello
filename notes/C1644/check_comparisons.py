#!/usr/bin/env python3
"""Finite controls for notes/C1644/report.org. Standard library only.

Each control iterates raw edit or attachment semantics by brute force.
"""
from collections import deque
from itertools import combinations, combinations_with_replacement, product


def agree(x, y, obs, edits, step):
    """True when no jointly legal edit sequence separates x and y."""
    seen, todo = {(x, y)}, deque([(x, y)])
    while todo:
        u, v = todo.popleft()
        if obs(u) != obs(v):
            return False
        for e in edits:
            p = (step(u, e), step(v, e))
            if None not in p and p not in seen:
                seen.add(p)
                todo.append(p)
    return True


def conv(u, v):
    return tuple(max(u[i] + v[b - i] for i in range(b + 1)) for b in range(len(u)))


# 1. Jointly legal profile edits never expose an available score of zero.
def zero_score():
    prof = [(a, s) for a in (0, 1) for s in (0, 1, 2)]      # unit loads
    n = 2
    states = [x for x in product(range(n + 1), repeat=len(prof)) if sum(x) == n]
    edits = [(p, q, m) for p in range(6) for q in range(6) if p != q for m in (1, 2)]

    def step(x, e):
        p, q, m = e
        if x[p] < m:
            return None
        z = list(x)
        z[p] -= m
        z[q] += m
        return tuple(z)

    def obs(x):
        return max([0] + [s for (a, s), c in zip(prof, x) if a and c])

    on = [i for i, (a, s) in enumerate(prof) if a]
    pos = [i for i, (a, s) in enumerate(prof) if a and s]
    stated = repaired = 0
    for x, y in combinations(states, 2):
        r = agree(x, y, obs, edits, step)
        stated += r != all(x[i] == y[i] for i in on)
        repaired += r != all(x[i] == y[i] for i in pos)
    assert stated > 0 and repaired == 0
    print(f"1 zero scores: criterion on all available profiles fails on {stated} pairs; "
          f"on positive-score available profiles it fails on {repaired}")


# 2. Cancellation can fail while the relation is still transitive.
def transitive(menu, n=2):
    names = list(menu)
    states = list(combinations_with_replacement(names, n))
    edits = [(p, q) for p in names for q in names if p != q]

    def step(x, e):
        if e[0] not in x:
            return None
        z = list(x)
        z[z.index(e[0])] = e[1]
        return tuple(sorted(z, key=names.index))

    def obs(x):
        v = (0, 0, 0)
        for p in x:
            v = conv(v, menu[p])
        return v

    rel = {(x, y): agree(x, y, obs, edits, step) for x in states for y in states}
    return all(rel[x, z] for x in states for y in states for z in states
               if rel[x, y] and rel[y, z])


def cancellation():
    full = {"null": (0, 0, 0), "a": (0, 1, 1), "b": (0, 1, 2), "c": (0, 2, 2), "e": (0, 2, 3)}
    less = {"null": (0, 0, 0), "u": (0, 0, 1)}               # u = load 2, score 1, cap 2
    assert conv(full["a"], full["c"]) == conv(full["b"], full["c"])
    assert conv(less["u"], less["u"]) == conv(less["null"], less["u"])
    assert not transitive(full) and transitive(less)
    print("2 menus: cancellation fails in both catalogues; relation not transitive for "
          "{null,a,b,c,e}, transitive for {null,u}")


# 3. Option-level withdrawals: not transitive with a cancellative observation.
def option_level():
    S = (frozenset({1, 2, 3}), frozenset({4, 8, 12}), frozenset())
    U = (frozenset({1, 4, 5}), frozenset({2, 8, 10}), frozenset())
    T = (frozenset({8}), frozenset({1}), frozenset({2, 4, 6}))
    edits = [(i, w) for i in range(3) for w in range(1, 13)]

    def step(x, e):
        i, w = e
        return None if w not in x[i] else x[:i] + (x[i] - {w},) + x[i + 1:]

    def count(x):          # generating polynomial over Z: selections by exact load
        c = [0] * 37
        for pick in product(*[[0, *sorted(m)] for m in x]):
            c[sum(pick)] += 1
        return tuple(c)

    def best(x):           # max-plus reading with score equal to load
        t = {sum(p) for p in product(*[[0, *sorted(m)] for m in x])}
        return tuple(max(l for l in t if l <= b) for b in range(37))

    for obs in (count, best):
        assert agree(S, T, obs, edits, step) and agree(T, U, obs, edits, step)
        assert not agree(S, U, obs, edits, step)
    print("3 option withdrawals: S ~ T ~ U but not S ~ U, for counts in Z[x] and for best score")


# 4. Optional jobs read at one fixed budget r: at most r-1 families separate.
def small_context():
    r, top = 4, 2
    tabs = [t for t in product(range(top + 1), repeat=r + 1)
            if t[0] == 0 and all(a <= b for a, b in zip(t, t[1:]))]
    jobs = [(w, v) for w in (1, 2, 3) for v in (1, 3)]
    worst = 0

    def read(v, js):
        for w, s in js:
            v = tuple(max(v[b], v[b - w] + s if b >= w else 0) for b in range(r + 1))
        return v[r]

    packs = {k: list(combinations_with_replacement(jobs, k)) for k in range(r + 1)}
    value = {(t, js): read(t, js) for t in tabs for k in packs for js in packs[k]}
    for x, y in combinations(tabs, 2):
        sep = [k for k in packs if any(value[x, js] != value[y, js] for js in packs[k])]
        if sep:
            assert sep[0] <= r - 1
            worst = max(worst, sep[0])
    unit = lambda k: ((1, 3),) * k
    x, y = (0, 1, 1, 1, 1), (0, 0, 1, 1, 1)
    least = min(k for k in range(r + 1) if read(x, unit(k)) != read(y, unit(k)))
    assert least == r - 1
    print(f"4 fixed read budget {r}: {worst} jobs always suffice with loads 1 to 3; "
          f"a unit-job catalogue needs {least}, the bound r-1")


if __name__ == "__main__":
    zero_score()
    cancellation()
    option_level()
    small_context()
