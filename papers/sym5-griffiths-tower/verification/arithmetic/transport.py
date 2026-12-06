#!/usr/bin/env python3
"""Sibling counts, transport factors and the depth-one field of the 3-isogeny tower.

Exact integer and rational arithmetic only. Sections of the certificate:
  siblings      roots of the forward cubics modulo 23 and point counts of the
                root model at every nonrational root, over F_529 = F_23[i]/(i^2+1);
  residue_13    Frobenius eigenvalues modulo 7 of the root model at residue 13;
  twist_signs   the square class of the transport product prod a(t_m) b(t_{m+1})
                at the returning parameters and at the siblings, depths 1 to 3,
                compared with the sign relating the Frobenius traces;
  incidence     the leading coefficient of Phi_s and its reductions at s = 3, -3;
  depth_one     g_w over Q, a root t_1 in Q(2^(1/3)), its residue at 23, and a
                square-class representative of Delta_1 with an explicit square root.
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path

P = 23


# --- F_529 = F_23[i]/(i^2+1), elements (a, b) = a + b i -----------------------
def red(x):
    return x % P


def add(a, b):
    return (red(a[0] + b[0]), red(a[1] + b[1]))


def mul(a, b):
    return (red(a[0] * b[0] - a[1] * b[1]), red(a[0] * b[1] + a[1] * b[0]))


def const(x):
    return (red(x), 0)


def power(a, n):
    result = (1, 0)
    while n:
        if n & 1:
            result = mul(result, a)
        a, n = mul(a, a), n >> 1
    return result


def inverse(a):
    assert a != (0, 0)
    return power(a, P * P - 2)


def chi529(a):
    if a == (0, 0):
        return 0
    return 1 if power(a, (P * P - 1) // 2) == (1, 0) else -1


def chi23(x):
    x %= P
    return 0 if x == 0 else (1 if pow(x, (P - 1) // 2, P) == 1 else -1)


def show(a):
    return str(a[0]) if a[1] == 0 else f"{a[0]}+{a[1]}i"


def horner(coefficients, x):
    value = (0, 0)
    for c in reversed(coefficients):
        value = add(mul(value, x), const(c))
    return value


def root_model(t):
    d = add(t, const(-5))
    a = mul(const(-27), mul(mul(d, d), mul(add(t, const(3)), add(t, const(27)))))
    b = mul(const(54), mul(power(d, 3), mul(add(t, const(27)), horner([-27, 18, 1], t))))
    return a, b


def a_factor(t):
    return mul(mul(add(t, const(-5)), add(t, const(3))), horner([-27, 18, 1], t))


def b_factor(t):
    return mul(mul(add(t, const(-5)), add(t, const(243))), horner([-19683, -486, 1], t))


ELEMENTS = [(x, y) for x in range(P) for y in range(P)]


def count_529(t):
    a, b = root_model(t)
    assert add(mul(const(4), power(a, 3)), mul(const(27), mul(b, b))) != (0, 0)
    return P * P + 1 + sum(chi529(add(add(power(x, 3), mul(a, x)), b)) for x in ELEMENTS)


def count_23(t):
    a, b = root_model(const(t))
    return P + 1 + sum(chi23(x ** 3 + a[0] * x + b[0]) for x in range(P))


def siblings():
    rows = {}
    for t in (9, 1, 13):
        tt = const(t)
        j3 = mul(mul(add(tt, const(27)), power(add(tt, const(3)), 3)), inverse(tt))
        fricke = mul(const(729), inverse(tt))
        roots = [x for x in ELEMENTS
                 if add(mul(add(x, const(27)), power(add(x, const(243)), 3)),
                        mul(const(-1), mul(j3, power(x, 3)))) == (0, 0)]
        assert len(roots) == 4 and fricke in roots
        forward = [x for x in roots if x != fricke]
        rational = [x for x in forward if x[1] == 0]
        conjugate = [x for x in forward if x[1] != 0]
        assert len(rational) == 1 and len(conjugate) == 2
        rows[str(t)] = dict(
            fricke=show(fricke), forward=show(rational[0]),
            siblings=[dict(t=show(z), points=count_529(z), trace=P * P + 1 - count_529(z))
                      for z in conjugate])
    return rows


def residue_13():
    trace = P + 1 - count_23(13)
    roots = sorted(x for x in range(7) if (x * x - trace * x + P) % 7 == 0)
    twist = pow(P, -2, 7)
    alpha, beta = roots
    sym5 = sorted(twist * pow(alpha, k, 7) * pow(beta, 5 - k, 7) % 7 for k in range(6))
    return dict(points=count_23(13), trace=trace, eigenvalues_R7=roots,
                eigenvalues_T_mod_7=sym5)


def twist_signs():
    """Square class of prod_{m<n} a(t_m) b(t_{m+1}) against the trace comparison."""
    path = [9, 1, 13, 9]
    sibling = {1: [(1, 7), (1, 16)], 2: [(9, 6), (9, 17)], 3: [(3, 7), (3, 16)]}
    trace_e = P + 1 - count_23(9)          # a_23(E') = a_23(E) = 3
    trace_e_529 = trace_e ** 2 - 2 * P     # over F_529
    rows, product = [], (1, 0)
    for n in (1, 2, 3):
        previous = product
        step = mul(a_factor(const(path[n - 1])), b_factor(const(path[n])))
        product = mul(product, step)
        assert product[1] == 0
        trace_r = P + 1 - count_23(path[n])
        returning = dict(depth=n, residue=path[n], legendre=chi23(product[0]),
                         trace_sign=trace_r * trace_e // 9)
        assert returning["legendre"] == returning["trace_sign"]
        side = []
        for z in sibling[n]:
            value = mul(previous, mul(a_factor(const(path[n - 1])), b_factor(z)))
            trace_z = P * P + 1 - count_529(z)
            entry = dict(t=show(z), character=chi529(value),
                         trace_sign=trace_z * trace_e_529 // (37 * 37))
            assert entry["character"] == entry["trace_sign"]
            side.append(entry)
        rows.append(dict(returning=returning, siblings=side))
    return rows


def incidence():
    """Leading coefficient of Phi_s equals theta(theta^3+3theta^2-27theta-54)/m^3."""
    def leading(theta):
        theta = Fraction(theta)
        m = theta ** 2 + 3 * theta + 9
        a, b = Fraction(-3) / m, (theta + 3) / m          # v-coefficients of A(v), B(v)
        p = theta * (a ** 3 + a * a * b - 2 * a * b * b - b ** 3) - 3 * a * b * (a + b)
        return -p, theta * (theta ** 3 + 3 * theta ** 2 - 27 * theta - 54) / m ** 3
    samples = [1, 2, 3, 5, 7, -4, Fraction(1, 2)]
    assert all(lhs == rhs for lhs, rhs in map(leading, samples))
    values = {}
    for s in (3, -3):
        theta = 6 * pow(s - 1, -1, P) % P
        m = (theta * theta + 3 * theta + 9) % P
        cubic = (theta ** 3 + 3 * theta ** 2 - 27 * theta - 54) % P
        values[str(s)] = dict(theta=theta, m=m, cubic_factor=cubic)
        assert theta and m and cubic
    return dict(formula="theta*(theta^3+3*theta^2-27*theta-54)/m^3",
                samples=len(samples), reductions_mod_23=values)


# --- Q(alpha), alpha^3 = 2 -------------------------------------------------------
def qmul(u, v):
    w = [Fraction(0)] * 5
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            w[i + j] += x * y
    return [w[0] + 2 * w[3], w[1] + 2 * w[4], w[2]]


def qadd(u, v):
    return [x + y for x, y in zip(u, v)]


def qconst(x):
    return [Fraction(x), Fraction(0), Fraction(0)]


def qpoly(coefficients, x):
    value = qconst(0)
    for c in reversed(coefficients):
        value = qadd(qmul(value, x), qconst(c))
    return value


def qnorm(u):
    x, y, z = u
    return x ** 3 + 2 * y ** 3 + 4 * z ** 3 - 6 * x * y * z


def depth_one():
    w = Fraction(-729, 11)
    j3 = (w + 27) * (w + 3) ** 3 / w
    assert j3 == Fraction(-199794688, 1331)
    # g_w = ((X+27)(X+243)^3 - J_3(w) X^3) / (X + 11), as ascending coefficients.
    numerator = [Fraction(27 * 243 ** 3), Fraction(243 ** 3 + 3 * 27 * 243 ** 2),
                 Fraction(3 * 243 ** 2 + 3 * 27 * 243), Fraction(729 + 27) - j3, Fraction(1)]
    root = 729 / w                          # the Fricke point -11
    quotient, carry = [], Fraction(0)
    for c in reversed(numerator):           # synthetic division by X - root
        carry = carry * root + c
        quotient.append(carry)
    remainder = quotient.pop()
    quotient.reverse()
    assert remainder == 0
    g = quotient
    assert g == [Fraction(3 ** 18, 11), Fraction(-3 ** 14 * 37, 121),
                 Fraction(3 ** 9 * 101 ** 2, 1331), Fraction(1)]
    t1 = [Fraction(-729 * c, 1331) for c in (91809, 72888, 57832)]
    assert qpoly(g, t1) == qconst(0)
    # The cube root of 2 in Z_23 is 16; t_1 then reduces to 1.
    assert pow(16, 3, P) == 2
    residue = sum(c.numerator * pow(c.denominator, -1, P) * pow(16, k, P)
                  for k, c in enumerate(t1)) % P
    assert residue == 1

    def a_q(t):
        return qmul(qmul(qadd(t, qconst(-5)), qadd(t, qconst(3))), qpoly([-27, 18, 1], t))

    def b_q(t):
        return qmul(qmul(qadd(t, qconst(-5)), qadd(t, qconst(243))), qpoly([-19683, -486, 1], t))

    delta = qmul(a_q(qconst(w)), b_q(t1))
    h = [Fraction(1291), Fraction(-796), Fraction(197)]
    s = [Fraction(-c, 214358881) for c in (251141593049031315456, 199331236144090487808,
                                          158209401984197018112)]
    assert qmul(h, qmul(s, s)) == delta
    assert qnorm(h) == 17 * 29 * 43 * 112657
    return dict(g_w_ascending=[str(c) for c in g],
                t1_times_minus_1331_over_729=[91809, 72888, 57832],
                t1_residue_at_cube_root_16=residue,
                delta1_square_class=[1291, -796, 197],
                norm_of_square_class=[17, 29, 43, 112657])


def certificate():
    return dict(siblings=siblings(), residue_13=residue_13(), twist_signs=twist_signs(),
                incidence=incidence(), depth_one=depth_one())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = json.dumps(certificate(), indent=1, sort_keys=True) + "\n"
    if args.check:
        if result != Path(__file__).with_suffix(".json").read_text():
            raise SystemExit("Transport certificate mismatch")
        print("Transport certificate verified")
    else:
        print(result, end="")
