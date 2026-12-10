#!/usr/bin/env python3
"""C1426 independent check (pure Python, exact rationals; shares no code with c1426.gp).

Replay (repository root):
    nix shell nixpkgs#python3 --command python3 notes/C1426/check_c1426.py notes/C1426/c1426-output.txt

Re-derives, for every member h of the table in c1426-output.txt:
  * A5 = <q->q+1, q->-1/q> acting on P^1(F5) (closure, not matrix enumeration) and the orbit O;
  * f_h(v) straight from the residual-conic formula f = -P(a,b) - (3a-tb) v/t^2 (not from K_h g_h);
  * the 8 generic D_h-points and the 4+2 generic vertex lines, the lines they give, and that every
    such line lies on X_h and meets l0;
  * every non-generic line listed in the output: on X_h, meets l0, its stabilizer order and A5-orbit
    size;
  * the multiset of A5-orbit sizes of all found lines of the member equals the table's;
  * rank R_{h^2}(Q) >= 1: some generic D-image on r^2 = f_h(v) has n*P != O for n = 1..12 (Mazur).
"""
import re
import sys
from fractions import Fraction as F
from itertools import combinations

INF = 5  # label of infinity; coordinates indexed 0..4 = q, 5 = inf


def a5():
    def T(q):
        return INF if q == INF else (q + 1) % 5

    def S(q):  # q -> -1/q
        if q == INF:
            return 0
        if q == 0:
            return INF
        return (-pow(q, -1, 5)) % 5

    gens = [tuple(T(q) for q in range(6)), tuple(S(q) for q in range(6))]
    group = {tuple(range(6))}
    frontier = list(group)
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                c = tuple(s[g[q]] for q in range(6))
                if c not in group:
                    group.add(c)
                    new.append(c)
        frontier = new
    return sorted(group)


G = a5()
assert len(G) == 60
ORB = sorted({tuple(sorted((g[INF], g[0], g[1]))) for g in G})
assert len(ORB) == 10


def cubic(X, h):
    return (h - 1) * sum(x ** 3 for x in X) + 6 * sum(X[i] * X[j] * X[k] for i, j, k in ORB)


def tox(p):
    a, b, c, y, w = p
    X = [None] * 6
    X[INF], X[0], X[1], X[4], X[2], X[3] = a + c, a - c, b + y, b - y, -a - b + w, -a - b - w
    return X


def on_cubic(L, h):
    X1, X2 = L
    # a cubic in lam vanishing at 4 values (and lam = inf via X2) is identically zero
    return all(cubic([x + lam * z for x, z in zip(X1, X2)], h) == 0 for lam in (0, 1, -1, 2)) and cubic(X2, h) == 0


def rank(rows):
    M = [list(r) for r in rows]
    r = 0
    for col in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


L0 = [tox([0, 0, 0, F(1), 0]), tox([0, 0, 0, 0, F(1)])]


def meets_l0(L):
    return rank([L[0], L[1], L0[0], L0[1]]) <= 3


def act(g, X):
    Y = [None] * 6
    for i in range(6):
        Y[g[i]] = X[i]
    return Y


def pluecker(L):
    X1, X2 = L
    p = [X1[i] * X2[j] - X1[j] * X2[i] for i, j in combinations(range(6), 2)]
    k = next(i for i, x in enumerate(p) if x != 0)
    return tuple(x / p[k] for x in p)


def orbit(L):
    return {pluecker([act(g, L[0]), act(g, L[1])]) for g in G}


def stab(L):
    p0 = pluecker(L)
    return sum(1 for g in G if pluecker([act(g, L[0]), act(g, L[1])]) == p0)


def Pab(a, b, t):
    return t * (a ** 3 + a ** 2 * b - 2 * a * b ** 2 - b ** 3) - 3 * a * b * (a + b)


def f_of(v, t):
    m = t * t + 3 * t + 9
    a, b = (-3 * v - t - 3) / m, ((t + 3) * v + t) / m
    return -Pab(a, b, t) - (3 * a - t * b) * v / t ** 2


def dline(u, r, t):
    v = u * u
    m = t * t + 3 * t + 9
    return [tox([(-3 * v - t - 3) / m, ((t + 3) * v + t) / m, u / t, 0, r]), tox([0, 0, 0, F(1), -u])]


def isqrt_q(q):
    if q < 0:
        return None
    from math import isqrt
    n, d = q.numerator, q.denominator
    rn, rd = isqrt(n), isqrt(d)
    return F(rn, rd) if rn * rn == n and rd * rd == d else None


def glines(a, b, c, t):
    ly, lw = t * a + (t + 3) * b, -(t + 3) * a - 3 * b
    s = isqrt_q(t * t * c * c - ly * lw)
    assert s is not None
    pv = tox([a, b, c, 0, 0])
    if lw != 0:
        ends = [[0, 0, 0, lw, -t * c + e * s] for e in (-1, 1)]
    elif ly != 0:
        ends = [[0, 0, 0, -t * c + e * s, ly] for e in (-1, 1)]
    else:
        ends = [[0, 0, 0, 1, 0], [0, 0, 0, 0, 1]]
    return [[pv, tox(e)] for e in ends]


def ec_add(P, Q, a2, a4):
    # y^2 = x^3 + a2 x^2 + a4 x + a6 ; None = O
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 == -y2:
        return None
    lam = (3 * x1 * x1 + 2 * a2 * x1 + a4) / (2 * y1) if P == Q else (y2 - y1) / (x2 - x1)
    x3 = lam * lam - a2 - x1 - x2
    return (x3, -(y1 + lam * (x3 - x1)))


def nontorsion(P, a2, a4):
    Q = P
    for _ in range(12):
        if Q is None:
            return False
        Q = ec_add(Q, P, a2, a4)
    return True


def parse_vec(s):
    s = re.sub(r'(-?\d+/\d+|-?\d+)', r'F("\1")', s)
    return eval(s, {"F": F, "__builtins__": {}})


def main(path):
    text = open(path).read().splitlines()
    assert text[-1] == "DONE", "output incomplete"
    rows = [l for l in text if re.match(r'^-?\d+(/\d+)? \|', l)]
    extra = [parse_vec(l) for l in text if l.startswith('[') and '"' in l]
    n_extra_seen = 0
    n_lines = 0
    for row in rows:
        cols = [c.strip() for c in row.split('|')]
        h = F(cols[0])
        t = F(6) / (h - 1)
        sizes_tab = sorted(int(x) for x in re.findall(r'\d+', cols[9].split(' ', 1)[1]))
        # coefficients of f_h(v) from the conic formula, and a degree check
        de = f_of(F(0), t)
        f1, fm1, f2 = f_of(F(1), t), f_of(F(-1), t), f_of(F(2), t)
        be = (f1 + fm1) / 2 - de
        S = (f1 - fm1) / 2
        al = (f2 - de - 4 * be - 2 * S) / 6
        ga = S - al
        for vt in (F(3), F(-5, 7)):
            assert f_of(vt, t) == al * vt ** 3 + be * vt ** 2 + ga * vt + de, "f_h not cubic"
        lines = []
        gen = [((h + 1) / 2, (h - 1) * (h * h - 5) / 24), (2 / (h - 1), (h * h - 5) / (3 * (h - 1) ** 2))]
        images = []
        for u0, r0 in gen:
            assert r0 * r0 == f_of(u0 * u0, t), "generic point not on D_h"
            images.append((al * u0 * u0, al * r0))
            for su in (1, -1):
                for sr in (1, -1):
                    lines.append(dline(su * u0, sr * r0, t))
        for e in (1, -1):
            a, b, c = F(-2), h + 1, F(2 * e)
            assert Pab(a, b, t) + (3 * a - t * b) * c * c == 0, "generic C point"
            lines += glines(a, b, c, t)
        lines += glines(F(0), F(0), F(1), t)
        mine = [x for x in extra if x[0] == h]
        for x in mine:
            L = [list(x[4][0]), list(x[4][1])]
            assert on_cubic(L, h) and meets_l0(L), ("extra line", h, x[1])
            assert stab(L) == x[2] and len(orbit(L)) == x[3], ("stab/orbit", h, x[1])
            lines.append(L)
        n_extra_seen += len(mine)
        uniq = {}
        for L in lines:
            assert on_cubic(L, h), ("line not on X_h", h)
            assert meets_l0(L), ("line misses l0", h)
            uniq.setdefault(pluecker(L), L)
        n_lines += len(uniq)
        orbs = []
        for p, L in uniq.items():
            if not any(p in o for o in orbs):
                orbs.append(orbit(L))
        assert sorted(len(o) for o in orbs) == sizes_tab, ("orbit sizes", h, sorted(len(o) for o in orbs), sizes_tab)
        assert int(cols[8]) == len(uniq), ("line count", h)
        # rank >= 1 certificate on W1: Y^2 = X^3 + be X^2 + al ga X + al^2 de
        a2, a4, a6 = be, al * ga, al * al * de
        ok = False
        for X, Y in images:
            assert Y * Y == X ** 3 + a2 * X * X + a4 * X + a6
            if Y != 0 and nontorsion((X, Y), a2, a4):
                ok = True
        assert ok, ("no non-torsion generic image", h)
    assert n_extra_seen == len(extra)
    print(f"members checked: {len(rows)}; distinct lines checked: {n_lines}; non-generic lines: {len(extra)}")
    print("all lines lie on X_h and meet l0; stabilizers, orbit sizes and line counts agree; rank R_(h^2)(Q) >= 1 for every member")
    print("CHECK OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
