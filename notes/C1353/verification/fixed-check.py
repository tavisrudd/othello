"""Independent F181 fixed-plane and Kummer replay.

Generate: python3 -B notes/C1353/verification/fixed-check.py --write
Check:    python3 -B notes/C1353/verification/fixed-check.py --check
Only fixed-check.json is written in generation mode. Native fixed.rs and
its Evolve holdout precede this independent standard-library calculation.
"""

from collections import Counter
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
import ast
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
P = 181
MARKING_SOURCE = (
    ROOT.parent.parent.parent
    / "papers/sym5-fano-heights/verification/stage4-marking/marking.rs"
)


def inverse(a):
    assert a % P
    return pow(a % P, -1, P)


def divide(a, b):
    return a * inverse(b) % P


def row_reduce(rows):
    rows = [[x % P for x in row] for row in rows]
    pivot = 0
    for col in range(len(rows[0])):
        selected = next((i for i in range(pivot, len(rows)) if rows[i][col]), None)
        if selected is None:
            continue
        rows[pivot], rows[selected] = rows[selected], rows[pivot]
        factor = inverse(rows[pivot][col])
        rows[pivot] = [factor * x % P for x in rows[pivot]]
        for i in range(len(rows)):
            if i == pivot:
                continue
            factor = rows[i][col]
            if factor:
                rows[i] = [
                    (x - factor * y) % P
                    for x, y in zip(rows[i], rows[pivot], strict=True)
                ]
        pivot += 1
        if pivot == len(rows):
            break
    return rows[:pivot]


def cubic_terms(t):
    return {
        (3, 0, 0, 0, 0): t,
        (2, 1, 0, 0, 0): t - 3,
        (1, 2, 0, 0, 0): -2 * t - 3,
        (0, 3, 0, 0, 0): -t,
        (1, 0, 2, 0, 0): 3,
        (0, 1, 2, 0, 0): -t,
        (1, 0, 0, 2, 0): t,
        (0, 1, 0, 2, 0): t + 3,
        (0, 0, 1, 1, 1): 2 * t,
        (1, 0, 0, 0, 2): -t - 3,
        (0, 1, 0, 0, 2): -3,
    }


def cubic(t, point):
    total = 0
    for powers, coefficient in cubic_terms(t).items():
        value = coefficient
        for x, power in zip(point, powers, strict=True):
            value *= pow(x, power, P)
        total += value
    return total % P


def monomials(degree):
    return [
        tuple(indices.count(i) for i in range(5))
        for indices in combinations_with_replacement(range(5), degree)
    ]


def smooth_rank(t):
    columns = monomials(6)
    positions = {powers: i for i, powers in enumerate(columns)}
    rows = []
    for variable in range(5):
        for multiplier in monomials(4):
            row = [0] * len(columns)
            for powers, coefficient in cubic_terms(t).items():
                if powers[variable]:
                    degree = tuple(
                        a + b - int(i == variable)
                        for i, (a, b) in enumerate(zip(powers, multiplier, strict=True))
                    )
                    row[positions[degree]] = (
                        row[positions[degree]] + powers[variable] * coefficient
                    ) % P
            rows.append(row)
    assert len(rows) == 350 and len(columns) == 210
    return len(row_reduce(rows))


def from_coordinates(row):
    x0, x1, x2, x3, x4, x5 = row
    return [
        divide(x0 + x1, 2),
        divide(x2 + x3, 2),
        divide(x0 - x1, 2),
        divide(x2 - x3, 2),
        divide(x4 - x5, 2),
    ]


def multiply_polynomials(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] = (result[i + j] + x * y) % P
    return result


def interpolate(values):
    """Lagrange interpolation, independently of the native augmented row reduction."""
    result = [0] * len(values)
    for i, value in enumerate(values):
        basis, denominator = [1], 1
        for j in range(len(values)):
            if j != i:
                basis = multiply_polynomials(basis, [-j % P, 1])
                denominator = denominator * (i - j) % P
        for k, coefficient in enumerate(basis):
            result[k] = (result[k] + divide(value * coefficient, denominator)) % P
    return result


class Curve:
    def __init__(self, a2, a4, a6):
        self.a2, self.a4, self.a6 = [x % P for x in (a2, a4, a6)]

    def on(self, point):
        if point is None:
            return True
        x, y = point
        return (y * y - x**3 - self.a2 * x * x - self.a4 * x - self.a6) % P == 0

    def add(self, left, right):
        assert self.on(left) and self.on(right)
        if left is None:
            return right
        if right is None:
            return left
        x, y = left
        xx, yy = right
        if x == xx and (y + yy) % P == 0:
            return None
        slope = (
            divide(3 * x * x + 2 * self.a2 * x + self.a4, 2 * y)
            if left == right
            else divide(yy - y, xx - x)
        )
        out_x = (slope * slope - self.a2 - x - xx) % P
        out = (out_x, (slope * (x - out_x) - y) % P)
        assert self.on(out)
        return out

    def multiple(self, point, n):
        result = None
        while n:
            if n & 1:
                result = self.add(result, point)
            point = self.add(point, point)
            n //= 2
        return result

    def count(self):
        answer = 1
        for x in range(P):
            rhs = (x**3 + self.a2 * x * x + self.a4 * x + self.a6) % P
            answer += 1 if rhs == 0 else 2 if pow(rhs, (P - 1) // 2, P) == 1 else 0
        return answer


def marking(s):
    t = divide(6, s - 1)
    z = s * s % P
    assert z * (z + 27) * (z - 5) % P
    aa = -27 * (z - 5) ** 2 * (z + 3) * (z + 27) % P
    bb = 54 * (z - 5) ** 3 * (z + 27) * (z * z + 18 * z - 27) % P
    m = (t * t + 3 * t + 9) % P
    values = []
    for v in range(4):
        a = divide(-3 * v - t - 3, m)
        b = divide((t + 3) * v + t, m)
        values.append(
            (-cubic(t, [a, b, 0, 0, 0]) - divide((3 * a - t * b) * v, t * t)) % P
        )
    coefficients = interpolate(values)
    alpha, beta = coefficients[3], coefficients[2]
    k = divide(18 * (z + 3), s - 1)
    return (
        t,
        Curve(0, aa, bb),
        (k * k * alpha % P, divide(k * k * beta, 3), k**3 * alpha % P),
        coefficients,
    )


def conic_edge(t, curve, scales, incidence_coefficients, line):
    rows = []
    for row in line:
        a, b, x, y, w = from_coordinates(row)
        rows.append(
            [(t * a + (t + 3) * b) % P, (-(t + 3) * a - 3 * b) % P, t * x % P, y, w]
        )
    reduced = row_reduce(rows)
    assert len(reduced) == 2
    ell, d, c = reduced[0][1], reduced[0][4], reduced[1][3]
    assert reduced == [[1, ell, 0, 0, d], [0, 0, 1, c, 0]] and ell
    r = divide(d + c, ell)
    v = inverse(ell)
    assert r

    # In F181[mu]/(mu^2-ell), u=mu/ell and y=c*mu.
    # Thus u^2=1/ell and (w+uy)/Lw=(d+c)/ell, independent of mu's sign.
    def product(left, right):
        a, b = left
        aa, bb = right
        return ((a * aa + ell * b * bb) % P, (a * bb + b * aa) % P)

    u_quad, y_quad = (0, inverse(ell)), (0, c)
    assert product((0, 1), (0, 1)) == (ell, 0)
    assert product(u_quad, u_quad) == (v, 0)
    uy = product(u_quad, y_quad)
    r_quad = (divide(d + uy[0], ell), divide(uy[1], ell))
    assert r_quad == (r, 0)
    assert (
        r * r % P
        == sum(
            coefficient * pow(v, i, P)
            for i, coefficient in enumerate(incidence_coefficients)
        )
        % P
    )
    ax, bx, ay = scales
    point = ((ax * v + bx) % P, ay * r % P)
    assert curve.on(point)
    return [ell, d, c], point, curve.add(point, point)


def rust_point(point):
    return "None" if point is None else f"Some([{point[0]}, {point[1]}])"


def recompute():
    zeta = next(x for x in range(2, P) if pow(x, 5, P) == 1)
    labels = [-1, 0, 1, 4, 2, 3]
    orbit = [labels.index(-1 if n == 0 else (3 - pow(n, -1, 5)) % 5) for n in range(5)]
    assert zeta == 42 and orbit == [0, 4, 1, 2, 3]

    def eigenvector(weight):
        row = [0] * 6
        for n, j in enumerate(orbit):
            row[j] = pow(zeta, weight * n, P)
        if weight == 0:
            row[5] = -5 % P
        assert sum(row) % P == 0
        return row

    text = MARKING_SOURCE.read_text()
    block = re.search(r"const EDGE_PERMUTATIONS:.*?=\s*(\[.*?\]);", text, re.S).group(1)
    permutations = ast.literal_eval(block)
    assert len(permutations) == 5
    marks = [s for s in range(P) if (s * s + 11) % P == 0]
    assert marks == [52, 129]
    transcript = [f"field={P} root_of_unity={zeta} orbit={orbit}"]
    records = []
    trace = 0
    for s in marks:
        t, curve, scales, incidence_coefficients = marking(s)
        count, gradient = curve.count(), smooth_rank(t)
        assert count == 195 and gradient == 210
        H = (68, 123)
        assert curve.on(H) and curve.multiple(H, 5) is None
        assert H is not None
        transcript.append(
            f"marking={s} parameter={t} gradient_rank={gradient} curve=[{curve.a4},{curve.a6}] order={count}"
        )
        table, fixed, total = [], [], 0
        for k, j in combinations(range(5), 2):
            line = [eigenvector(k), eigenvector(j)]
            left, right = map(from_coordinates, line)
            evaluations = [
                cubic(t, [(a + n * b) % P for a, b in zip(left, right, strict=True)])
                for n in range(4)
            ]
            on = not any(evaluations)
            transcript.append(f"pair {s} {k} {j} {int(on)} evaluations={evaluations}")
            table.append({"pair": [k, j], "on_cubic": on, "evaluations": evaluations})
            if not on:
                continue
            assert len(row_reduce(line)) == 2 and cubic(t, right) == 0
            chart, root, edge = conic_edge(
                t, curve, scales, incidence_coefficients, line
            )
            for permutation in permutations:
                pulled = [[row[i] for i in permutation] for row in line]
                assert conic_edge(t, curve, scales, incidence_coefficients, pulled) == (
                    chart,
                    root,
                    edge,
                )
            tangent = Counter(
                (destination - source) % 5
                for source in (k, j)
                for destination in range(5)
                if destination not in (k, j)
            )
            section = Counter((-(n * k + (3 - n) * j)) % 5 for n in range(4))
            difference = {i: tangent[i] - section[i] for i in range(5)}
            assert all(value >= 0 for value in difference.values())
            weights = [
                i for i, multiplicity in difference.items() for _ in range(multiplicity)
            ]
            assert len(weights) == 2
            euler = weights[0] * weights[1] % 5
            assert euler
            scaled = curve.multiple(edge, count // 5)
            logarithm = next(i for i in range(5) if curve.multiple(H, i) == scaled)
            residue = logarithm * pow(euler, -1, 5) % 5
            total += residue
            fixed.append(
                {
                    "pair": [k, j],
                    "chart": chart,
                    "root": root,
                    "edge": edge,
                    "scaled": scaled,
                    "log": logarithm,
                    "weights": weights,
                    "euler": euler,
                    "residue": residue,
                }
            )
            transcript.append(
                f"fixed {s} {k} chart={chart} root={rust_point(root)} edge={rust_point(edge)} scaled={rust_point(scaled)} log={logarithm} weights={weights} euler={euler} residue={residue}"
            )
        assert len(fixed) == 2
        transcript.append(f"weighted_sum {s} {total % 5}")
        trace += total
        records.append(
            {
                "marking": s,
                "parameter": t,
                "curve": [curve.a4, curve.a6],
                "curve_order": count,
                "gradient_rank": gradient,
                "incidence_coefficients_constant_first": incidence_coefficients,
                "incidence_scales": scales,
                "pair_table": table,
                "fixed_planes": fixed,
                "weighted_sum_mod5": total % 5,
            }
        )
    transcript.append(f"weighted_trace_mod5={trace % 5}")
    expected = (ROOT / "fixed.txt").read_text()
    actual = "\n".join(transcript) + "\n"
    assert (
        actual == expected
    ), "Independent table, conic or group result differs from fixed.txt"
    D = Curve(1, -1933, 32263)
    point = (27, 22)
    assert D.on(point)
    order = D.count()
    assert order % 5 == 0 and order % 25 != 0
    kummer = D.multiple(point, order // 5)
    assert kummer is not None and D.multiple(kummer, 5) is None
    twist_transcript = f"4400s2 prime=181 point=[27,22] order={order} scaled=[{kummer[0]},{kummer[1]}] scaled_order=5\n"
    assert (
        ROOT / "twist-control.txt"
    ).read_text() == twist_transcript, (
        "Independent Kummer control differs from native twist-control.txt"
    )
    pins = []
    for path in [
        ROOT / "fixed.rs",
        ROOT / "fixed.txt",
        ROOT / "twist-control.txt",
        MARKING_SOURCE,
        ROOT.parent.parent / "C1342/five.org",
        Path(__file__).resolve(),
    ]:
        payload = path.read_bytes()
        pins.append(
            {
                "path": (
                    str(path.relative_to(ROOT))
                    if path.is_relative_to(ROOT)
                    else (
                        "../../../papers/sym5-fano-heights/verification/stage4-marking/marking.rs"
                        if path == MARKING_SOURCE
                        else "../../C1342/five.org"
                    )
                ),
                "bytes": len(payload),
                "sha256": sha256(payload).hexdigest(),
            }
        )
    return {
        "schema": "fixed-plane-independent-F181-v1",
        "field": P,
        "root_of_unity": zeta,
        "orbit": orbit,
        "markings": records,
        "weighted_trace_mod5": trace % 5,
        "fixed_transcript_sha256": sha256(actual.encode()).hexdigest(),
        "twist_transcript_sha256": sha256(twist_transcript.encode()).hexdigest(),
        "kummer_4400s2": {
            "curve": "y^2=x^3+x^2-1933x+32263",
            "point": point,
            "group_order": order,
            "multiplier": order // 5,
            "scaled_point": kummer,
            "scaled_point_nonzero": True,
            "scaled_point_order": 5,
        },
        "sources": pins,
        "replay": "python3 -B notes/C1353/verification/fixed-check.py --check",
        "methods": [
            "independent modular row reduction and partial-derivative matrix construction",
            "Lagrange interpolation of residual incidence cubic",
            "conic substitution in mu^2=ell",
            "Legendre-symbol point count",
            "binary elliptic multiplication",
        ],
        "scope": "Exact finite formula and transcript comparison, with a nonzero Kummer control; no geometric, global Selmer or closure conclusion",
    }


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) == 2 else "--check"
    assert mode in ("--check", "--write")
    result = json.dumps(recompute(), indent=2, sort_keys=True) + "\n"
    output = ROOT / "fixed-check.json"
    if mode == "--write":
        output.write_text(result)
    else:
        assert output.read_text() == result, "Regenerated fixed-check.json differs"
    print("PASS: full fixed.txt comparison and nonzero 4400s2 Kummer control at 181.")
