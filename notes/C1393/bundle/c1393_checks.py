"""C1393 exact checks: Landen step, norm identity, residue graphs, 2-adic
admissible classes, and the sign-witness search over rational j.

Run (from ~/src/othello):
  uv run --python 3.12 --with sympy==1.13.3 python notes/C1393/bundle/c1393_checks.py OUT.json

All arithmetic is exact (SymPy rational functions, integers mod p, integer
matrices mod 2^k). No randomness. Output is canonical JSON (sorted keys).
"""

import json
import sys
from math import gcd, isqrt

import sympy as sp

# ---------------------------------------------------------------------------
# Conventions.
#   Family: C_t : x^4+y^4+z^4+(t-2)(x^2y^2+x^2z^2+y^2z^2) = 0.
#   Legendre curve attached to t: E'_t : y^2 = x(x-1)(x-lam), lam = 1-t.
#   Tower step (Shnidman-Sweeting 2612.00336, Section 13): t' = f(s), s^2 = t,
#   f(s) = 4s/(s+1)^2.
#   Sign function: D(t) = (4-t)(4-3t).
# ---------------------------------------------------------------------------


def f_sym(s):
    return 4 * s / (s + 1) ** 2


def check_landen():
    """2-isogeny of y^2 = x(x-1)(x-lam), lam = 1-s^2, with kernel (1,0)."""
    s, u, y = sp.symbols("s u y")
    t = s**2
    a, b = 1 + t, t  # after u = x-1: y^2 = u(u^2 + a u + b)
    lam = 1 - t
    x = u + 1
    lhs = sp.expand(x * (x - 1) * (x - lam) - u * (u**2 + a * u + b))
    # Velu for kernel (0,0) of y^2 = u(u^2+au+b): X = y^2/u^2, Y = y(b-u^2)/u^2
    # lands on Y^2 = X(X^2 - 2aX + a^2 - 4b).
    # Use the curve relation y^2 = F exactly.
    F = u * (u**2 + a * u + b)
    Xr = F / u**2
    Yr2 = F * (b - u**2) ** 2 / u**4
    velu_ok = sp.simplify(Yr2 - Xr * (Xr**2 - 2 * a * Xr + a**2 - 4 * b)) == 0
    quad = sp.factor(sp.expand(sp.Symbol("X") ** 2 - 2 * a * sp.Symbol("X") + a**2 - 4 * b))
    roots_ok = sp.expand(
        (sp.Symbol("X") - (1 - s) ** 2) * (sp.Symbol("X") - (1 + s) ** 2)
        - (sp.Symbol("X") ** 2 - 2 * a * sp.Symbol("X") + a**2 - 4 * b)
    ) == 0
    # Rescale X = (1+s)^2 x': Legendre parameter lam' = (1-s)^2/(1+s)^2,
    # twisting factor (1+s)^6, a square.
    lam_new = (1 - s) ** 2 / (1 + s) ** 2
    t_new_ok = sp.simplify(1 - lam_new - f_sym(s)) == 0
    # Other sign of s gives lam'' = 1/lam' (swap of the points at x=1, x=lam').
    other_ok = sp.simplify((1 - f_sym(-s)) - 1 / lam_new) == 0
    # f(-s) = f(s)/(f(s)-1)
    conj_ok = sp.simplify(f_sym(-s) - f_sym(s) / (f_sym(s) - 1)) == 0
    # 2-torsion points u = -1 (x = 0) and u = -lam+... (x = lam) map to X = 0:
    # y = 0 there and X = y^2/u^2 = 0, i.e. both go to (0,0) = dual kernel.
    assert lhs == 0, "shift identity failed"
    assert velu_ok, "Velu image not on target curve"
    assert roots_ok, "target quadratic roots mismatch"
    assert t_new_ok, "new t != f(s)"
    assert other_ok, "minus s does not invert lambda"
    assert conj_ok, "f(-s) != f(s)/(f(s)-1)"
    return {
        "shift_identity": lhs == 0,
        "velu_image_on_target": bool(velu_ok),
        "target_roots_(1-s)^2_(1+s)^2": bool(roots_ok),
        "new_t_equals_f(s)": bool(t_new_ok),
        "minus_s_gives_inverse_lambda": bool(other_ok),
        "f(-s)=f(s)/(f(s)-1)": bool(conj_ok),
        "target_quadratic_factored": str(quad),
    }


def check_norm():
    s = sp.symbols("s")
    r = f_sym(s)
    d = 4 - r
    norm = sp.simplify(d * (4 - f_sym(-s)))
    target = 16 * (s**4 + s**2 + 1) / (1 - s**2) ** 2
    via_r = sp.simplify((4 - r) * (3 * r - 4) / (r - 1))
    one_minus_r = sp.simplify(1 - r - ((1 - s) / (1 + s)) ** 2)
    q_factor = sp.expand((s**2 + s + 1) * (s**2 - s + 1) - (s**4 + s**2 + 1))
    # q(u) with u = s^2 equals s^4+s^2+1; and (4-r)(4-3r)/(1-r) is the norm.
    via_D = sp.simplify((4 - r) * (4 - 3 * r) / (1 - r))
    norm_ok = sp.simplify(norm - target) == 0
    via_r_ok = sp.simplify(via_r - target) == 0
    via_D_ok = sp.simplify(via_D - target) == 0
    assert norm_ok, "norm identity N(4-t') failed"
    assert via_r_ok, "norm via r identity failed"
    assert via_D_ok, "norm via D(r)/(1-r) identity failed"
    assert one_minus_r == 0, "1-f(s) square identity failed"
    assert q_factor == 0, "s^4+s^2+1 factorization failed"
    return {
        "norm_N(4-t')=16(s^4+s^2+1)/(1-s^2)^2": norm_ok,
        "norm_equals_(4-r)(3r-4)/(r-1)": via_r_ok,
        "norm_equals_D(r)/(1-r)": via_D_ok,
        "1-f(s)=((1-s)/(1+s))^2": one_minus_r == 0,
        "s^4+s^2+1=(s^2+s+1)(s^2-s+1)": q_factor == 0,
    }


def check_isogeny_degree():
    """On W (standard 3-dim rep of S4), 3 + sum of the three double
    transpositions acts as 2: hence sum_i pi_i^* pi_i* = [2] on Jac(C_t),
    where pi_i : C_t -> C_t/<iota_i> and iota_i run over V4 = diag(+-1)."""
    # On H^1(C) = W (x) N the group V4 acts through W; W is realised as the
    # sum-zero part of the permutation representation of S4 on 4 letters.
    def perm_matrix(p):
        M = sp.zeros(4, 4)
        for i, j in enumerate(p):
            M[j, i] = 1
        return M

    # double transpositions
    dts = [(1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)]
    S = 3 * sp.eye(4) + sum((perm_matrix(p) for p in dts), sp.zeros(4, 4))
    # restrict to W = {sum = 0}: basis e0-e3, e1-e3, e2-e3
    B = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1], [-1, -1, -1]])
    img = S * B
    sol = B.solve_least_squares(img)
    on_W_is_2 = sp.simplify(sol - 2 * sp.eye(3)) == sp.zeros(3, 3)
    assert on_W_is_2, "(3 + sum double transpositions)|_W != 2"
    return {"(3+sum double transpositions)|_W == 2": bool(on_W_is_2)}


# ---------------------------------------------------------------------------
# Residue graphs.
# ---------------------------------------------------------------------------


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(n + 1) if sieve[i]]


def sqrt_table(p):
    roots = {}
    for s in range(1, p):
        roots.setdefault(s * s % p, []).append(s)
    return roots


def residue_graph(p):
    """Vertices t in F_p \\ {0,1}; edges t -> f(s) for s^2 = t, s != -1."""
    roots = sqrt_table(p)
    succ = {}
    for t in range(2, p):
        out = []
        for s in roots.get(t, []):
            if (s + 1) % p == 0:
                continue
            v = 4 * s * pow((s + 1) * (s + 1), p - 2, p) % p
            out.append(v)
        succ[t] = out
    return succ


def periodic_and_infinite(p, succ):
    verts = list(succ)
    # infinite forward path: iteratively prune vertices with no surviving successor
    alive = set(verts)
    changed = True
    while changed:
        changed = False
        for v in list(alive):
            if not any(w in alive for w in succ[v]):
                alive.discard(v)
                changed = True
    inf = alive
    # periodic: vertices on a directed cycle = vertices reachable from themselves
    # Tarjan SCC (iterative) on the subgraph `inf`.
    index = {}
    low = {}
    onstack = set()
    stack = []
    comp = {}
    counter = [0]
    ncomp = [0]
    for root in sorted(inf):
        if root in index:
            continue
        work = [(root, iter([w for w in succ[root] if w in inf]))]
        index[root] = low[root] = counter[0]
        counter[0] += 1
        stack.append(root)
        onstack.add(root)
        while work:
            v, it = work[-1]
            advanced = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = counter[0]
                    counter[0] += 1
                    stack.append(w)
                    onstack.add(w)
                    work.append((w, iter([x for x in succ[w] if x in inf])))
                    advanced = True
                    break
                elif w in onstack:
                    low[v] = min(low[v], index[w])
            if advanced:
                continue
            work.pop()
            if work:
                u = work[-1][0]
                low[u] = min(low[u], low[v])
            if low[v] == index[v]:
                members = []
                while True:
                    w = stack.pop()
                    onstack.discard(w)
                    comp[w] = ncomp[0]
                    members.append(w)
                    if w == v:
                        break
                ncomp[0] += 1
    size = {}
    for v, c in comp.items():
        size[c] = size.get(c, 0) + 1
    per = set()
    for v in inf:
        c = comp[v]
        if size[c] > 1 or v in succ[v]:
            per.add(v)
    return inf, per


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def check_residue_graphs(pmax):
    rows = []
    all_S_in_Per = True
    all_per_squares = True
    p3_criterion = True
    for p in primes_upto(pmax):
        if p < 5:
            continue
        succ = residue_graph(p)
        inf, per = periodic_and_infinite(p, succ)
        # S_p: Frobenius has eigenlines through (1,0) [forward direction from t]
        # and through (0,0) [forward direction from 1-t].
        S = {t for t in inf if (1 - t) % p in inf}
        if not S <= per:
            all_S_in_Per = False
        for t in per:
            if legendre(t, p) != 1 or legendre(1 - t, p) != 1:
                all_per_squares = False
        if p % 4 == 3:
            sq = {t for t in range(2, p) if legendre(t, p) == 1 and legendre(1 - t, p) == 1}
            if sq != per or len(per) != (p - 3) // 4:
                p3_criterion = False
        rows.append([p, len(inf), len(per), len(S), len(per - S)])
    per_equals_S_all = all(r[4] == 0 for r in rows)
    assert all_S_in_Per, "S_p not subset of Per_p"
    assert all_per_squares, "periodic vertex with non-square t or 1-t"
    assert p3_criterion, "p=3 mod 4 periodic characterization failed"
    assert per_equals_S_all, "Per_p != S_p for some p"
    return {
        "pmax": pmax,
        "S_p subset Per_p for all p": all_S_in_Per,
        "every periodic t has t and 1-t nonzero squares": all_per_squares,
        "p=3 mod 4: Per_p = {t: t,1-t nonzero squares}, size (p-3)/4": p3_criterion,
        "rows[p, #inf, #per, #S, #(per-S)] (first 40)": rows[:40],
        "primes_checked": len(rows),
        "per_equals_S_all": per_equals_S_all,
    }


# ---------------------------------------------------------------------------
# 2-adic admissible classes in Gamma(2)/Gamma(2^k).
# ---------------------------------------------------------------------------


def mat_mul(A, B, m):
    return (
        (A[0] * B[0] + A[1] * B[2]) % m,
        (A[0] * B[1] + A[1] * B[3]) % m,
        (A[2] * B[0] + A[3] * B[2]) % m,
        (A[2] * B[1] + A[3] * B[3]) % m,
    )


def mat_inv(A, m):
    det = (A[0] * A[3] - A[1] * A[2]) % m
    di = pow(det, -1, m)
    return ((A[3] * di) % m, (-A[1] * di) % m, (-A[2] * di) % m, (A[0] * di) % m)


def check_admissible(k):
    m = 2**k
    odd = [x for x in range(m) if x % 2 == 1]
    ev = [x for x in range(m) if x % 2 == 0]
    gamma2 = [(a, b, c, d) for a in odd for b in ev for c in ev for d in odd]
    diag = [(a, 0, 0, d) for a in odd for d in odd]
    adm = set()
    for P in gamma2:
        Pi = mat_inv(P, m)
        for D in diag:
            adm.add(mat_mul(mat_mul(P, D, m), Pi, m))
    # subgroup generated by adm
    gen = set(adm)
    frontier = list(gen)
    while frontier:
        new = []
        for g in frontier:
            for h in adm:
                x = mat_mul(g, h, m)
                if x not in gen:
                    gen.add(x)
                    new.append(x)
        frontier = new
    diag4 = {g for g in gamma2 if g[1] % 4 == 0 and g[2] % 4 == 0}
    assert adm <= diag4, f"admissible not subset of Gamma_diag(4) at k={k}"
    assert gen == diag4, f"<admissible> != Gamma_diag(4) at k={k}"
    assert len(gamma2) // len(gen) == 4, f"index of Gamma_diag(4) != 4 at k={k}"
    return {
        "k": k,
        "|Gamma(2)/Gamma(2^k)|": len(gamma2),
        "#admissible classes": len(adm),
        "admissible subset of Gamma_diag(4)": adm <= diag4,
        "|<admissible>|": len(gen),
        "<admissible> == Gamma_diag(4)": gen == diag4,
        "index in Gamma(2)": len(gamma2) // len(gen),
    }


# ---------------------------------------------------------------------------
# Sign-witness search over rational j.
# ---------------------------------------------------------------------------

CM_J = {
    sp.Rational(0), sp.Rational(1728), sp.Rational(-3375), sp.Rational(8000),
    sp.Rational(-32768), sp.Rational(54000), sp.Rational(287496),
    sp.Rational(-884736), sp.Rational(-12288000), sp.Rational(16581375),
    sp.Rational(-884736000), sp.Rational(-147197952000),
    sp.Rational(-262537412640768000),
}


def j_of_t_mod(t, p):
    lam = (1 - t) % p
    num = 256 * pow(lam * lam - lam + 1, 3, p) % p
    den = lam * lam * (lam - 1) * (lam - 1) % p
    if den == 0:
        return None
    return num * pow(den, p - 2, p) % p


def witness_tables(pmax):
    tables = {}
    for p in primes_upto(pmax):
        if p < 5:
            continue
        succ = residue_graph(p)
        _, per = periodic_and_infinite(p, succ)
        good = {}
        for t in sorted(per):
            if t in (0, 1, 4):
                continue
            D = (4 - t) * (4 - 3 * t) % p
            if legendre(D, p) != -1:
                continue
            jv = j_of_t_mod(t, p)
            if jv is None or jv in (0, 1728 % p):
                continue
            good.setdefault(jv, t)
        tables[p] = good
    return tables


def find_witness(a, b, tables):
    for p, good in tables.items():
        if b % p == 0:
            continue
        jv = a * pow(b, p - 2, p) % p
        if jv in (0, 1728 % p):
            continue
        if jv in good:
            return [p, good[jv]]
    return None


def witness_search(H, pmax):
    tables = witness_tables(pmax)
    tested = 0
    found = 0
    missing = []
    maxp = 0
    hist = {}
    for b in range(1, H + 1):
        for a in range(-H, H + 1):
            if gcd(a, b) != 1:
                continue
            if sp.Rational(a, b) in CM_J:
                continue
            tested += 1
            w = find_witness(a, b, tables)
            if w is None:
                missing.append([a, b])
            else:
                found += 1
                maxp = max(maxp, w[0])
                hist[w[0]] = hist.get(w[0], 0) + 1
    # conic family: D(t) a rational square, t = (4k^2-4)/(k^2-3)
    fam = []
    for u in range(-12, 13):
        for v in range(1, 13):
            if gcd(u, v) != 1:
                continue
            k = sp.Rational(u, v)
            if k**2 == 3:
                continue
            t = (4 * k**2 - 4) / (k**2 - 3)
            lam = 1 - t
            if lam in (0, 1):
                continue
            jj = 256 * (lam**2 - lam + 1) ** 3 / (lam**2 * (lam - 1) ** 2)
            if jj in CM_J:
                continue
            w = find_witness(int(jj.p), int(jj.q), tables)
            fam.append([str(t), str(jj), w])
    fam.sort(key=lambda r: (r[0], r[1]))
    fam_missing = [r for r in fam if r[2] is None]
    assert found == tested and not missing, f"missing witnesses in box H={H}: {missing[:5]}"
    assert not fam_missing, f"missing witnesses in conic family: {fam_missing[:5]}"
    return {
        "height_bound_H": H,
        "prime_bound": pmax,
        "j_tested_noncm": tested,
        "j_with_witness": found,
        "j_without_witness": missing,
        "max_least_witness_prime": maxp,
        "least_witness_prime_histogram_top": sorted(hist.items())[:15],
        "conic_family_t_on_w^2=D(t)": {
            "count": len(fam),
            "without_witness": fam_missing,
            "max_witness_prime": max((r[2][0] for r in fam if r[2]), default=0),
        },
    }


def check_j_minus_1728():
    """Verify J(t) - 1728 is a square in Q(t)."""
    t = sp.symbols("t")
    lam = 1 - t
    J = 256 * (lam**2 - lam + 1) ** 3 / (lam**2 * (lam - 1) ** 2)
    rhs = 64 * (t + 1) ** 2 * (2 * t - 1) ** 2 * (t - 2) ** 2 / (t**2 * (1 - t) ** 2)
    ok = sp.simplify(J - 1728 - rhs) == 0
    assert ok, "J(t)-1728 square identity failed"
    return {
        "J(t)-1728_identity": ok,
    }


def check_t49(pmax=200):
    """Condition (W) and explicit arithmetic at the Schoen/BST base point t0 = 49 (a = 47)."""
    t = 49
    a = t - 2
    lam = 1 - t
    j = sp.Rational(256 * (lam**2 - lam + 1) ** 3, lam**2 * (lam - 1) ** 2)
    # Verify j = 2353^3 / (3^2 * 7^4)
    j_factored_ok = j == sp.Rational(2353**3, 3**2 * 7**4) and 2353 % 7 != 0
    # Verify Schoen's E_47 is 2-isogenous over Q to E_49 (twist of E'_49 by 4-49 = -45 = -5*3^2).
    # E_47 : y^2 = (a^2-4)x^3 + (2a^2-4a)x^2 + (a^2-4)x, divide by (a^2-4) = 2205 = 5*21^2:
    # twist by 5 of y^2 = x(x^2 + (94/49)x + 1), which after x -> x/49 is y^2 = x(x^2 + 94x + 2401).
    # Velu 2-isogeny with kernel (0,0) sends y^2 = x(x^2 + Ax + B) to Y^2 = X(X^2 - 2AX + A^2 - 4B).
    A, B = 94, 2401
    X = sp.Symbol("X")
    velu_poly = sp.expand(X * (X**2 - 2 * A * X + A**2 - 4 * B))
    # Substitute X = -4*x: (-4)^3 * x*(x-1)*(x+48) = -64 * x*(x-1)*(x+48), so Y^2 = -64*x(x-1)(x+48),
    # i.e. (-1)*y1^2 = x(x-1)(x+48), twist by -1 of E'_49. Including the factor 5 gives twist by -5,
    # which is 4 - 49 = -45 = -5*3^2 up to squares.
    x = sp.Symbol("x")
    iso_ok = sp.expand(velu_poly.subs(X, -4 * x) + 64 * x * (x - 1) * (x - lam)) == 0
    a2_minus_4_ok = (a**2 - 4) == 5 * 21**2 and (2 * a**2 - 4 * a) * 49 == 94 * (a**2 - 4)
    twist_match_ok = (4 - t) == -5 * 3**2
    # Square classes at t = 49: -1, 1-t = -48 = -3*4^2, D(49) = 6435 = 3^2*715.
    D49 = (4 - t) * (4 - 3 * t)
    sqfree_gens = [-1, -3, 715]
    non_empty_prods = []
    for mask in range(1, 8):
        p = 1
        for i in range(3):
            if (mask >> i) & 1:
                p *= sqfree_gens[i]
        non_empty_prods.append(p)
    # Check none of the 7 products is a rational square
    indep_ok = all(not (p > 0 and isqrt(p) ** 2 == p) for p in non_empty_prods)
    unram17_ok = all(g % 17 != 0 for g in sqfree_gens)
    # First tower steps t1 = f(+-7): both have v_7(t1) = 1
    t1_plus = sp.Rational(4 * 7, (7 + 1) ** 2)
    t1_minus = sp.Rational(-4 * 7, (-7 + 1) ** 2)
    v7_t1_ok = (t1_plus == sp.Rational(7, 16)) and (t1_minus == sp.Rational(-7, 9))
    wit = []
    for p in primes_upto(pmax):
        if p < 5 or t % p in (0, 1, 4):
            continue
        _, per = periodic_and_infinite(p, residue_graph(p))
        r = t % p
        if r in per and legendre((4 - r) * (4 - 3 * r), p) == -1:
            wit.append(p)
    assert j_factored_ok, "j(E'_49) factorization failed"
    assert j not in CM_J, "j(E'_49) unexpectedly CM"
    assert iso_ok and a2_minus_4_ok and twist_match_ok, "E47 2-isogeny to E49 failed"
    assert indep_ok, "square classes -1, -3, 715 not independent"
    assert unram17_ok, "M ramified at 17"
    assert v7_t1_ok, "v_7(t1) != 1"
    assert wit and wit[0] == 19, f"unexpected t49 witness primes: {wit[:5]}"
    return {
        "j(E'_49)": str(j),
        "j_equals_2353^3_over_3^2_7^4": bool(j_factored_ok),
        "is_CM": j in CM_J,
        "E47_2isogenous_to_E49": bool(iso_ok and a2_minus_4_ok and twist_match_ok),
        "D(49)": D49,
        "square_classes_-1_-3_715_independent": bool(indep_ok),
        "M_unramified_at_17": bool(unram17_ok),
        "t1_from_pm7_v7_equals_1": bool(v7_t1_ok),
        "witness_primes_below_200": wit,
    }


def main():
    out = {
        "base_point_t49": check_t49(),
        "j_minus_1728": check_j_minus_1728(),
        "landen_step": check_landen(),
        "norm_identity": check_norm(),
        "isogeny_degree_on_W": check_isogeny_degree(),
        "residue_graphs": check_residue_graphs(1000),
        "admissible_k3": check_admissible(3),
        "admissible_k4": check_admissible(4),
        "witness_search": witness_search(60, 3000),
    }
    with open(sys.argv[1], "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True, default=str)
        fh.write("\n")


if __name__ == "__main__":
    main()
