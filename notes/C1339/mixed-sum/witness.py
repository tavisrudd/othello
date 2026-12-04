#!/usr/bin/env python3
"""Scan rational graph lines and replay one genuine mixed chart point."""
import argparse
from fractions import Fraction
from itertools import product
import json
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIME = 23
MARKING = 9


def graph_lines(t):
    p = PRIME

    def cubic(a, b, x, y, w):
        binary = t * (a**3 + a*a*b - 2*a*b*b - b**3) - 3*a*b*(a+b)
        return (binary + (3*a - t*b)*x*x + (t*a + (t+3)*b)*y*y
                + 2*t*x*y*w + (-(t+3)*a - 3*b)*w*w) % p

    first = [v for v in product(range(p), repeat=3) if cubic(1, 0, *v) == 0]
    second = [v for v in product(range(p), repeat=3) if cubic(0, 1, *v) == 0]
    for v, w in product(first, second):
        if cubic(1, 1, *(a+b for a, b in zip(v, w, strict=True))):
            continue
        if cubic(1, -1, *(a-b for a, b in zip(v, w, strict=True))):
            continue
        yield tuple(a for pair in zip(v, w, strict=True) for a in pair)


def load():
    circuit = json.loads((HERE / "chart-circuit.json").read_text())
    operations, dependencies = [], []
    for op, a, *rest in circuit["gates"]:
        if op == "const":
            const = Fraction(a) + MARKING * Fraction(rest[0])
            value = const.numerator * pow(const.denominator, -1, PRIME) % PRIME
            operations.append((op, value, None))
            dependencies.append(set())
        elif op == "input":
            operations.append((op, a, None))
            dependencies.append({a})
        else:
            b = rest[0]
            operations.append((op, a, b))
            dependencies.append(dependencies[a] | dependencies[b])
    return circuit, operations, dependencies


def evaluate(operations, assignment):
    values = []
    for op, a, b in operations:
        if op == "const":
            result = a
        elif op == "input":
            result = assignment.get(a, 0)
        elif op == "add":
            result = values[a] + values[b]
        else:
            assert op == "mul"
            result = values[a] * values[b]
        values.append(result % PRIME)
    return values


def assignment_for(prefix, graph):
    return dict(zip((f"{prefix}_{j}" for j in "ABCDEF"), graph, strict=True))


def on_elliptic(point):
    x, y = point
    return (y*y - x**3 + x*x + 77*x - 289) % PRIME == 0


def search():
    circuit, operations, dependencies = load()
    # These factors contain both the source-side secant conditions and
    # the target ordinate selectors. Only test the latter after assigning Y.
    factors = [int(index) for index in circuit["nonzero_factors"]]
    source_variables = set(circuit["variables"]) - {"U"}
    source_factors = [i for i in factors if dependencies[i] <= source_variables]
    candidates, statistics = {}, {}
    for prefix, s in (("z", MARKING), ("w", 27 * pow(MARKING, -1, PRIME) % PRIME)):
        t = 6 * pow(s-1, -1, PRIME) % PRIME
        lines = list(graph_lines(t))
        subset = [i for i in source_factors if dependencies[i] <= set(assignment_for(prefix, [0]*6))]
        valid = []
        for line in lines:
            assignment = assignment_for(prefix, line)
            computed = evaluate(operations, assignment)
            if all(computed[i] for i in subset):
                valid.append((line, assignment))
        candidates[prefix] = valid
        statistics[prefix] = {"graph_lines": len(lines), "individual_factors": len(subset),
                              "locally_valid": len(valid)}

    for (z, z_values), (w, w_values) in product(candidates["z"], candidates["w"]):
        assignment = z_values | w_values
        values = evaluate(operations, assignment)
        if any(values[i] == 0 for i in source_factors):
            continue
        points = [[values[n] * pow(values[d], -1, PRIME) % PRIME for n, d in halves]
                  for halves in circuit["point_fractions"]]
        assert all(map(on_elliptic, points))
        assignment |= dict(zip(circuit["coefficient_inputs"], sum(points[:4], []), strict=True))
        values = evaluate(operations, assignment)
        if any(values[i] == 0 for i in factors):
            continue
        assert len(factors) == 68
        assert prod(values[i] for i in factors) % PRIME == values[circuit["H"]]
        assignment["U"] = pow(values[circuit["H"]], -1, PRIME)
        values = evaluate(operations, assignment)
        assert all(values[i] == 0 for i in circuit["equations"])
        assert [values[i] for i in circuit["fifth_point_lifts"]] == points[4]
        return {"prime": PRIME, "s": MARKING, "search": statistics, "z": z, "w": w,
                "points": points, "U": assignment["U"],
                "factors": {i: values[i] for i in factors}}
    return {"prime": PRIME, "s": MARKING, "search": statistics, "witness": None}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = json.dumps(search(), indent=2, sort_keys=True) + "\n"
    if args.check:
        assert output == (HERE / "witness.json").read_text()
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
