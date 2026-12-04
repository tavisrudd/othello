#!/usr/bin/env python3
"""Replay the exact values of the raw star at the chosen base line."""

import argparse
import json
from pathlib import Path

import sympy as sp


T, N, V, S = sp.symbols("t n v s")
FUNCTION_FIELD = sp.QQ.frac_field(T)
MARKING_FIELD = sp.QQ.alg_field_from_poly(sp.Poly(S**2 + 11, S))
LABELS = (None, 0, 1, 4, 2, 3)
BASE_EDGES = ((2, 3), (4, 5))
EDGE_TRANSPORTS = ((1, 1, 3, 4), (0, 2, 2, 3))


def cubic_constant(a, b):
    return T * (a**3 + a*a*b - 2*a*b*b - b**3) - 3*a*b*(a+b)


def chart(matrix):
    """Use n and 1 as the coefficients of the two transported edge vectors."""
    a, b, c, d = matrix
    assert (a*d-b*c) % 5 == 1
    permutation = []
    for q in LABELS:
        numerator, denominator = (a, c) if q is None else ((a*q+b) % 5, (c*q+d) % 5)
        image = None if not denominator else numerator * pow(denominator, -1, 5) % 5
        permutation.append(LABELS.index(image))
    assert permutation[5] == 5
    inverse_edges = [tuple(permutation.index(i) for i in edge) for edge in BASE_EDGES]
    vector = [
        sum(coefficient * (int(i == plus) - int(i == minus))
            for coefficient, (plus, minus) in zip((N, 1), inverse_edges, strict=True))
        for i in range(6)
    ]
    a, b = vector[0] + vector[1], vector[2] + vector[3]
    x, y, w = vector[0] - vector[1], vector[2] - vector[3], vector[4] - vector[5]
    return a, b, x, y, w


def root_coefficients(parameter):
    z = parameter**2
    d = z-5
    return -27*d*d*(z+3)*(z+27), 54*d**3*(z+27)*(z*z+18*z-27)


def closure(point, linear, constant, shift=0):
    x, y = point
    return y*y - (x**3 + shift*x*x + linear*x + constant)


def raw_sum(coordinates):
    a, b, x, y, w = coordinates
    lw = -(T+3)*a - 3*b
    ly = T*a + (T+3)*b
    cubic = cubic_constant(a, b) + (3*a-T*b)*x*x + ly*y*y + 2*T*x*y*w + lw*w*w
    assert sp.expand(cubic) == 0
    def polynomial(expression):
        return sp.Poly(expression, N, domain=FUNCTION_FIELD)

    q = polynomial(ly*lw-(T*x)**2)
    lw_inverse = sp.invert(polynomial(lw), q)
    u = (polynomial(T*x)*lw_inverse) % q
    r = ((polynomial(w) + u*polynomial(y))*lw_inverse) % q

    norm = T*T+3*T+9
    conic_a, conic_b = (-3*V-T-3)/norm, ((T+3)*V+T)/norm
    f = sp.Poly(sp.cancel(
        -cubic_constant(conic_a, conic_b) - (3*conic_a-T*conic_b)*V/T**2
    ), V)
    alpha, beta, _, _ = f.all_coeffs()
    xx, yy = (alpha*u**2+beta/3) % q, (alpha*r) % q
    assert xx.degree() == yy.degree() == 1
    slope = sp.cancel(yy.nth(1)/xx.nth(1))
    sum_x = sp.cancel(slope**2 - 2*xx.nth(0) + xx.nth(1)*q.nth(1)/q.nth(2))
    sum_y = sp.cancel(slope*(xx.nth(0)-sum_x)-yy.nth(0))

    marked_t = 6/(S-1)
    k = 18*(S*S+3)/(S-1)
    raw = tuple(sp.factor(value.subs(T, marked_t)*k**degree)
                for value, degree in ((sum_x, 2), (sum_y, 3)))

    # Independently check the incidence endpoints and the computed sum on R.
    r_a, r_b = root_coefficients((T+6)/T)
    root_scale = 18*(((T+6)/T)**2+3)/(((T+6)/T)-1)
    assert (yy**2*root_scale**6 - (xx**3*root_scale**6
            + xx*r_a*root_scale**2 + r_b)) % q == 0
    assert sp.expand(closure(raw, *root_coefficients(S))) == 0

    required = {
        "leading coefficient of q": q.LC(),
        "discriminant of q": q.discriminant(),
        "norm of Lw": q.resultant(polynomial(lw)),
        "norm of the r numerator": q.resultant(polynomial(w*lw+T*x*y)),
        "linear coefficient of the chord x": xx.nth(1),
        "normalization m": norm,
        "root scale k": root_scale,
    }
    return raw, {key: sp.factor(value) for key, value in required.items()}


def transport(point, marking, reciprocal):
    x, y = point
    if reciprocal:
        c = MARKING_FIELD.convert(sp.Rational(-21, 11))
        x, y = x/c**2, y/c**3
    else:
        z = marking**2
        linear, constant = root_coefficients(marking)
        kernel_x = 3*(z-5)*(z+27)
        kernel_y_squared = kernel_x**3 + linear*kernel_x + constant
        displacement = x-kernel_x
        assert displacement
        v, u = 2*(3*kernel_x**2+linear), 4*kernel_y_squared
        x, y = x+v/displacement+u/displacement**2, y*(1-v/displacement**2-2*u/displacement**3)
    return (x+192)/576, y/13824


def add(left, right):
    x, y = left
    other_x, other_y = right
    assert x != other_x
    slope = (other_y-y)/(other_x-x)
    out_x = slope**2+1-x-other_x
    return out_x, slope*(x-out_x)-y


def coordinates(point):
    result = []
    for entry in point:
        rational, *linear = (list(reversed(entry.to_list())) or [0])
        result.append([str(rational), str(linear[0] if linear else 0)])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    records = [raw_sum(chart(matrix)) for matrix in EDGE_TRANSPORTS]
    result = {}
    target_points = []
    for label, marking, reciprocal in (
        ("z", MARKING_FIELD.unit, False),
        ("w", MARKING_FIELD.convert(27)/MARKING_FIELD.unit, True),
    ):
        assert marking != 1
        t_value = MARKING_FIELD.convert(6)/(marking-1)
        raw_points = []
        transported_points = []
        for raw, required in records:
            for value in required.values():
                numerator, denominator = sp.fraction(value)
                assert polynomial_at(numerator, T, t_value)
                assert polynomial_at(denominator, T, t_value)
            point = tuple(polynomial_at(value, S, marking) for value in raw)
            assert not closure(point, *root_coefficients(marking))
            mapped = transport(point, marking, reciprocal)
            assert not closure(mapped, -77, 289, shift=-1)
            raw_points.append(point)
            transported_points.append(mapped)
        target_points.append(transported_points)
        result[label] = {
            "raw_A_B": [coordinates(point) for point in raw_points],
            "transported_A_B": [coordinates(point) for point in transported_points],
        }

    sums = [add(left, right) for left, right in zip(*target_points, strict=True)]
    assert all(not closure(point, -77, 289, shift=-1) for point in sums)
    assert sums == [
        tuple(map(MARKING_FIELD.convert, point))
        for point in ((8, 11), (sp.Rational(21, 4), sp.Rational(11, 8)))
    ]
    result["mixed_sum_A_B"] = [coordinates(point) for point in sums]
    result["raw_A_B_symbolic"] = [[str(value) for value in raw] for raw, _ in records]
    result["nonzero_chart_factors"] = [
        {key: str(value) for key, value in required.items()} for _, required in records
    ]

    encoded = json.dumps(result, indent=2) + "\n"
    if args.check:
        assert encoded == Path(__file__).with_name("base-output.json").read_text()
    else:
        print(encoded, end="")


def polynomial_at(expression, variable, value):
    result = MARKING_FIELD.zero
    for coefficient in sp.Poly(expression, variable, domain=sp.QQ).all_coeffs():
        result = result*value + MARKING_FIELD.convert(coefficient)
    return result


if __name__ == "__main__":
    main()
