#!/usr/bin/env python3
"""C1377 red team: exact local monodromy, orbit counts and genus bound for the
mod-7 Abel-Jacobi torsor of the Fano family over the t-line (X_0(3)).

Standard library only, exact integer arithmetic, deterministic output (JSON on
stdout with sorted keys; `--table` prints the orbit table that orbits.rs, the
Ergodis route, reproduces byte for byte).

Conventions.  V = Sym^5 of the standard module F_7^2 (binary quintics, basis
x^(5-i) y^i, action (g.f)(x,y) = f((x,y)g)); the geometric Tate twist is
trivial.  A point of V is coded as sum c_i 7^i.  An affine element (v,g) is
x -> g x + v.
"""
import json
import sys
from fractions import Fraction
from itertools import product
from math import comb

P = 7
N = P ** 6

# ---------------------------------------------------------------- polynomials
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r

def padd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i] += x
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r

def pscale(c, a):
    return [c * x for x in a]

def ppow(a, n):
    r = [1]
    for _ in range(n):
        r = pmul(r, a)
    return r

def pdeg(a):
    return max(i for i, x in enumerate(a) if x != 0)

def ord_at(a, root):
    """Order of vanishing of the integer polynomial a at the integer root."""
    k = 0
    a = list(a)
    while True:
        val = sum(c * root ** i for i, c in enumerate(a))
        if val != 0:
            return k
        # synthetic division by (t - root)
        q = [0] * (len(a) - 1)
        carry = 0
        for i in range(len(a) - 1, 0, -1):
            carry = a[i] + carry * root
            q[i - 1] = carry
        a = q
        k += 1

# Root model R_t of the paper (cycles.tex, eq. root-model), d = t - 5.
d = [-5, 1]
A = pscale(-27, pmul(pmul(ppow(d, 2), [3, 1]), [27, 1]))
B = pscale(54, pmul(pmul(ppow(d, 3), [27, 1]), [-27, 18, 1]))
C4 = pscale(-48, A)
C6 = pscale(-864, B)
DISC = pscale(-16, padd(pscale(4, ppow(A, 3)), pscale(27, ppow(B, 2))))

def kodaira(v4, v6, vd):
    """Tate's algorithm in residue characteristic 0 for a minimal triple."""
    assert v4 < 4 or v6 < 6
    if vd == 0:
        return "I0"
    if v4 == 0 and v6 == 0:
        return "I%d" % vd
    if vd == 2 and v6 == 1 and v4 >= 1:
        return "II"
    if vd == 6 and v4 >= 2 and v6 >= 3:
        return "I0*"
    raise AssertionError((v4, v6, vd))

def local_types():
    # discriminant identity: Delta = 2^12 3^12 (t-5)^6 t (t+27)^2
    rhs = pscale(2 ** 12 * 3 ** 12, pmul(pmul(ppow(d, 6), [0, 1]), ppow([27, 1], 2)))
    assert DISC == rhs, "discriminant identity"
    out = {}
    for name, root in (("t=0", 0), ("t=5", 5), ("t=-27", -27)):
        v = (ord_at(C4, root), ord_at(C6, root), ord_at(DISC, root))
        out[name] = {"valuations_c4_c6_disc": list(v), "kodaira": kodaira(*v)}
    k = 1  # weights (4k,6k,12k) at infinity; deg A = 4, deg B = 6
    assert pdeg(A) == 4 and pdeg(B) == 6 and pdeg(DISC) == 9
    v = (4 * k - pdeg(C4), 6 * k - pdeg(C6), 12 * k - pdeg(DISC))
    out["t=inf"] = {"valuations_c4_c6_disc": list(v), "kodaira": kodaira(*v)}
    euler = {"I1": 1, "I3": 3, "II": 2, "I0*": 6}
    assert sum(euler[x["kodaira"]] for x in out.values()) == 12
    return out

# ------------------------------------------------------------ linear algebra
def mat_mul(a, b, p=P):
    n, m, k = len(a), len(b[0]), len(b)
    return [[sum(a[i][l] * b[l][j] for l in range(k)) % p for j in range(m)] for i in range(n)]

def mat_vec(a, v, p=P):
    return [sum(a[i][j] * v[j] for j in range(len(v))) % p for i in range(len(a))]

def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]

def rref(m, p=P):
    m = [row[:] for row in m]
    piv = []
    r = 0
    cols = len(m[0]) if m else 0
    for c in range(cols):
        pr = next((i for i in range(r, len(m)) if m[i][c] % p), None)
        if pr is None:
            continue
        m[r], m[pr] = m[pr], m[r]
        inv = pow(m[r][c], -1, p)
        m[r] = [x * inv % p for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] % p:
                f = m[i][c]
                m[i] = [(x - f * y) % p for x, y in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    return m[:r], piv

def rank(m):
    return len(rref(m)[1])

def nullspace(m, p=P):
    """Basis of {x : m x = 0}."""
    rows, piv = rref(m, p)
    n = len(m[0])
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        x = [0] * n
        x[f] = 1
        for r, c in enumerate(piv):
            x[c] = (-rows[r][f]) % p
        basis.append(x)
    return basis

def transpose(m):
    return [list(r) for r in zip(*m)]

def sym5(g):
    """Matrix of g on binary quintics, basis x^(5-i) y^i, (g.f)(x,y)=f((x,y)g)."""
    (a, b), (c, dd) = g
    cols = []
    for i in range(6):
        # x -> a x + c y, y -> b x + d y applied to x^(5-i) y^i
        px = [1]
        for _ in range(5 - i):
            px = pmul(px, [a, c])      # a*x + c*y, list index = power of y
        for _ in range(i):
            px = pmul(px, [b, dd])
        # px[j] = coefficient of x^(5-j) y^j
        cols.append([x % P for x in px])
    return transpose(cols)

def mat_pow(m, k):
    r = ident(len(m))
    for _ in range(k):
        r = mat_mul(r, m)
    return r

def order(m):
    k, r, one = 1, m, ident(len(m))
    while r != one:
        r = mat_mul(r, m)
        k += 1
    return k

def code(v):
    return sum(c * P ** i for i, c in enumerate(v))

# -------------------------------------------------------- the monodromy tuple
T = ((1, 1), (0, 1))                 # I1 at t = 0 (class of a regular unipotent)
PP = ((1, 0), (-3, 1))               # I3 at t = inf, conjugate to T^3 in SL_2(Z)
ELL = ((-1, 1), (-3, 2))             # II at t = -27: -(T PP)^(-1), trace 1, order 6
MINUS = ((-1, 0), (0, -1))           # I0* at t = 5
TUPLE = (("t=0", T), ("t=inf", PP), ("t=-27", ELL), ("t=5", MINUS))

def m2(a, b):
    return tuple(tuple(sum(a[i][l] * b[l][j] for l in range(2)) for j in range(2)) for i in range(2))

def red(g):
    return tuple(tuple(x % P for x in r) for r in g)

def closure(gens):
    gens = [red(g) for g in gens]
    seen = {red(((1, 0), (0, 1)))}
    todo = list(seen)
    while todo:
        h = todo.pop()
        for g in gens:
            n = red(m2(h, g))
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return seen

# --------------------------------------------------------------- orbit counts
def affine_orbits_burnside(g, v):
    """Orbits of <x -> g x + v> on F_7^6 by Burnside; returns (order, #orbits, fixed counts)."""
    m = order(g)
    # (v,g)^k = (S_k v, g^k), S_k = 1 + g + ... + g^(k-1)
    def power(k):
        gk, s, cur = ident(6), [[0] * 6 for _ in range(6)], ident(6)
        for _ in range(k):
            s = [[(s[i][j] + cur[i][j]) % P for j in range(6)] for i in range(6)]
            cur = mat_mul(cur, g)
        return cur, mat_vec(s, v)
    _, w = power(m)
    n = m if not any(w) else m * P
    total, fixes = 0, []
    for k in range(n):
        gk, vk = power(k)
        a = [[(gk[i][j] - int(i == j)) % P for j in range(6)] for i in range(6)]
        r = rank(a)
        aug = [a[i] + [(-vk[i]) % P] for i in range(6)]
        f = P ** (6 - r) if rank(aug) == r else 0
        fixes.append(f)
        total += f
    assert total % n == 0
    return n, total // n, fixes

def affine_orbits_direct(g, v):
    """Independent route: follow the cycles of x -> g x + v on all 7^6 points."""
    cols = [code([g[i][j] for i in range(6)]) for j in range(6)]  # image of e_j, coded
    # image of point = sum_j x_j * col_j (digitwise mod 7) + v: do it with vectors
    seen = bytearray(N)
    hist = {}
    gt = [[g[i][j] for j in range(6)] for i in range(6)]
    def step(x):
        digs = [(x // P ** i) % P for i in range(6)]
        return code([(sum(gt[i][j] * digs[j] for j in range(6)) + v[i]) % P for i in range(6)])
    count = 0
    for x in range(N):
        if seen[x]:
            continue
        y, length = x, 0
        while not seen[y]:
            seen[y] = 1
            y = step(y)
            length += 1
        assert y == x
        hist[length] = hist.get(length, 0) + 1
        count += 1
    return count, hist

def table_rows(direct):
    """One row per branch point, basis index i and scalar lam: translation lam*e_i."""
    rows = []
    for name, g2 in TUPLE:
        g = sym5(g2)
        for i in range(6):
            for lam in range(P):
                if lam == 0 and i > 0:
                    continue
                v = [0] * 6
                v[i] = lam
                n, orbits, _ = affine_orbits_burnside(g, v)
                rows.append((name, i, lam, n, orbits))
        if direct:
            for (nm, i, lam, n, orbits) in [r for r in rows if r[0] == name]:
                v = [0] * 6
                v[i] = lam
                c, hist = affine_orbits_direct(g, v)
                assert c == orbits and max(hist) == n, (name, i, lam)
    return rows

# ------------------------------------------- fixed vectors (torsion locus)
def gl2():
    return [((a, b), (c, dd)) for a, b, c, dd in product(range(P), repeat=4) if (a * dd - b * c) % P]

def twisted(g2):
    """Action on V(-2) = Sym^5 (x) det^(-2), the module T/7T."""
    det = (g2[0][0] * g2[1][1] - g2[0][1] * g2[1][0]) % P
    s = pow(det, -2, P)
    return [[x * s % P for x in row] for row in sym5(g2)]

def span_vectors(basis):
    for coeffs in product(range(P), repeat=len(basis)):
        yield tuple(sum(c * b[i] for c, b in zip(coeffs, basis)) % P for i in range(6))

def torsion_locus(sl_tuple):
    G = gl2()
    stab = {}
    for g in G:
        m = twisted(g)
        a = [[(m[i][j] - int(i == j)) % P for j in range(6)] for i in range(6)]
        ns = nullspace(a)
        if not ns or g == ((1, 0), (0, 1)):
            continue
        for v in span_vectors(ns):
            if any(v):
                stab.setdefault(v, set()).add(g)
    groups = {}
    for v, s in stab.items():
        s.add(((1, 0), (0, 1)))
        groups.setdefault(frozenset(s), 0)
        groups[frozenset(s)] += 1
    sl = sorted(closure([g for _, g in sl_tuple]))
    assert len(sl) == 336
    summary = {}
    for H in groups:
        H0 = frozenset(h for h in H if (h[0][0] * h[1][1] - h[0][1] * h[1][0]) % P == 1)
        dets = {(h[0][0] * h[1][1] - h[0][1] * h[1][0]) % P for h in H}
        # right cosets H0 g of SL_2(F_7); generators act by right multiplication
        coset_of = {}
        reps = []
        for g in sl:
            if g in coset_of:
                continue
            idx = len(reps)
            reps.append(g)
            for h in H0:
                coset_of[red(m2(h, g))] = idx
        n = len(reps)
        assert n * len(H0) == 336
        ram = []
        for _, gen in sl_tuple:
            perm = [coset_of[red(m2(r, gen))] for r in reps]
            seen, cyc = [False] * n, 0
            for x in range(n):
                if not seen[x]:
                    cyc += 1
                    while not seen[x]:
                        seen[x] = True
                        x = perm[x]
            ram.append(n - cyc)
        two_g_minus_2 = -2 * n + sum(ram)
        assert two_g_minus_2 % 2 == 0
        genus = two_g_minus_2 // 2 + 1
        key = "order=%d det_image=%d sl_part=%d degree=%d genus=%d" % (len(H), len(dets), len(H0), n, genus)
        summary[key] = summary.get(key, 0) + 1
    return {"nonzero_vectors_with_nontrivial_stabilizer": len(stab),
            "distinct_nontrivial_stabilizers": len(groups),
            "stabilizer_types_count_of_subgroups": summary}

# ----------------------------------------------------------------------- main
def main():
    out = {}
    out["local_types"] = local_types()

    # the tuple: product one, classes, group generated
    prod = ((1, 0), (0, 1))
    for _, g in TUPLE:
        prod = m2(prod, g)
    assert prod == ((1, 0), (0, 1)), "product of the tuple in SL_2(Z)"
    assert all(g[0][0] * g[1][1] - g[0][1] * g[1][0] == 1 for _, g in TUPLE)
    assert ELL[0][0] + ELL[1][1] == 1
    assert len(closure([T, PP])) == 336, "two transvections generate SL_2(F_7)"
    assert len(closure([g for _, g in TUPLE])) == 336
    out["linear_group_order"] = 336

    # Sym^5 is a homomorphism for the convention used
    for a in (T, PP, ELL):
        for b in (T, PP, ELL):
            assert sym5(red(m2(a, b))) == mat_mul(sym5(a), sym5(b))

    S = {name: sym5(g) for name, g in TUPLE}
    # irreducibility: the T-stable subspaces are the chain ker (T-1)^k (single
    # Jordan block), and none of the proper ones is stable under PP.
    u = [[(S["t=0"][i][j] - int(i == j)) % P for j in range(6)] for i in range(6)]
    chain = []
    for k in range(1, 6):
        ker = nullspace(mat_pow(u, k))
        assert len(ker) == k, "single Jordan block"
        img = [mat_vec(S["t=inf"], b) for b in ker]
        assert rank(ker + img) > k, "ker (T-1)^%d is not PP-stable" % k
        chain.append(k)
    assert mat_pow(u, 6) == [[0] * 6 for _ in range(6)] and mat_pow(u, 5) != [[0] * 6 for _ in range(6)]
    out["sym5_irreducible_and_no_invariants"] = True
    assert S["t=5"] == [[(-int(i == j)) % P for j in range(6)] for i in range(6)], "-1 acts by -1 (Sah)"

    # local data: coinvariants, orders, eigen-structure
    local = {}
    for name, g in S.items():
        a = [[(g[i][j] - int(i == j)) % P for j in range(6)] for i in range(6)]
        r = rank(a)
        # every class of V/(g-1)V is represented by some lam*e_i
        functionals = nullspace(transpose(a))      # left kernel: classes
        assert len(functionals) == 6 - r
        covered = (6 - r == 0) or (6 - r == 1 and any(functionals[0]))
        assert covered
        local[name] = {"order_linear": order(g), "dim_coinvariants": 6 - r,
                       "dim_fixed": 6 - r}
    out["local_linear"] = local

    rows = table_rows(direct="--direct" in sys.argv)
    # orbits of SL_2(F_7) on V (Burnside over the group); a global affine group
    # <(lam e_i, g_0), (0, g_inf), (0, g_-27)> has this many orbits when the
    # cocycle is a coboundary and one orbit otherwise (translations fill V)
    sl = sorted(closure([g for _, g in TUPLE]))
    tot = 0
    for h in sl:
        m = sym5(h)
        tot += P ** (6 - rank([[(m[i][j] - int(i == j)) % P for j in range(6)] for i in range(6)]))
    assert tot % 336 == 0
    out["orbits_of_SL2_on_V"] = tot // 336
    # the cocycle (lam e_i, 0, 0) on the free generators g_0, g_inf, g_-27 is a
    # coboundary iff some w has (g_0-1)w = lam e_i, (g_inf-1)w = 0, (g_-27-1)w = 0
    stack = []
    for name in ("t=0", "t=inf", "t=-27"):
        stack += [[(S[name][i][j] - int(i == j)) % P for j in range(6)] for i in range(6)]
    group_rows = [("group", 0, 0, tot // 336)]
    for i in range(6):
        rhs = [int(j == i) for j in range(6)] + [0] * 12
        cob = rank([row + [r] for row, r in zip(stack, rhs)]) == rank(stack)
        group_rows.append(("group", i, 1, tot // 336 if cob else 1))
    if "--table" in sys.argv:
        for r in rows:
            print("%s %d %d %d %d" % r)
        for r in group_rows:
            print("%s %d %d %d" % r)
        return
    contrib = {}
    for name, _ in TUPLE:
        vals = sorted({(n, o) for (nm, i, lam, n, o) in rows if nm == name})
        contrib[name] = [{"order": n, "orbits": o, "ramification": N - o} for n, o in vals]
    out["affine_types"] = contrib
    lo = sum(min(x["ramification"] for x in contrib[name]) for name in contrib)
    hi = sum(max(x["ramification"] for x in contrib[name]) for name in contrib)
    assert (-2 * N + lo) % 2 == 0 and (-2 * N + hi) % 2 == 0
    out["degree"] = N
    out["genus_min"] = (-2 * N + lo) // 2 + 1
    out["genus_max"] = (-2 * N + hi) // 2 + 1
    cusps = [min(x["ramification"] for x in contrib[n]) for n in ("t=0", "t=inf")]
    out["genus_claimed_by_astra_three_branch_points"] = (-2 * N + sum(cusps) + min(
        x["ramification"] for x in contrib["t=5"])) // 2 + 1
    out["genus_possible"] = sorted({(-2 * N + a["ramification"] + b["ramification"]
                                     + contrib["t=5"][0]["ramification"]
                                     + contrib["t=-27"][0]["ramification"]) // 2 + 1
                                    for a in contrib["t=0"] for b in contrib["t=inf"]})
    # cohomology dimensions: H^1(F_3, V) and the parabolic subspace
    out["dim_H1_geometric"] = 3 * 6 - 6
    out["dim_H1_parabolic"] = (rank([[(S["t=0"][i][j] - int(i == j)) % P for j in range(6)] for i in range(6)])
                               + rank([[(S["t=inf"][i][j] - int(i == j)) % P for j in range(6)] for i in range(6)])
                               + 6 - 6)
    out["torsion_locus"] = torsion_locus(TUPLE)
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")

if __name__ == "__main__":
    main()
