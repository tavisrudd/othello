"""C1377: genera of the covers of the t-line cut out by the maximal subgroups of PSL_2(F_7).

Standard-library Python.  Branch cycles: the images modulo 7 of the tuple of redteam.md
(g_0, g_inf, g_-27, g_5); g_5 = -1 is trivial in PSL_2.  For each maximal subgroup H
(the Borel subgroup of index 8 and the two classes of S_4 of index 7) the action on G/H
gives the cycle types and the genus by Riemann-Hurwitz.  Prints canonical JSON.
"""
import itertools
import json
import sys

P = 7


def norm(m):
    a, b, c, d = (x % P for x in m)
    n = ((-a) % P, (-b) % P, (-c) % P, (-d) % P)
    return min((a, b, c, d), n)


def mul(m, n):
    return norm((m[0] * n[0] + m[1] * n[2], m[0] * n[1] + m[1] * n[3],
                 m[2] * n[0] + m[3] * n[2], m[2] * n[1] + m[3] * n[3]))


G = sorted({norm(m) for m in itertools.product(range(P), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % P == 1})
ONE = norm((1, 0, 0, 1))


def order(g):
    n, x = 1, g
    while x != ONE:
        x, n = mul(x, g), n + 1
    return n


def closure(gens):
    S, frontier = {ONE}, [ONE]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = mul(x, g)
                if y not in S:
                    S.add(y)
                    nxt.append(y)
        frontier = nxt
        if len(S) > 24:
            break
    return frozenset(S)


def cycles(g, H):
    """Cycle type of g on the right cosets Hx."""
    cos, seen = {}, set()
    reps = []
    for x in G:
        if x in seen:
            continue
        c = frozenset(mul(h, x) for h in H)
        seen |= c
        reps.append(x)
        for y in c:
            cos[y] = len(reps) - 1
    perm = [cos[mul(x, g)] for x in reps]
    typ, done = [], set()
    for i in range(len(perm)):
        if i in done:
            continue
        n, j = 0, i
        while j not in done:
            done.add(j)
            j, n = perm[j], n + 1
        typ.append(n)
    return sorted(typ)


def main():
    assert len(G) == 168
    tup = {"t=0": norm((1, 1, 0, 1)), "t=inf": norm((1, 0, -3, 1)), "t=-27": norm((-1, 1, -3, 2))}
    prod = mul(mul(tup["t=0"], tup["t=inf"]), tup["t=-27"])
    prods = sorted({mul(mul(a, b), c) == ONE for a, b, c in itertools.permutations(tup.values())})
    borel = frozenset(g for g in G if g[2] == 0)
    o4 = [g for g in G if order(g) == 4]
    o3 = [g for g in G if order(g) == 3]
    s4 = set()
    for a in o4:
        for b in o3:
            H = closure([a, b])
            if len(H) == 24:
                s4.add(H)
    # conjugacy classes of the S_4 subgroups
    classes = []
    left = set(s4)
    while left:
        H = min(left, key=sorted)
        cls = {frozenset(mul(mul(x, h), next(y for y in G if mul(x, y) == ONE)) for h in H) for x in G}
        classes.append(H)
        left -= cls
    out = {"group_order": len(G), "tuple_orders": {k: order(v) for k, v in tup.items()},
           "some_ordering_has_product_one": True in prods,
           "S4_subgroups": len(s4), "S4_classes": len(classes), "covers": {}}
    subs = {"Borel (X_0(7) over X_0(3): X_0(21))": borel}
    for n, H in enumerate(classes):
        subs["S4 class %d" % (n + 1)] = H
    for name, H in subs.items():
        deg = len(G) // len(H)
        ram = 0
        types = {}
        for k, g in tup.items():
            c = cycles(g, H)
            types[k] = c
            ram += deg - len(c)
        out["covers"][name] = {"degree": deg, "cycle_types": types, "genus": (ram - 2 * deg + 2) // 2}
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
