#!/usr/bin/env python3
"""Generate the square mixed-sum graph-chart system as a polynomial DAG."""

import argparse
import json
from pathlib import Path

import sympy as sp


s = sp.Symbol("s")
K = sp.QQ.alg_field_from_poly(sp.Poly(s*s+11, s))
PERMUTATIONS = (
    (4, 3, 2, 1, 0, 5),
    (2, 4, 0, 3, 1, 5),
    (1, 3, 0, 4, 2, 5),
    (2, 0, 4, 1, 3, 5),
    tuple(range(6)),
)

# The PSL2 action uses the order infinity, 0, 1, 4, 2, 3.
MATRICES = (
    (1, 1, 3, 4),
    (1, 3, 1, 4),
    (0, 2, 2, 3),
    (2, 2, 2, 0),
    (1, 0, 0, 1),
)


def check_permutations():
    labels = (None, 0, 1, 4, 2, 3)
    for edge, ((a, b, c, d), permutation) in enumerate(zip(MATRICES, PERMUTATIONS, strict=True)):
        assert (a*d-b*c) % 5 == 1
        images = []
        for value in labels:
            top, bottom = (a, c) if value is None else ((a*value+b) % 5, (c*value+d) % 5)
            image = top * pow(bottom, -1, 5) % 5 if bottom else None
            images.append(labels.index(image))
        assert tuple(images) == permutation
        assert (permutation[4], permutation[5]) == (edge, 5)



class Circuit:
    def __init__(self):
        self.gates = []
        self.degrees = []
        self.index = {}
        self.factors = {}

    def gate(self, op, *args):
        key = (op, *args)
        if key in self.index:
            return self.index[key]
        gate = len(self.gates)
        self.index[key] = gate
        self.gates.append(key)
        if op == "input":
            degree = int(not args[0].startswith(("X", "Y")))
        elif op == "const":
            degree = 0
        elif op == "add":
            degree = max(self.degrees[i] for i in args)
        else:
            degree = sum(self.degrees[i] for i in args)
        self.degrees.append(degree)
        return gate

    def const(self, value):
        value = K.convert(value)
        a, b = (list(reversed(value.to_list())) + [0, 0])[:2]
        return self.gate("const", str(a), str(b))

    def scalar(self, value):
        return Rational(self, self.const(value), self.const(1))

    def variable(self, name):
        return Rational(self, self.gate("input", name), self.const(1))

    def multiply(self, first, second):
        if self.const(0) in (first, second):
            return self.const(0)
        if first == self.const(1):
            return second
        if second == self.const(1):
            return first
        return self.gate("mul", *sorted((first, second)))

    def add(self, first, second):
        if first == self.const(0):
            return second
        if second == self.const(0):
            return first
        return self.gate("add", *sorted((first, second)))

    def require(self, gate, reason):
        assert gate != self.const(0), reason
        if self.gates[gate][0] != "const":
            self.factors.setdefault(gate, []).append(reason)

    def product(self, factors):
        value = self.const(1)
        for factor in factors:
            value = self.multiply(value, factor)
        return value


class Rational:
    def __init__(self, circuit, num, den):
        self.circuit = circuit
        self.num = num
        self.den = circuit.const(1) if num == circuit.const(0) else den

    def coerce(self, value):
        return value if isinstance(value, Rational) else self.circuit.scalar(value)

    def __add__(self, value):
        rhs = self.coerce(value)
        c = self.circuit
        if self.den == rhs.den:
            return Rational(c, c.add(self.num, rhs.num), self.den)
        return Rational(
            c, c.add(c.multiply(self.num, rhs.den), c.multiply(rhs.num, self.den)),
            c.multiply(self.den, rhs.den),
        )

    __radd__ = __add__

    def __mul__(self, value):
        rhs = self.coerce(value)
        c = self.circuit
        return Rational(c, c.multiply(self.num, rhs.num), c.multiply(self.den, rhs.den))

    __rmul__ = __mul__

    def __neg__(self):
        return self * -1

    def __sub__(self, value):
        return self + -self.coerce(value)

    def __rsub__(self, value):
        return self.coerce(value) + -self

    def __pow__(self, power):
        assert power >= 0
        value = self.coerce(1)
        for _ in range(power):
            value *= self
        return value

    def divide(self, value, reason):
        rhs = self.coerce(value)
        c = self.circuit
        c.require(rhs.num, reason)
        return Rational(c, c.multiply(self.num, rhs.den), c.multiply(self.den, rhs.num))


def graph(circuit, label, t):
    A, B, C, D, E, F = [circuit.variable(f"{label}_{letter}") for letter in "ABCDEF"]
    first = (circuit.scalar(1), circuit.scalar(0), A, C, E)
    second = (circuit.scalar(0), circuit.scalar(1), B, D, F)
    equations = [cubic(first, t), *[cubic(tuple(x+j*y for x, y in zip(first, second, strict=True)), t)
                                   for j in (1, -1)], cubic(second, t)]
    f0, f1, fminus1, f3 = equations
    # Coefficient orders for a^3, a^2 b, a b^2 and b^3.
    inv2 = sp.Rational(1, 2)
    return (first, second), [f0, inv2*(f1-fminus1)-f3, inv2*(f1+fminus1)-f0, f3]


def cubic(row, t):
    a, b, x, y, w = row
    p = (a**3+a*a*b-2*a*b*b-b**3)*t-3*a*b*(a+b)
    ly, lw = a*t+b*(t+3), -a*(t+3)-3*b
    return p+(3*a-b*t)*x*x+ly*y*y+2*x*y*w*t+lw*w*w


def incidence_forms(row, t, permutation):
    a, b, x, y, w = row
    vector = (a+x, a-x, b+y, b-y, -a-b+w, -a-b-w)
    p = [vector[i] for i in permutation]
    half = sp.Rational(1, 2)
    a, b = (p[0]+p[1])*half, (p[2]+p[3])*half
    x, y, w = (p[0]-p[1])*half, (p[2]-p[3])*half, (p[4]-p[5])*half
    return a*t+b*(t+3), -a*(t+3)-3*b, x*t, y, w


def elliptic_edge(rows, t, marking, permutation, label):
    (v, w, q, y, h), (V, W, Q, Y, H) = [
        incidence_forms(row, t, permutation) for row in rows
    ]
    determinant = v*W-V*w
    def select(first, second):
        return (
            (first*W-second*w).divide(determinant, label+" incidence determinant"),
            (v*second-V*first).divide(determinant, label+" incidence determinant"),
        )

    a, b = select(q, Q)
    c, d = select(y, Y)
    e, f = select(h, H)
    inverse_a = a.coerce(1).divide(a, label+" conic leading factor")
    a_inv_squared = inverse_a**2
    trace = (1-2*a*b)*a_inv_squared
    norm = b*b*a_inv_squared
    a.circuit.require((1-4*a*b).num, label+" distinct conic points")
    m, n = e+a*d+c*(inverse_a-b), f+b*d-c*b*b*inverse_a
    a.circuit.require((m*m*norm+m*n*trace+n*n).num, label+" nonzero residual ordinates")

    size = t*t+3*t+9
    alpha = t*(t+6)*(t*t-3*t-9)/size**3
    beta = ((t*t-3*t-9)*(2*t**4-6*t**3-54*t*t-54*t-81)/(t*t*size**3))
    scale = K.convert(18)*(marking**2+3)/(marking-1)
    x_mul, x_shift, y_mul = alpha*scale**2, beta*scale**2/3, alpha*scale**3
    slope = m*(y_mul/x_mul)
    out_x = slope*slope-a.coerce(2*x_shift)-trace*x_mul
    out_y = slope*(a.coerce(x_shift)-out_x)-n*y_mul
    return out_x, out_y


def transport(point, marking, reciprocal, label):
    x, y = point
    if reciprocal:
        c = K.convert(sp.Rational(-21, 11))
        x, y = x*(c**-2), y*(c**-3)
    else:
        z = marking**2
        d = z-5
        kernel_x = 3*d*(z+27)
        linear = -27*d*d*(z+3)*(z+27)
        constant = 54*d**3*(z+27)*(z*z+18*z-27)
        v, u = 2*(3*kernel_x**2+linear), 4*(kernel_x**3+linear*kernel_x+constant)
        inv = x.coerce(1).divide(x-kernel_x, label+" Velu displacement")
        x, y = x+inv*v+inv**2*u, y*(1-inv**2*v-inv**3*(2*u))
    return (x+192)*sp.Rational(1, 576), y*sp.Rational(1, 13824)


def add(left, right, label):
    x, y = left
    X, Y = (x.coerce(item) for item in right)
    slope = (Y-y).divide(X-x, label+" addition displacement")
    out_x = slope**2+1-x-X
    return out_x, slope*(x-out_x)-y


def build(control=False):
    c = Circuit()
    raw_stars, equations = [], []
    first = ("z", K.unit, False)
    second = ("z2", K.unit, False) if control else ("w", K.convert(27)/K.unit, True)
    for label, marking, reciprocal in (first, second):
        t = K.convert(6)/(marking-1)
        rows, cubic_eqs = graph(c, label, t)
        equations.extend(eq.num for eq in cubic_eqs)
        raw = []
        for i, permutation in enumerate(PERMUTATIONS):
            edge = elliptic_edge(rows, t, marking, permutation, f"{label}{i}")
            raw.append(transport(edge, marking, reciprocal, f"{label}{i}"))
        raw_stars.append(raw)

    negated_base = [(8, -11)]*2 + [(sp.Rational(21, 4), sp.Rational(-11, 8))]*2
    targets = []
    for i, (left, right) in enumerate(zip(*raw_stars, strict=True)):
        if control:
            right = (right[0], -right[1])
        point = add(left, right, f"raw{i}")
        if i < 4:
            if not control:
                point = add(point, negated_base[i], f"base{i}")
            x, y = point
            observed_x, observed_y = c.variable(f"X{i}"), c.variable(f"Y{i}")
            equations.append((x-observed_x).num)
            c.require((y+observed_y).num, f"based{i} branch numerator")
        for axis, coordinate in zip("xy", point, strict=True):
            c.require(coordinate.den, f"based{i} final {axis} denominator")
        targets.append(point)

    H = c.product(c.factors)
    inverse = c.variable("U")
    equations.append((inverse*Rational(c, H, c.const(1))-1).num)
    lifts = []
    for coordinate in targets[4]:
        complement = c.product(factor for factor in c.factors if factor != coordinate.den)
        lifts.append(c.multiply(c.multiply(coordinate.num, inverse.num), complement))
    return {
        "field": "Q(s), s^2=-11",
        "coefficient_curve": "Y_i^2=X_i^3-X_i^2-77 X_i+289 for i=0..3",
        "gates": c.gates,
        "variables": [f"{label}_{letter}" for label in (first[0], second[0]) for letter in "ABCDEF"]+["U"],
        "coefficient_inputs": [f"{axis}{i}" for i in range(4) for axis in "XY"],
        "equations": equations,
        "nonzero_factors": c.factors,
        "H": H,
        "point_fractions": [[[coord.num, coord.den] for coord in point] for point in targets],
        "fifth_point_lifts": lifts,
        "degree_upper_bounds": {
            "equations": [c.degrees[i] for i in equations],
            "fifth_point_lifts": [c.degrees[i] for i in lifts],
        },
    }


def evaluate(gates, assignments):
    values = []
    for operation, first, *rest in gates:
        if operation == "const":
            value = K.convert(sp.Rational(first))+K.unit*sp.Rational(rest[0])
        elif operation == "input":
            value = K.convert(assignments[first])
        elif operation == "add":
            value = values[first]+values[rest[0]]
        else:
            assert operation == "mul"
            value = values[first]*values[rest[0]]
        values.append(value)
    return values


def check_exact_edge_charts():
    # The two exact universal lines from base.md expressed as a,b graph rows.
    graph_rows = ((1, 0, 1, 0, 1), (0, 1, 2, 1, 1)), (
        (1, 0, -1, 0, -1), (0, 1, 0, -1, 1))
    for marking in (K.unit, K.convert(27)/K.unit):
        z = marking**2
        expected = (
            (3*(z*z+22*z+96*marking+153), -108*(z*z+8*z*marking+30*z+88*marking+81)),
            (3*(z+3)*(z+19), 108*(z*z+22*z-7)),
        )
        t = K.convert(6)/(marking-1)
        c = Circuit()
        for rows, target in zip(graph_rows, expected, strict=True):
            point = elliptic_edge(
                tuple(tuple(map(c.scalar, row)) for row in rows),
                t, marking, PERMUTATIONS[4], "base cross-check",
            )
            values = evaluate(c.gates, {})
            assert all(values[factor] for factor in c.factors)
            actual = tuple(values[coordinate.num]/values[coordinate.den] for coordinate in point)
            assert actual == target, (actual, target)



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="emit the same-marking difference control")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    check_permutations()
    check_exact_edge_charts()
    chart = build(control=args.control)
    assert len(chart["equations"]) == len(chart["variables"]) == 13
    payload = json.dumps(chart, separators=(",", ":")) + "\n"
    if args.check:
        output = "chart-control.json" if args.control else "chart-circuit.json"
        assert payload == Path(__file__).with_name(output).read_text()
    else:
        print(payload, end="")


if __name__ == "__main__":
    main()
