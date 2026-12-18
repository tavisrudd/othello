"""Finite facts behind the propagation of the certificate (47, 40) from the lift
t0 = -1323 and the families j = 1728 - d v^2.

Run with no argument to print canonical JSON to stdout, or with --check to compare
a fresh computation with propagation47.json byte for byte. Standard library only.

Conventions are those of conjugate-47/arith47.py: the root model R_t is
y^2 = x^3 + A x + B with A = -27 d^2 (t+3)(t+27), B = 54 d^3 (t+27)(t^2+18t-27),
d = t - 5; J_3(t) = (t+27)(t+3)^3/t, J_1(t) = (t+27)(t+243)^3/t^3,
Q_J(X) = (X+27)(X+243)^3 - J X^3, delta(x) = -2(x-5)(x^2-486x-19683)/(x+243).
Traces are a = q + 1 - #points. F_{q^2} = F_q[i]/(i^2+1) for q = 3 mod 4.

Certifies: the polynomial identities (as identities of integer polynomials), the
exact rational values attached to t0 = -1323 with their factorizations, the residues
at 47, 23 and 53 listed in the output, the members of j = 1728 - 3v^2 among the
thirteen rational CM j-invariants, and, for every unit d modulo 23, 47 and 53,
that 1728 - d v^2 = J_3(w) has a simple root modulo p exactly under the stated
Legendre condition. Does not certify anything about Chebotarev classes, the field
cut out by the reduced cycle class, or condition (4) at any prime other than 47.
"""
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


# ------------------------------------------------------------ integer polynomials
def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def padd(a, b):
    n = max(len(a), len(b))
    return [x + y for x, y in zip(a + [0] * (n - len(a)), b + [0] * (n - len(b)))]


def pscale(a, c):
    return [c * x for x in a]


def ppow(a, e):
    out = [1]
    for _ in range(e):
        out = pmul(out, a)
    return out


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def identities():
    # t (J_3(t) - 1728) = (t+27)(t+3)^3 - 1728 t  and  (t^2+18t-27)^2
    lhs3 = padd(pmul([27, 1], ppow([3, 1], 3)), [0, -1728])
    rhs3 = ppow([-27, 18, 1], 2)
    # y^3 (J_1(y) - 1728) = (y+27)(y+243)^3 - 1728 y^3  and  (y^2-486y-19683)^2
    lhs1 = padd(pmul([27, 1], ppow([243, 1], 3)), [0, 0, 0, -1728])
    rhs1 = ppow([-19683, -486, 1], 2)
    # At t = -3c^2:  (1728 - J_3(t))/3 = ((t^2+18t-27)/(3c))^2, i.e.
    # -(t^2+18t-27)^2 * 9c^2 = 3t (t^2+18t-27)^2, as polynomials in c.
    tc = [0, 0, -3]
    g = padd(padd(pmul(tc, tc), pscale(tc, 18)), [-27])
    lhs_v = pscale(pmul(pmul(g, g), [0, 0, 1]), -9)
    rhs_v = pscale(pmul(tc, pmul(g, g)), 3)
    return {
        "J1_minus_1728_equals_square_over_y3": trim(lhs1) == trim(rhs1),
        "J3_minus_1728_equals_square_over_t": trim(lhs3) == trim(rhs3),
        "t_minus3c2_gives_1728_minus_3v2": trim(lhs_v) == trim(rhs_v),
    }


# ------------------------------------------------------------------ exact values
def J3(t):
    return (t + 27) * (t + 3) ** 3 / t


def J1(t):
    return (t + 27) * (t + 243) ** 3 / t ** 3


def factor(n):
    n = abs(n)
    out = []
    d = 2
    while d * d <= n:
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        if e:
            out.append([d, e])
        d += 1 if d == 2 else 2
    if n > 1:
        out.append([n, 1])
    return out


def frac(x):
    return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator)


def exact_values():
    c = Fraction(21)
    t0 = -3 * c * c
    v0 = (t0 * t0 + 18 * t0 - 27) / (3 * c)
    j0 = J3(t0)
    J = J1(t0)
    J15 = J1(Fraction(5))
    disc = -(2 ** 8) * 3 ** 12 * (t0 - 5) ** 6 * t0 * (t0 + 27) ** 2
    return {
        "J1_5": frac(J15),
        "J_equals_J1_t0": frac(J),
        "J_factor_den": factor(J.denominator),
        "J_factor_num": factor(J.numerator),
        "J_minus_J1_5_factor_num": factor((J - J15).numerator),
        "c": frac(c),
        "j0_equals_1728_minus_3_v0_squared": j0 == 1728 - 3 * v0 * v0,
        "j0_equals_J3_t0": frac(j0),
        "j0_factor_den": factor(j0.denominator),
        "j0_factor_num": factor(j0.numerator),
        "model_discriminant_factor": factor(int(disc)),
        "model_discriminant_sign": -1 if disc < 0 else 1,
        "t0": frac(t0),
        "t0_factor": factor(int(t0)),
        "t0_minus_5_factor": factor(int(t0 - 5)),
        "t0_mod_47": int(t0 % 47),
        "t0_plus_27_factor": factor(int(t0 + 27)),
        "t0_plus_3_factor": factor(int(t0 + 3)),
        "v0": frac(v0),
    }


# ----------------------------------------------------------------- finite fields
def legendre(a, q):
    a %= q
    if a == 0:
        return 0
    return 1 if pow(a, (q - 1) // 2, q) == 1 else -1


def inv(a, q):
    return pow(a % q, q - 2, q)


def model(t, q):
    d = (t - 5) % q
    return ((-27 * d * d * (t + 3) * (t + 27)) % q,
            (54 * d ** 3 * (t + 27) * (t * t + 18 * t - 27)) % q)


def trace(t, q):
    A, B = model(t, q)
    return -sum(legendre(x ** 3 + A * x + B, q) for x in range(q))


def cubic_roots(t, q):
    A, B = model(t, q)
    return sum(1 for x in range(q) if (x ** 3 + A * x + B) % q == 0)


def j3(x, q):
    return (x + 27) * pow(x + 3, 3, q) * inv(x, q) % q


def j1(x, q):
    return (x + 27) * pow(x + 243, 3, q) * inv(pow(x, 3, q), q) % q


def j1_5(q):
    return 2 ** 14 * 31 ** 3 * inv(125, q) % q


def qroots(J, q):
    return [x for x in range(q) if ((x + 27) * pow(x + 243, 3, q) - J * pow(x, 3, q)) % q == 0]


def delta(x, q):
    return (-2 * (x - 5) * (x * x - 486 * x - 19683) * inv(x + 243, q)) % q


def fmul(a, b, q):
    return ((a[0] * b[0] - a[1] * b[1]) % q, (a[0] * b[1] + a[1] * b[0]) % q)


def fadd(a, b, q):
    return ((a[0] + b[0]) % q, (a[1] + b[1]) % q)


def sibling(J, roots, q):
    """One root, in F_q[i], of Q_J / prod (X - r) over the two roots r in F_q."""
    poly = [x % q for x in padd(pmul([27, 1], ppow([243, 1], 3)), [0, 0, 0, -J])]
    for r in roots:
        n = len(poly) - 1
        out = [0] * n
        acc = 0
        for k in range(n, 0, -1):
            acc = (acc * r + poly[k]) % q
            out[k - 1] = acc
        assert (acc * r + poly[0]) % q == 0
        poly = out
    gamma, beta = poly[0], poly[1]
    disc = (beta * beta - 4 * gamma) % q
    assert legendre(disc, q) == -1
    root = next(x for x in range(q) if x * x % q == (-disc) % q)
    half = inv(2, q)
    return ((-beta) * half % q, root * half % q)


def trace_q2(s, q):
    """a_{q^2}(R_s) for s in F_q[i], by counting points over F_q[i]."""
    def k(n):
        return (n % q, 0)
    d = fadd(s, k(-5), q)
    d2 = fmul(d, d, q)
    A = fmul(fmul(fmul(k(-27), d2, q), fadd(s, k(3), q), q), fadd(s, k(27), q), q)
    quad = fadd(fadd(fmul(s, s, q), fmul(k(18), s, q), q), k(-27), q)
    B = fmul(fmul(fmul(k(54), fmul(d2, d, q), q), fadd(s, k(27), q), q), quad, q)
    total = 0
    for x0 in range(q):
        for x1 in range(q):
            x = (x0, x1)
            val = fadd(fadd(fmul(fmul(x, x, q), x, q), fmul(A, x, q), q), B, q)
            total += legendre(val[0] * val[0] + val[1] * val[1], q)
    return -total


def at_47():
    q, w = 47, 40
    a = trace(w, q)
    J = j1(w, q)
    roots = sorted(qroots(J, q))
    y0 = 729 * inv(23, q) % q
    s = sibling(J, roots, q)
    v0 = 191832 * inv(7, q) % q
    leg1 = legendre(5 * J * (J - j1_5(q)), q)
    leg2 = legendre(delta(w, q) * delta(y0, q), q)
    return {
        "1728_mod_47": 1728 % q,
        "40_is_square": legendre(40, q) == 1,
        "J1_40": J,
        "J1_5": j1_5(q),
        "J3_40": j3(w, q),
        "QJ_roots": roots,
        "a_q2_sibling": trace_q2(s, q),
        "a_squared_minus_2p": a * a - 2 * q,
        "minus3_is_square": legendre(-3, q) == 1,
        "p_mod_4": q % 4,
        "roots_of_cubic_of_R40": cubic_roots(w, q),
        "sibling_sign_factors": [leg1, leg2],
        "trace_R40": a,
        "v0_mod_47": v0,
        "v_with_1728_minus_3v2_equal_J3_40": sorted(
            v for v in range(q) if (1728 - 3 * v * v - j3(w, q)) % q == 0),
        "y0_residue_729_over_23": y0,
    }


def at_23():
    q, w = 23, 9
    return {
        "J1_9": j1(w, q),
        "J1_5": j1_5(q),
        "J3_9": j3(w, q),
        "p_mod_4": q % 4,
        "trace_R9": trace(w, q),
    }


def at_53():
    q, w = 53, 2
    a = trace(w, q)
    return {
        "J1_2": j1(w, q),
        "J1_5": j1_5(q),
        "J3_2": j3(w, q),
        "a_squared_minus_4p_mod_7": (a * a - 4 * q) % 7,
        "p_mod_4": q % 4,
        "trace_R2": a,
    }


def residue_criteria():
    """For (p, w) = (23, 9), (47, 40), (53, 2) and every unit d mod p: 1728 - d v^2 = J_3(w)
    has a simple root in F_p exactly when (-d/p) = +1 (p = 23), -1 (p = 47, 53)."""
    out = {}
    for q, w, sign in ((23, 9, 1), (47, 40, -1), (53, 2, -1)):
        target = j3(w, q)
        agree = True
        good = []
        for d in range(1, q):
            simple = any((1728 - d * v * v - target) % q == 0 and (2 * d * v) % q != 0
                         for v in range(q))
            agree &= simple == (legendre(-d, q) == sign)
            if simple:
                good.append(d)
        out[str(q)] = {
            "1728_minus_J3_w": (1728 - target) % q,
            "criterion_agrees_for_every_unit_d": agree,
            "d_with_simple_root": good,
            "legendre_of_1728_minus_J3_w": legendre(1728 - target, q),
        }
    return out


def cm_members():
    cm = [0, 1728, -3375, 8000, -32768, 54000, 287496, -884736, -12288000,
          16581375, -884736000, -147197952000, -262537412640768000]
    out = []
    for j in cm:
        r = Fraction(1728 - j, 3)
        if r >= 0 and r.denominator == 1 and isqrt(r.numerator) ** 2 == r.numerator:
            out.append({"j": j, "v": isqrt(r.numerator)})
    return out


def e0_discriminant():
    # E_0 = 176c2: y^2 = x^3 - x^2 - 77x + 289; discriminant of the cubic.
    b, c, d = -1, -77, 289
    disc = 18 * b * c * d - 4 * b ** 3 * d + b * b * c * c - 4 * c ** 3 - 27 * d * d
    core = -1 if disc < 0 else 1
    for prime, e in factor(disc):
        core *= prime ** (e % 2)
    return {"cubic_discriminant": disc, "squarefree_part": core}


def compute():
    return {
        "at_23": at_23(),
        "at_47": at_47(),
        "at_53": at_53(),
        "cm_members_of_j_1728_minus_3v2": cm_members(),
        "e0_two_division_field": e0_discriminant(),
        "exact": exact_values(),
        "identities": identities(),
        "residue_criteria": residue_criteria(),
        "schema": "sym5-griffiths-density/propagation47/v1",
    }


def render():
    return json.dumps(compute(), sort_keys=True, indent=1) + "\n"


if __name__ == "__main__":
    text = render()
    if sys.argv[1:] == ["--check"]:
        if (HERE / "propagation47.json").read_text() != text:
            raise SystemExit("propagation47.json differs from a fresh computation")
        print("propagation47.json OK")
    elif sys.argv[1:]:
        raise SystemExit("usage: propagation47.py [--check]")
    else:
        sys.stdout.write(text)
