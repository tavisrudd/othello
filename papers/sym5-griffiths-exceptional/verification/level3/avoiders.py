#!/usr/bin/env python3
"""avoiders.py: an independent check, without GAP, of the groups found by the subgroup searches.

Standard library only; deterministic.  Usage:
    python3 avoiders.py jline-pruned.txt [jline-full.txt]

The group Gamma = M_sib x| PGL_2(Z/9) is rebuilt here from its definition as a permutation
group on the 24 sheets (C_9, label): PGL_2(Z/9) acts on the twelve cyclic subgroups of order nine
(points of P^1(Z/9)) and keeps the labels; M_sib is the group of sign changes of an even number of
the three sheet pairs over each line L of E[3] (a line is the image of a C_9 in P^1(F_3)).  The only
convention shared with the GAP programs is the numbering of the 24 points, needed to read their
generators: the C_9 are numbered by the representatives [1,k] (k = 0..8) then [3m,1] (m = 0..2),
and sheet s of C_9 number k is the point 2k + s (GAP prints 2k + s + 1).

For every group H printed by a search (lines "gens [...]"), the program checks from the generators
alone:
  - every generator lies in Gamma;
  - H avoids the certificate set C, in the form of its definition in the text: g fixes a line L,
    fixes exactly one C_9 over L, exchanges the two sheets over it, and swaps the other two C_9;
  - H is maximal among such subgroups: for every g in Gamma outside H, <H, g> meets C;
  - H is not contained in Geo (the preimage of the image of SL_2(Z/9)), and whether H contains an
    involution of the Gamma-class of complex conjugation (the model element of diag(1,-1));
  - the order, index, order of the image on the twelve C_9, orbit lengths on the four lines, the
    image on the lines (as a permutation group of P^1(F_3)), and the genus of X_H by the
    Riemann-Hurwitz formula on Gamma/H from the local generators S, ST, T (labels kept) at
    j = 1728, 0, oo and one sibling flip at each of the four roots j_e.
It also checks, over all of Gamma, that the membership test of the GAP programs ("g fixes a line,
fixes one C_9 over it, swaps the other two, a and b, and g^2 exchanges the sheets over a") defines
the same set C, and the class size 864 of complex conjugation.  It does not check that the list of
groups is complete; completeness is the argument in the proof of Theorem thm:avoiders.
"""
import json
import re
import sys

N = 9
REPS = [(1, k) for k in range(9)] + [(3 * m, 1) for m in range(3)]


def norm(v):
    a, c = v[0] % N, v[1] % N
    if a % 3:
        return (1, c * pow(a, -1, N) % N)
    return (a * pow(c, -1, N) % N, 1)


IDX = {r: i for i, r in enumerate(REPS)}


def line_of(k):
    a, c = REPS[k]
    a, c = a % 3, c % 3
    return (1, c * pow(a, -1, 3) % 3) if a else (0, 1)


LINES = sorted({line_of(k) for k in range(12)})
OVER = {L: [k for k in range(12) if line_of(k) == L] for L in LINES}
assert len(LINES) == 4 and all(len(v) == 3 for v in OVER.values())
ID = tuple(range(24))


def mul(p, q):          # apply p, then q (GAP convention: i^(pq) = (i^p)^q)
    return tuple(q[p[i]] for i in range(24))


def inv(p):
    r = [0] * 24
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def matperm(g):
    img = [0] * 24
    for k, (a, c) in enumerate(REPS):
        w = norm((g[0][0] * a + g[0][1] * c, g[1][0] * a + g[1][1] * c))
        for s in (0, 1):
            img[2 * k + s] = 2 * IDX[w] + s
    return tuple(img)


def flips(ks):
    img = list(range(24))
    for k in ks:
        img[2 * k], img[2 * k + 1] = 2 * k + 1, 2 * k
    return tuple(img)


# PGL_2(Z/9) with the determinant class modulo squares
pgl, geo_pi = {}, set()
for a in range(N):
    for b in range(N):
        for c in range(N):
            for d in range(N):
                det = (a * d - b * c) % N
                if det % 3 == 0:
                    continue
                p = matperm(((a, b), (c, d)))
                if p not in pgl:
                    pgl[p] = det
assert len(pgl) == 648
for p, det in pgl.items():
    if det % 3 == 1:
        geo_pi.add(p)
assert len(geo_pi) == 324
msib = set()
for choice in range(4 ** 4):
    ks = []
    for i, L in enumerate(LINES):
        sub = (choice >> (2 * i)) & 3                       # 0: none, 1-3: flip a pair
        if sub:
            pair = [OVER[L][j] for j in range(3) if j != sub - 1]
            ks += pair
    msib.add(flips(ks))
assert len(msib) == 256
GAMMA, GEO = set(), set()
for m in msib:
    for p in pgl:
        g = mul(p, m)
        GAMMA.add(g)
        if p in geo_pi:
            GEO.add(g)
assert len(GAMMA) == 165888 and len(GEO) == 82944


def block(p, k):
    return p[2 * k] // 2


def in_C_text(g):
    for L in LINES:
        ks = OVER[L]
        im = [block(g, k) for k in ks]
        if sorted(im) != sorted(ks):
            continue
        fixed = [k for k, i in zip(ks, im) if i == k]
        if len(fixed) == 1:
            c = fixed[0]
            if g[2 * c] == 2 * c + 1:
                return True
    return False


def in_C_program(g):
    g2 = mul(g, g)
    for L in LINES:
        ks = OVER[L]
        im = [block(g, k) for k in ks]
        if sorted(im) != sorted(ks):
            continue
        fixed = [k for k, i in zip(ks, im) if i == k]
        if len(fixed) == 1:
            a = [k for k in ks if k != fixed[0]][0]
            if g2[2 * a] == 2 * a + 1:
                return True
    return False


CSET = {g for g in GAMMA if in_C_text(g)}
assert CSET == {g for g in GAMMA if in_C_program(g)}
xC = matperm(((1, 0), (0, -1 % N)))
GLIST = sorted(GAMMA)
CC = {mul(mul(inv(y), xC), y) for y in GLIST}
xS, xT = matperm(((0, N - 1), (1, 0))), matperm(((1, 1), (0, 1)))
xST = mul(xS, xT)
f0 = flips(OVER[LINES[0]][:2])
LOCAL = [xS, xST, xT, f0, f0, f0, f0]


def closure(gens, stop=None):
    elems, frontier = {ID}, [ID]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = mul(x, g)
                if y not in elems:
                    if stop is not None and y in stop:
                        return None
                    elems.add(y)
                    nxt.append(y)
        frontier = nxt
    return elems


def cosets(H):
    label, reps = {}, []
    for g in GLIST:
        if g in label:
            continue
        i = len(reps)
        reps.append(g)
        for h in H:
            label[mul(h, g)] = i      # right coset H g
    return label, reps


def genus(H):
    label, reps = cosets(H)
    n = len(reps)
    total = 0
    for x in LOCAL:
        seen, cycles = [False] * n, 0
        for i in range(n):
            if not seen[i]:
                cycles += 1
                j = i
                while not seen[j]:
                    seen[j] = True
                    j = label[mul(reps[j], x)]
        total += n - cycles
    two_g_minus_2 = total - 2 * n
    assert two_g_minus_2 % 2 == 0
    return two_g_minus_2 // 2 + 1


def line_image(H):
    acts = set()
    for h in H:
        acts.add(tuple(LINES.index(line_of(block(h, OVER[L][0]))) for L in LINES))
    return acts


def maximal(H, gens):
    """For every g outside H, <H, g> meets C; one g per double coset H g H."""
    label, reps = cosets(H)
    done = {label[ID]}
    for i, g in enumerate(reps):
        if i in done:
            continue
        if closure(list(gens) + [g], stop=CSET) is not None:
            return False
        for h in H:
            done.add(label[mul(g, h)])
    return True


def read_groups(path):
    text = open(path).read()
    out = []
    for chunk in text.split("gens")[1:]:
        m = re.match(r"\s*(\[.*?\]\s*\])", chunk, re.S)
        gens = json.loads(re.sub(r"\s+", "", m.group(1)))
        out.append([tuple(x - 1 for x in g) for g in gens])
    return out


def describe(gens):
    assert all(g in GAMMA for g in gens)
    H = closure(gens)
    img = {tuple(block(h, k) for k in range(12)) for h in H}
    orbits, seen = [], set()
    for L in LINES:
        if L in seen:
            continue
        orb = {L}
        for h in H:
            orb.add(line_of(block(h, OVER[L][0])))
        seen |= orb
        orbits.append(len(orb))
    limg = line_image(H)
    return {
        "order": len(H), "index": len(GAMMA) // len(H), "image_on_C9_order": len(img),
        "orbits_on_lines": sorted(orbits), "image_on_lines_order": len(limg),
        "image_on_lines_cyclic": is_cyclic(limg),
        "avoids_C": not (H & CSET), "maximal": maximal(H, gens),
        "inside_Geo": H <= GEO, "contains_complex_conjugation_class": bool(H & CC),
        "genus": genus(H)}


def is_cyclic(perms):
    def pm(p, q):
        return tuple(q[p[i]] for i in range(len(p)))
    n = len(perms)
    for p in perms:
        x, k = p, 1
        while x != tuple(range(len(p))):
            x, k = pm(x, p), k + 1
        if k == n:
            return True
    return False


def main():
    out = {"Gamma_order": len(GAMMA), "Geo_order": len(GEO), "C_size": len(CSET),
           "C_text_definition_equals_program_test": True,
           "complex_conjugation_class_size": len(CC),
           "sanity_genera": {"X_0(9)": genus(stabilizer_block0()), "Y": genus(stabilizer_point0())}}
    for path in sys.argv[1:]:
        out[path.rsplit("/", 1)[-1]] = [describe(gens) for gens in read_groups(path)]
    print(json.dumps(out, indent=1, sort_keys=True))


def stabilizer_block0():
    return {g for g in GAMMA if block(g, 0) == 0}


def stabilizer_point0():
    return {g for g in GAMMA if g[0] == 0}


if __name__ == "__main__":
    main()
