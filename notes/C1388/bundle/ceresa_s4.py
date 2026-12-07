"""C1388 exact checks for the genus-three S4 family
    C_t : x^4 + y^4 + z^4 + (t-2)(x^2 y^2 + x^2 z^2 + y^2 z^2) = 0
of Shnidman-Sweeting (arXiv:2612.00332, Section 5), as used in notes/C1388/report.md.

Checks (all exact, SymPy over Q / Q(t), plus integer and Fraction arithmetic):
  A. singular members of the pencil C_t (elimination over Q[t]);
  B. Kodaira data of E_t : y^2 = x(x+t-4)(x-t^2+5t-4) on P^1_t (minimal over P^1, N = 1);
  C. the quotient C_t/<x -> -x>: its Jacobian lies in the Q(t)-rational 2-isogeny class of E_t
     with no quadratic twist (identification of the residual local system);
  D. S4 character computation: (wedge^3 W)^S4 = 1, (S_(2,1) W)^S4 = 0 for W = std (x) sgn;
  E. affine local orders in Sym^3(F_l^2) x| SL_2(F_l) for unipotent and -1 local monodromy;
  F. gonality thresholds from the affine monodromy gonality bound
     (sym5-griffiths-exceptional, Theorem gonality) with mu(G) >= 2/15 and the branch datum
     (l, l, l, 2).
Writes canonical JSON to stdout (sorted keys, no timestamps).
"""
import json
import sys
from fractions import Fraction
from itertools import permutations, product

import sympy as sp

t, x, y, z, s, X = sp.symbols("t x y z s X")


def check_singular_members():
    F = x**4 + y**4 + z**4 + (t - 2) * (x**2 * y**2 + x**2 * z**2 + y**2 * z**2)
    out = {}
    polys = []
    # chart z = 1, then chart z = 0, y = 1, then the point (1:0:0)
    for name, sub, vars_ in (("z=1", {z: 1}, (x, y)), ("z=0,y=1", {z: 0, y: 1}, (x,))):
        eqs = [sp.expand(e.subs(sub)) for e in (F, sp.diff(F, x), sp.diff(F, y), sp.diff(F, z))]
        G = sp.groebner(eqs, *vars_, t, order="lex")
        elim = [g for g in G.exprs if not (g.free_symbols & set(vars_))]
        p = sp.factor(elim[0]) if elim else sp.Integer(0)
        out[name] = str(p)
        polys.append(sp.Poly(elim[0], t) if elim else None)
    pt = [sp.expand(e.subs({x: 1, y: 0, z: 0})) for e in (F,)]
    out["(1:0:0) on curve"] = str(pt[0])
    roots = set()
    for P in polys:
        if P is not None:
            roots |= set(sp.roots(P, t).keys())
    out["finite singular t"] = sorted(str(r) for r in roots)
    # behaviour at t = infinity: leading form
    out["t=inf member"] = str(sp.factor(x**2 * y**2 + x**2 * z**2 + y**2 * z**2))
    return out


def weierstrass_invariants(a1, a2, a3, a4, a6):
    b2 = a1**2 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3**2 + 4 * a6
    b8 = a1**2 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3**2 - a4**2
    c4 = b2**2 - 24 * b4
    c6 = -(b2**3) + 36 * b2 * b4 - 216 * b6
    D = -(b2**2) * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6
    return sp.expand(c4), sp.expand(c6), sp.expand(D)


def kodaira(vc4, vc6, vD):
    if vD == 0:
        return "I0"
    if vc4 == 0:
        return "I%d" % vD
    if vc4 >= 2 and vc6 >= 3 and vD == 6:
        return "I0*"
    if vc4 >= 2 and vc6 == 3 and vD > 6:
        return "I%d*" % (vD - 6)
    table = {2: "II", 3: "III", 4: "IV", 8: "IV*", 9: "III*", 10: "II*"}
    return table.get(vD, "?")


def val(p, a):
    p = sp.Poly(p, t)
    if p.is_zero:
        return 10**9
    v = 0
    while p.eval(a) == 0:
        p = sp.Poly(sp.quo(p.as_expr(), t - a), t)
        v += 1
    return v


def check_kodaira():
    a, b = -(t - 4), (t - 1) * (t - 4)  # roots 0, a, b of x(x-a)(x-b) = x(x+t-4)(x-t^2+5t-4)
    cubic = sp.expand(x * (x - a) * (x - b))
    a2 = cubic.coeff(x, 2)
    a4 = cubic.coeff(x, 1)
    a6 = cubic.coeff(x, 0)
    c4, c6, D = weierstrass_invariants(0, a2, 0, a4, a6)
    N = 1  # deg a_i <= i*N with N = 1: deg a2 = 2, deg a4 = 3, deg a6 = 0
    assert sp.degree(a2, t) <= 2 * N and sp.degree(a4, t) <= 4 * N
    res = {"Delta": str(sp.factor(D)), "c4": str(sp.factor(c4)), "c6": str(sp.factor(c6))}
    fibres = {}
    for pt in (0, 1, 4):
        v = (val(c4, pt), val(c6, pt), val(D, pt))
        nonmin = v[0] >= 4 and v[1] >= 6 and v[2] >= 12
        fibres[str(pt)] = {"v(c4,c6,D)": list(v), "type": kodaira(*v), "nonminimal": nonmin}
    vinf = tuple(int(v) for v in (4 * N - sp.degree(c4, t), 6 * N - sp.degree(c6, t), 12 * N - sp.degree(D, t)))
    fibres["inf"] = {"v(c4,c6,D)": list(vinf), "type": kodaira(*vinf), "nonminimal": False}
    other = [str(r) for r in sp.roots(sp.Poly(D, t)).keys() if r not in (0, 1, 4)]
    res["fibres"] = fibres
    res["other bad fibres"] = other
    euler = {"I0*": 6, "II": 2, "III": 3, "IV": 4}
    tot = 0
    for f in fibres.values():
        ty = f["type"]
        if ty.startswith("I") and ty[-1] != "*" and ty != "I0":
            tot += int(ty[1:])
        elif ty.endswith("*") and ty != "I0*":
            tot += 6 + int(ty[1:-1])
        else:
            tot += euler.get(ty, 0)
    res["euler sum"] = tot
    res["j"] = str(sp.factor(c4**3 / D))
    return res, (c4, c6)


def quartic_jacobian(q):
    """Jacobian y^2 = x^3 - 27 I x - 27 J of w^2 = q(s) (Weil/Cremona invariants)."""
    P = sp.Poly(q, s)
    a, b, c, d, e = [P.coeff_monomial(s**k) for k in (4, 3, 2, 1, 0)]
    I = 12 * a * e - 3 * b * d + c**2
    J = 72 * a * c * e + 9 * b * c * d - 27 * a * d**2 - 27 * e * b**2 - 2 * c**3
    A, B = -27 * I, -27 * J
    return sp.expand(-48 * A), sp.expand(-864 * B)


def two_isogenous(r0, r1, r2):
    """Curves y^2 = (x-r0)(x-r1)(x-r2) / <(r0,0)>, for each choice of r0: Velu form."""
    # translate r0 to 0: y^2 = x(x-a)(x-b) = x(x^2 + A x + B), A = -(a+b), B = ab;
    # quotient: Y^2 = X(X^2 - 2A X + A^2 - 4B).
    a, b = r1 - r0, r2 - r0
    A, B = -(a + b), a * b
    return weierstrass_invariants(0, -2 * A, 0, A**2 - 4 * B, 0)


def is_square_in_Qt(expr):
    num, den = sp.fraction(sp.factor(sp.together(expr)))
    ok = True
    for part in (num, den):
        c, facs = sp.factor_list(sp.expand(part), t)
        if any(m % 2 for _, m in facs):
            ok = False
        if c < 0 or not sp.sqrt(sp.Rational(c)).is_rational:
            ok = False
    return ok


def check_quotient(Ec):
    # C_t / <x -> -x>: with X = x^2 the curve is X^2 + (t-2)(y^2+z^2) X + (y^4+z^4+(t-2)y^2z^2) = 0,
    # a double cover of P^1_(y:z) with discriminant D(y, z); affine coordinate s = y/z.
    Dq = sp.expand(((t - 2) * (s**2 + 1)) ** 2 - 4 * (s**4 + 1 + (t - 2) * s**2))
    c4q, c6q = quartic_jacobian(Dq)
    jq = sp.factor(sp.cancel(c4q**3 / (c4q**3 - c6q**2)))
    r = [sp.Integer(0), 4 - t, (t - 1) * (t - 4)]
    cands = {"E_t": (Ec[0], Ec[1])}
    for i in range(3):
        others = [r[k] for k in range(3) if k != i]
        c4i, c6i, _ = two_isogenous(r[i], others[0], others[1])
        cands["E_t/<(%s,0)>" % r[i]] = (c4i, c6i)
    matches = {}
    for name, (c4c, c6c) in cands.items():
        jc = sp.factor(sp.cancel(c4c**3 / (c4c**3 - c6c**2)))
        same_j = sp.simplify(jc - jq) == 0
        entry = {"same_j": bool(same_j)}
        if same_j:
            # same j (not 0, 1728): isomorphic over Q(t) iff (c6q c4c)/(c6c c4q) is a square
            ratio = sp.cancel((c6q * c4c) / (c6c * c4q))
            entry["twist ratio"] = str(sp.factor(ratio))
            entry["untwisted"] = is_square_in_Qt(ratio)
        matches[name] = entry
    return {"quotient quartic D(s)": str(sp.factor(Dq)), "j(quotient)": str(sp.factor(1728 * jq)), "comparison": matches}


def check_s4_characters():
    # S4 acting on W = std (x) sgn, realised as signed 3x3 permutation matrices of determinant ... ;
    # we use the action on H^0(Omega) through the matrices of permutations and sign changes
    # and take the character of std (x) sgn directly: chi_W(g) = sgn(g) * (fix(g) - 1).
    elems = list(permutations(range(4)))

    def sign(p):
        sg, seen = 1, set()
        for i in range(4):
            if i in seen:
                continue
            j, L = i, 0
            while j not in seen:
                seen.add(j)
                j = p[j]
                L += 1
            sg *= (-1) ** (L - 1)
        return sg

    def compose(p, q):
        return tuple(p[q[i]] for i in range(4))

    def chi(p):
        return sign(p) * (sum(1 for i in range(4) if p[i] == i) - 1)

    tot_l3 = tot_s21 = tot_W = 0
    for g in elems:
        g2 = compose(g, g)
        g3 = compose(g, g2)
        c1, c2, c3 = chi(g), chi(g2), chi(g3)
        sym3 = Fraction(c1**3 + 3 * c2 * c1 + 2 * c3, 6)
        alt3 = Fraction(c1**3 - 3 * c2 * c1 + 2 * c3, 6)
        s21 = Fraction(c1**3, 1) - sym3 - alt3
        s21 = s21 / 2
        tot_l3 += alt3
        tot_s21 += s21
        tot_W += c1
    n = len(elems)
    # the involution classes: trace -1 on W (Lemma 5.2 of Shnidman-Sweeting)
    inv_traces = sorted({chi(g) for g in elems if compose(g, g) == tuple(range(4)) and g != tuple(range(4))})
    return {
        "dim W^S4": str(Fraction(tot_W, n)),
        "dim (wedge^3 W)^S4": str(tot_l3 / n),
        "dim (S_(2,1) W)^S4": str(tot_s21 / n),
        "traces of involutions on W": inv_traces,
    }


def mat_pow_mod(M, e, l):
    n = len(M)
    R = [[int(i == j) for j in range(n)] for i in range(n)]
    B = [row[:] for row in M]
    while e:
        if e & 1:
            R = [[sum(R[i][k] * B[k][j] for k in range(n)) % l for j in range(n)] for i in range(n)]
        B = [[sum(B[i][k] * B[k][j] for k in range(n)) % l for j in range(n)] for i in range(n)]
        e >>= 1
    return R


def sym3_matrix(g, l):
    """Matrix of g in GL_2 on Sym^3, basis x^3, x^2 y, x y^2, y^3, acting by (x, y) -> (x, y) g."""
    (a, b), (c, d) = g
    X1, Y1 = sp.symbols("X1 Y1")
    xs = a * X1 + c * Y1
    ys = b * X1 + d * Y1
    basis = [X1**3, X1**2 * Y1, X1 * Y1**2, Y1**3]
    M = []
    for k in range(4):
        img = sp.Poly(sp.expand(xs ** (3 - k) * ys**k), X1, Y1)
        M.append([int(img.coeff_monomial(m)) % l for m in basis])
    return [list(r) for r in zip(*M)]


def affine_order(Mlin, l, v):
    """Order of u = (v, g) in V x| GL(V): u^n = (sum_{i<n} g^i v, g^n)."""
    n = len(Mlin)
    I = [[int(i == j) for j in range(n)] for i in range(n)]
    g = [row[:] for row in I]
    acc = [0] * n
    for k in range(1, 10 * l):
        acc = [(acc[i] + sum(g[i][j] * v[j] for j in range(n))) % l for i in range(n)]
        g = [[sum(g[i][m] * Mlin[m][j] for m in range(n)) % l for j in range(n)] for i in range(n)]
        if g == I and all(a == 0 for a in acc):
            return k
    return None


def check_local_orders(primes):
    out = {}
    for l in primes:
        U = sym3_matrix(((1, 2), (0, 1)), l)  # I_2 normal form
        M1 = sym3_matrix(((l - 1, 0), (0, l - 1)), l)  # -1 (I_0*)
        orders_u = set()
        orders_m = set()
        for v in ([1, 0, 0, 0], [0, 0, 0, 1], [1, 2, 3, 4], [0, 1, 0, 0]):
            orders_u.add(affine_order(U, l, [a % l for a in v]))
            orders_m.add(affine_order(M1, l, [a % l for a in v]))
        # Jordan structure of the unipotent: rank of (U - 1)^3 nonzero, (U - 1)^4 = 0
        n = 4
        N = [[(U[i][j] - int(i == j)) % l for j in range(n)] for i in range(n)]
        N3 = mat_pow_mod(N, 3, l)
        out[str(l)] = {
            "unipotent affine orders": sorted(orders_u),
            "(-1) affine orders": sorted(orders_m),
            "single Jordan block": any(any(e for e in row) for row in N3),
        }
    return out


def gonality_bound(l):
    V = l**4
    H = l * (l * l - 1)
    G = V * H
    muY = Fraction(3, 2) - Fraction(3, l)  # branch indices l, l, l, 2
    muG = Fraction(2, 15)
    M = min(1 + G * muY / 2, 4 + 2 * G * muG)
    # least d with (d |H|)^2 > M, capped by |V|
    d = 1
    while (d * H) ** 2 <= M and d < V:
        d += 1
    return d, M


def check_gonality(primes):
    table = {}
    for l in primes:
        d, M = gonality_bound(l)
        H = l * (l * l - 1)
        G = l**4 * H
        genus_closure = 1 + G * (Fraction(3, 2) - Fraction(3, l)) / 2
        table[str(l)] = {"gonality >=": d, "genus of Galois closure": str(genus_closure)}
    thresholds = {}
    for delta in (1, 2, 3, 4):
        # least prime l >= 5 from which the bound exceeds 2*delta (bound is monotone in l)
        least = next(int(l) for l in table if table[l]["gonality >="] > 2 * delta) if any(
            table[l]["gonality >="] > 2 * delta for l in table) else None
        thresholds[str(delta)] = least
    return {"per prime": table, "least prime with gonality > 2*delta": thresholds}


def main():
    primes = [p for p in range(5, 400) if sp.isprime(p)]
    kod, Ec = check_kodaira()
    out = {
        "schema": "c1388-ceresa-s4-v1",
        "A_singular_members": check_singular_members(),
        "B_kodaira_E_t": kod,
        "C_quotient_by_x_sign": check_quotient(Ec),
        "D_s4_characters": check_s4_characters(),
        "E_local_orders": check_local_orders([5, 7, 11, 13, 17, 19, 23]),
        "F_gonality": check_gonality(primes),
    }
    # monotonicity check of the gonality bound over the tested range
    vals = [out["F_gonality"]["per prime"][str(p)]["gonality >="] for p in primes]
    out["F_gonality"]["monotone on tested range"] = all(a <= b for a, b in zip(vals, vals[1:]))
    out["versions"] = {"sympy": sp.__version__, "python": sys.version.split()[0]}
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
