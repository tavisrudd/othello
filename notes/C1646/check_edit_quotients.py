#!/usr/bin/env python3
"""Finite control for the C1646 report. Standard library only.

Every distance is computed by iterating the raw edit semantics (Moore
refinement, or breadth-first search on pairs when edits are partial) and is
compared with the closed formula in report.org. No formula is used to
compute the reference side.
"""
from collections import deque
from itertools import combinations, product

INF = float("inf")


def moore(states, obs, step, events):
    """Partition refinement. Returns final classes and pair distances."""
    ids = {}
    cls = {x: ids.setdefault(obs(x), len(ids)) for x in states}
    dist, k = {}, 0
    pairs = list(combinations(states, 2))
    while True:
        rest = []
        for x, y in pairs:
            if cls[x] != cls[y]:
                dist[x, y] = k
            else:
                rest.append((x, y))
        pairs = rest
        ids = {}
        new = {
            x: ids.setdefault(
                (cls[x], tuple(cls[step(x, e)] for e in events)), len(ids))
            for x in states
        }
        if len(set(new.values())) == len(set(cls.values())):
            for p in pairs:
                dist[p] = INF
            return len(ids), dist
        cls, k = new, k + 1


# ---------------------------------------------------------------- named edits
def curve(opts, B):
    """One family with skip. opts = iterable of (load, score) available."""
    return tuple(max([0] + [s for w, s in opts if w <= b]) for b in range(B + 1))


def check_named(n, S, B):
    total = worst = 0
    for loads in product(range(1, B + 1), repeat=n):
        states = list(product(product((0, 1), range(S + 1)), repeat=n))
        events = [(l, k, v) for l in range(n)
                  for k, v in [("a", 0), ("a", 1)] + [("s", s) for s in range(S + 1)]]

        def step(x, e):
            l, k, v = e
            a, s = x[l]
            return x[:l] + (((v, s) if k == "a" else (a, v)),) + x[l + 1:]

        def obs(x):
            return curve([(loads[l], s) for l, (a, s) in enumerate(x) if a], B)

        def formula(x, y):
            best = INF
            for u, v in ((x, y), (y, x)):          # finish with u low, v high
                for b, t in product(range(1, B + 1), range(1, S + 1)):
                    up = {l for l in range(n)
                          if loads[l] <= b and u[l][0] and u[l][1] >= t}
                    for l in range(n):
                        if loads[l] > b:
                            continue
                        (au, su), (av, sv) = u[l], v[l]
                        inu, inv = au and su >= t, av and sv >= t
                        if inv and not inu:
                            c = 0
                        elif (sv >= t > su) or (av and not au):
                            c = 1
                        else:
                            continue
                        best = min(best, c + len(up - {l}))
            return best

        nclass, dist = moore(states, obs, step, events)
        assert nclass == len(states)
        for (x, y), d in dist.items():
            assert d == formula(x, y), (loads, x, y, d, formula(x, y))
        total += len(dist)
        worst = max(worst, max(dist.values()))
    assert worst == n
    print(f"named n={n} S={S} B={B}: pairs {total}, all distances match, max {worst}")


# -------------------------------------------------------------- profile edits
def counts(n, k):
    if k == 1:
        yield (n,)
        return
    for i in range(n + 1):
        for r in counts(n - i, k - 1):
            yield (i,) + r


def move(x, e):
    p, q, m = e
    if x[p] < m:
        return None
    z = list(x)
    z[p] -= m
    z[q] += m
    return tuple(z)


def joint(states, obs, events):
    """Shortest jointly legal separating word for every pair."""
    out = {}
    for x, y in combinations(states, 2):
        seen, todo, out[x, y] = {(x, y)}, deque([(x, y, 0)]), INF
        while todo:
            u, v, d = todo.popleft()
            if obs(u) != obs(v):
                out[x, y] = d
                break
            for e in events:
                a, b = move(u, e), move(v, e)
                if a is not None and b is not None and (a, b) not in seen:
                    seen.add((a, b))
                    todo.append((a, b, d + 1))
    return out


def check_profiles(n, S, B):
    prof = [(a, w, s) for a in (0, 1) for w in range(1, B + 1) for s in range(S + 1)]
    K = range(len(prof))
    states = list(counts(n, len(prof)))
    # Same load only: withdraw, restore, or change the score of m members.
    events = [(p, q, m) for p in K for q in K if p != q and prof[p][1] == prof[q][1]
              for m in range(1, n + 1)]

    def obs(x):
        return curve([prof[p][1:] for p in K if x[p] and prof[p][0]], B)

    ups = [[p for p in K if prof[p][0] and prof[p][1] <= b and prof[p][2] >= t]
           for b in range(1, B + 1) for t in range(1, S + 1)]

    def formula(x, y):
        best = INF
        for u, v in ((x, y), (y, x)):
            for U in ups:
                d = [v[p] - u[p] for p in U]
                if min(d) >= 0 and max(d) > 0:
                    best = min(best, sum(u[p] > 0 for p in U))
        return best

    J = joint(states, obs, events)
    active = [p for p in K if prof[p][0] and prof[p][2] > 0]
    for (x, y), d in J.items():
        assert d == formula(x, y)
        assert (d == INF) == all(x[p] == y[p] for p in active)
    hidden = sum(d == INF for d in J.values())

    silent, ds = moore(states, obs, lambda x, e: move(x, e) or x, events)
    assert silent == len(states)
    assert max(ds.values()) <= len(active) + 1
    unit = [e for e in events if e[2] == 1]

    def worst_reported(evs):
        # Refusal is read after each attempt: one extra observation per event.
        ob = lambda x: (obs(x), tuple(move(x, e) is None for e in evs))
        c, dd = moore(states, ob, lambda x, e: move(x, e) or x, evs)
        assert c == len(states)
        for (x, y), d in dd.items():
            least = min(min(i, j) for i, j in zip(x, y) if i != j)
            assert d == (least if evs is unit else 0)
        return max(dd.values())

    print(f"profile n={n} S={S} B={B}: states {len(states)}, jointly legal never "
          f"separates {hidden} pairs, max finite {max(d for d in J.values() if d < INF)}; "
          f"silent refusal separates all, max {max(ds.values())}; legality preview "
          f"separates all, max {worst_reported(events)} (any m), "
          f"{worst_reported(unit)} (m=1)")


# --------------------------------------------- several independent families
def conv(u, v):
    return tuple(max(u[i] + v[b - i] for i in range(b + 1)) for b in range(len(u)))


def check_nontransitive():
    menu = {"null": (0, 0, 0), "a": (0, 1, 1), "b": (0, 1, 2), "c": (0, 2, 2), "e": (0, 2, 3)}
    names = list(menu)
    n, K = 2, range(len(names))
    states = list(counts(n, len(names)))
    events = [(p, q, m) for p in K for q in K if p != q for m in range(1, n + 1)]

    def obs(x):
        v = (0, 0, 0)
        for p in K:
            for _ in range(x[p]):
                v = conv(v, menu[names[p]])
        return v

    J = joint(states, obs, events)
    rel = lambda x, y: x == y or J[(x, y) if (x, y) in J else (y, x)] == INF
    for (x, y), d in J.items():
        dp = tuple(max(i - j, 0) for i, j in zip(x, y))
        dm = tuple(max(j - i, 0) for i, j in zip(x, y))
        assert (d == INF) == (obs(dp) == obs(dm))
    st = lambda *ns: tuple(sum(m == k for m in ns) for k in names)
    x, y, z = st("a", "c"), st("e", "null"), st("b", "c")
    assert obs(x) == obs(y) == obs(z) == (0, 2, 3)
    assert rel(x, y) and rel(y, z) and not rel(x, z)
    c, _ = moore(states, obs, lambda s, e: move(s, e) or s, events)
    assert c == len(states)
    print("families: {a,c} ~ {e,null} ~ {b,c} but not {a,c} ~ {b,c}; "
          "criterion v(d+) = v(d-) holds on all pairs")


# --------------------------------------------------------------- event trace
def trace():
    def read(src, b):
        # Order: score, then smaller load, then skip, then a before b.
        best = (0, 0, "skip")
        for lab in "ab":
            on, s = src[lab]
            if on and b >= 1 and (s, -1) > (best[0], -best[1]):
                best = (s, 1, lab)
        return best

    src = {"a": (1, 2), "b": (1, 1)}
    rows = [("start", src)]

    def put(name, **kw):
        rows.append((name, {**rows[-1][1], **kw}))

    put("set a to 2 (no-op)", a=(1, 2))
    put("swap scores", a=(1, 1), b=(1, 2))
    put("swap back", a=(1, 2), b=(1, 1))
    put("set b to 0", b=(1, 0))
    put("withdraw c (refused)")
    put("withdraw a", a=(0, 2))
    put("restore a", a=(1, 2))
    put("set b to 1", b=(1, 1))
    put("withdraw a", a=(0, 2))
    for i, (name, s) in enumerate(rows):
        print(f"{i} {name:22} a={s['a']} b={s['b']} budget0={read(s, 0)} budget1={read(s, 1)}")


if __name__ == "__main__":
    trace()
    for args in ((1, 2, 2), (2, 2, 2), (3, 1, 2), (3, 2, 1), (4, 1, 1)):
        check_named(*args)
    for args in ((2, 2, 1), (3, 2, 1), (4, 2, 1), (2, 2, 2), (3, 2, 2)):
        check_profiles(*args)
    check_nontransitive()
