#!/usr/bin/env python3
"""groups.py: finite group facts behind the determination of the Galois image at levels 7 and 3
(exact, standard library only).

Checks (each asserted; the JSON output records the counts):
  G1  GL_2(F_7) acting on A = Sym^5 (x) det^-2: the set C7 of elements with two distinct eigenvalues
      in F_7 and an eigenvalue 1 on A; C7 meets every determinant class (also with trace != 0);
      no element without an eigenvalue in F_7 has eigenvalue 1 on A; diag(1,-1) lies in C7.
  G2  SL_2(F_7) is perfect and (g - 1)A summed over SL_2(F_7) is A, so A x| SL_2(F_7) is perfect.
  G3  GL_2(F_3): the certificate class at level 3 (det -1, trace 0) is the class of diag(1,-1);
      the subgroups with surjective determinant that avoid it are exactly the cyclic groups of
      order 8 (non-split Cartan); every involution of determinant -1 lies in the class.
  G4  The Borel B_0(9) (c = 0 mod 3) acts on the three cyclic subgroups of order 9 containing
      <3 e_1> by k -> (d/a) k + (c/3)/a over F_3; the sign of this permutation is det mod 3; an
      element of determinant -1 mod 3 fixes exactly one and has trace 0 mod 3.
  G5  S_4 = V_4 x| S_3 on 4 letters and on 2-subsets (sheets): maximal subgroups with no 4-cycle are
      A_4, the point stabilizers S_3 and the non-normal Klein groups <(12),(34)>; an element is a
      4-cycle iff it is odd on the three pairings and swaps the two sheets over the fixed pairing.
  G6  Genera on the w-line from the local classes (3-cycles over w = -27 and w = oo, double
      transpositions over the four w_e of sheets.gp): letters (X_{S_3}), sheets (Z_3), regular.
Run: python3 groups.py [--out groups.json]
"""
import itertools
import json
import sys

# ---------------------------------------------------------------- G1, G2: level 7
P = 7


def mat_mul(a, b, p):
    n = len(a)
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(n)) % p for j in range(n)) for i in range(n))


def det2(g, p):
    return (g[0][0] * g[1][1] - g[0][1] * g[1][0]) % p


def gl2(p):
    return [((a, b), (c, d)) for a, b, c, d in itertools.product(range(p), repeat=4)
            if (a * d - b * c) % p]


def pmul(f, g, p):
    r = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            r[i + j] = (r[i + j] + x * y) % p
    return r


def sym5_twisted(g, p=P):
    """Matrix of g on Sym^5 (x) det^-2, basis x^(5-i) y^i, (g.f)(x, y) = f((x, y) g)."""
    (a, b), (c, d) = g
    m = [[0] * 6 for _ in range(6)]
    for i in range(6):
        f = [1]
        for _ in range(5 - i):
            f = pmul(f, [a, c], p)
        for _ in range(i):
            f = pmul(f, [b, d], p)
        for j in range(6):
            m[j][i] = f[j] % p
    s = pow(det2(g, p), -2, p)
    return [[(s * m[i][j]) % p for j in range(6)] for i in range(6)]


def rank_mod(rows, p):
    rows = [list(r) for r in rows]
    rk, col, n = 0, 0, len(rows[0]) if rows else 0
    while rk < len(rows) and col < n:
        piv = next((r for r in range(rk, len(rows)) if rows[r][col] % p), None)
        if piv is None:
            col += 1
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][col], -1, p)
        rows[rk] = [(x * inv) % p for x in rows[rk]]
        for r in range(len(rows)):
            if r != rk and rows[r][col] % p:
                f = rows[r][col]
                rows[r] = [(x - f * y) % p for x, y in zip(rows[r], rows[rk])]
        rk += 1
        col += 1
    return rk


def fixed_dim_on_A(g):
    m = sym5_twisted(g)
    gm1 = [[(m[i][j] - (1 if i == j else 0)) % P for j in range(6)] for i in range(6)]
    return 6 - rank_mod(gm1, P)


def eigen_f7(g):
    (a, b), (c, d) = g
    return sorted(x for x in range(1, P) if (x * x - (a + d) * x + (a * d - b * c)) % P == 0)


def level7():
    G = gl2(P)
    out = {"order_GL2_F7": len(G)}
    c7 = []
    for g in G:
        ev = eigen_f7(g)
        has1 = fixed_dim_on_A(g) > 0
        tr = (g[0][0] + g[1][1]) % P
        # closed form: eigenvalues alpha, beta of g give alpha^(3-i) beta^(i-2) on A
        if len(ev) == 2:
            al, be = ev
            closed = any(pow(al, 3 - i, P) * pow(be, i - 2, P) % P == 1 for i in range(6))
            assert closed == has1, g
            if has1:
                c7.append((g, tr))
        elif len(ev) == 0:
            assert not has1, ("non-split element with eigenvalue 1 on A", g)
    out["C7_size"] = len(c7)
    per_det = {}
    per_det_trnz = {}
    for g, tr in c7:
        d = det2(g, P)
        per_det[d] = per_det.get(d, 0) + 1
        if tr:
            per_det_trnz[d] = per_det_trnz.get(d, 0) + 1
    assert sorted(per_det) == list(range(1, P)), per_det
    assert sorted(per_det_trnz) == list(range(1, P)), per_det_trnz
    out["C7_per_det"] = {str(k): v for k, v in sorted(per_det.items())}
    out["C7_trace_nonzero_per_det"] = {str(k): v for k, v in sorted(per_det_trnz.items())}
    cc = ((1, 0), (0, P - 1))
    assert any(g == cc for g, _ in c7)
    # elements of C7 with trace 0 have eigenvalues {1, -1}
    tr0 = sorted({tuple(eigen_f7(g)) for g, tr in c7 if tr == 0})
    assert tr0 == [(1, P - 1)], tr0
    out["C7_trace0_eigenvalues"] = [list(t) for t in tr0]
    # G2: SL_2(F_7) perfect; no coinvariants of A under SL_2(F_7)
    SL = [g for g in G if det2(g, P) == 1]
    comm = {((1, 0), (0, 1))}
    gens = set()
    for g in SL[:60]:
        for h in SL[:60]:
            gi = inv2(g, P)
            hi = inv2(h, P)
            gens.add(mat_mul(mat_mul(g, h, P), mat_mul(gi, hi, P), P))
    closure = set(comm)
    frontier = list(closure)
    while frontier:
        new = []
        for x in frontier:
            for s in gens:
                y = mat_mul(x, s, P)
                if y not in closure:
                    closure.add(y)
                    new.append(y)
        frontier = new
    assert len(SL) == 336 and len(closure) == 336
    rows = []
    for g in SL:
        m = sym5_twisted(g)
        for j in range(6):  # (g - 1) e_j
            rows.append([(m[i][j] - (1 if i == j else 0)) % P for i in range(6)])
    assert rank_mod(rows, P) == 6
    out["SL2_F7_perfect"] = True
    out["A_coinvariants_under_SL2_zero"] = True
    return out


def inv2(g, p):
    (a, b), (c, d) = g
    di = pow(det2(g, p), -1, p)
    return ((d * di % p, -b * di % p), (-c * di % p, a * di % p))


# ---------------------------------------------------------------- G3: level 3
def gen_subgroup(gens, p, n=2):
    one = tuple(tuple(1 if i == j else 0 for j in range(n)) for i in range(n))
    S = {one}
    frontier = [one]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = mat_mul(x, g, p)
                if y not in S:
                    S.add(y)
                    new.append(y)
        frontier = new
    return frozenset(S)


def level3():
    G = gl2(3)
    cls = {g for g in G if det2(g, 3) == 2 and (g[0][0] + g[1][1]) % 3 == 0}
    diag = ((1, 0), (0, 2))
    conj = {mat_mul(mat_mul(h, diag, 3), inv2(h, 3), 3) for h in G}
    assert cls == conj and len(cls) == 12
    subs = set()
    for a in G:
        for b in G:
            subs.add(gen_subgroup([a, b], 3))
    avoid = [S for S in subs if not (S & cls) and {det2(g, 3) for g in S} == {1, 2}]
    shapes = sorted({(len(S), max(order(g, 3) for g in S)) for S in avoid})
    assert shapes == [(8, 8)], shapes
    invol = {g for g in G if order(g, 3) == 2 and det2(g, 3) == 2}
    assert invol <= cls
    return {"GL2_F3_subgroups_from_two_generators": len(subs),
            "level3_class_size": len(cls),
            "avoiding_det_surjective_subgroups": len(avoid),
            "avoiding_shapes_order_exponent": [list(s) for s in shapes],
            "det_minus1_involutions_in_class": True}


def order(g, p):
    one = ((1, 0), (0, 1))
    x, k = g, 1
    while x != one:
        x = mat_mul(x, g, p)
        k += 1
    return k


# ---------------------------------------------------------------- G4: level 9 Borel
def level9():
    n = 9
    cyc = [((1, 3 * k)) for k in range(3)]  # generators e_1 + 3k e_2 of the three C_9 over <3e_1>

    def line_of(v):
        # normalize a generator of a cyclic subgroup of order 9 containing 3e_1: first coord a unit
        a, c = v
        ai = pow(a, -1, n)
        return (1, (c * ai) % n)

    count = 0
    for a, b, c, d in itertools.product(range(n), repeat=4):
        if c % 3 or (a * d - b * c) % 3 == 0:
            continue
        count += 1
        perm = []
        for k in range(3):
            v = (1, 3 * k)
            gv = ((a * v[0] + b * v[1]) % n, (c * v[0] + d * v[1]) % n)
            L = line_of(gv)
            assert L[1] % 3 == 0
            perm.append(L[1] // 3)
        affine = [((d * pow(a, -1, 3)) * k + (c // 3) * pow(a, -1, 3)) % 3 for k in range(3)]
        assert perm == affine, (a, b, c, d, perm, affine)
        sign = 1 if sorted(perm) == perm or perm in ([1, 2, 0], [2, 0, 1]) else -1
        dt = (a * d - b * c) % 3
        assert (sign == 1) == (dt == 1), (a, b, c, d)
        if dt == 2:
            assert sum(1 for k in range(3) if perm[k] == k) == 1
            assert (a + d) % 3 == 0
    return {"B0_9_order": count, "affine_action_checked": True}


# ---------------------------------------------------------------- G5: S_4
def compose(p, q):  # (p*q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(len(q)))


def s4():
    S4 = list(itertools.permutations(range(4)))

    def cyc_type(p):
        seen, t = set(), []
        for i in range(4):
            if i in seen:
                continue
            j, L = i, 0
            while j not in seen:
                seen.add(j)
                j = p[j]
                L += 1
            t.append(L)
        return tuple(sorted(t))

    four = {p for p in S4 if cyc_type(p) == (4,)}
    subs = set()
    for a in S4:
        for b in S4:
            S = {tuple(range(4))}
            fr = [tuple(range(4))]
            while fr:
                new = []
                for x in fr:
                    for g in (a, b):
                        y = compose(x, g)
                        if y not in S:
                            S.add(y)
                            new.append(y)
                fr = new
            subs.add(frozenset(S))
    free = [S for S in subs if not (S & four)]
    maxfree = [S for S in free if not any(S < T for T in free)]
    desc = sorted((len(S), sorted(cyc_type(p) for p in S).count((1, 1, 2))) for S in maxfree)
    # A_4 (12, no transpositions), four S_3 (6, three transpositions), three Klein_a (4, two)
    assert desc == [(4, 2)] * 3 + [(6, 3)] * 4 + [(12, 0)], desc
    pairings = [frozenset({frozenset({0, 1}), frozenset({2, 3})}),
                frozenset({frozenset({0, 2}), frozenset({1, 3})}),
                frozenset({frozenset({0, 3}), frozenset({1, 2})})]
    for p in S4:
        img = [frozenset(frozenset(p[i] for i in pr) for pr in P2) for P2 in pairings]
        perm = [pairings.index(x) for x in img]
        fixed = [i for i in range(3) if perm[i] == i]
        odd = len(fixed) == 1
        swaps = False
        if odd:
            pr = list(pairings[fixed[0]])[0]  # one 2-subset of the fixed pairing (a sheet)
            swaps = frozenset(p[i] for i in pr) != pr
        assert (p in four) == (odd and swaps), p
    return {"maximal_4cycle_free": [{"order": a, "transpositions": b} for a, b in desc],
            "criterion_4cycle_iff_odd_and_sheet_swap": True}


# ---------------------------------------------------------------- G6: w-line genera
def rh_genus(n_points, local_cycle_counts):
    s = sum(n_points - c for c in local_cycle_counts)
    two_g_minus_2 = -2 * n_points + s
    assert two_g_minus_2 % 2 == 0
    return two_g_minus_2 // 2 + 1


def wline():
    # local classes: 3-cycle at w = -27 and w = oo; double transposition at the four w_e
    # letters (4 points): 3-cycle -> cycles 2; double transposition -> cycles 2
    g_letters = rh_genus(4, [2, 2] + [2] * 4)
    # sheets = 2-subsets (6 points): 3-cycle -> 2 cycles; double transposition -> 4 cycles
    g_sheets = rh_genus(6, [2, 2] + [4] * 4)
    # regular action of A_4 (12 points): 3-cycle -> 4 cycles; double transposition -> 6 cycles
    g_reg = rh_genus(12, [4, 4] + [6] * 4)
    # the three h over w (X_0(9) -> X_0(3)): 3-cycle -> 1 cycle; double transposition -> 3
    g_h = rh_genus(3, [1, 1] + [3] * 4)
    assert (g_letters, g_sheets, g_reg, g_h) == (3, 3, 9, 0)
    return {"X_S3_letters_genus": g_letters, "Z3_sheets_genus": g_sheets,
            "A4_closure_genus": g_reg, "X0_9_over_X0_3_genus": g_h}


def main():
    res = {"G1_G2_level7": level7(), "G3_level3": level3(), "G4_level9": level9(),
           "G5_S4": s4(), "G6_wline": wline()}
    text = json.dumps(res, indent=1, sort_keys=True) + "\n"
    if len(sys.argv) > 2 and sys.argv[1] == "--out":
        with open(sys.argv[2], "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
