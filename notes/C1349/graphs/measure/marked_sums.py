"""Compute exact Paper B raw graph logs for one split marking."""
import argparse
import json
import multiprocessing
from pathlib import Path
from runpy import run_path
import sys

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[4]
PAPER = REPO / "papers/sym5-fano-selmer/verification"
NATIVE = REPO / "notes/C1331/k1-native"
sys.path[:0] = [str(NATIVE), str(PAPER)]

from sage.all import EllipticCurve, GF

import adapter
import k1_fixed_class
from pair_trace import make_incidence_sum
import twist_fixed_lines
from trace import elliptic_traces, root_coefficients

CONTEXT = None


def measure_class(index):
    p, s, triples, root, logs, binary, enumerator, verify = CONTEXT
    counters = dict(fast=0, fallback=0, verified=0)
    original = twist_fixed_lines.incidence_sum
    chord = k1_fixed_class.edge_image
    fast = make_incidence_sum(original, counters, verify)
    # Triangle discrepancies are two-torsion. Kill them on each edge
    # before the Paper B path, chord, and Frobenius consistency checks.
    def doubled_edge(*args):
        point = fast(*args)
        return None if point is None else 2*point

    def doubled_chord(*args):
        return 2*chord(*args)

    twist_fixed_lines.incidence_sum = doubled_edge
    k1_fixed_class.edge_image = doubled_chord
    if enumerator == "native":
        def lines(coeffs):
            return adapter.rational_lines(coeffs, p, binary)
    else:
        from k1_lines import rational_lines

        def lines(coeffs):
            return rational_lines(coeffs, p)
    try:
        g = twist_fixed_lines.fixed_lines.class_representatives()[1:][index]
        result = k1_fixed_class.fixed_class(g, p, s, 1, triples, root, logs, lines)
    finally:
        twist_fixed_lines.incidence_sum = original
        k1_fixed_class.edge_image = chord
    print(f"{p} {int(s)} class {index} {counters}", file=sys.stderr, flush=True)
    return result


def marked_sums(p, source, marking, binary, rpc, enumerator, verify, workers, seed):
    field = GF(p)
    s = field(marking)
    u = field(3) / 2
    z = field(-11) if seed else (5*u*u - 729)/(u*u - 5)
    value = z if source == "z" else 729/z
    assert s*s == value
    ab = root_coefficients(p, int(value))
    trace = elliptic_traces(rpc, p, {"root": ab})["root"]
    assert ab == tuple(map(int, twist_fixed_lines.coefficients(value)[0]))
    root = EllipticCurve(field, ab)
    order = p + 1 - trace
    assert root.cardinality() == order and order % 7 == 0 and order % 49
    m = order // 7
    project = pow(m, -1, 7) * m
    generator = min((point for point in root.points() if point.order() == 7),
                    key=lambda point: tuple(map(int, point.xy())))
    multiples = {tuple(map(int, i*generator)): i for i in range(7)}
    # Multiplication by four undoes edge doubling in the seven-primary part.
    logs = {tuple(map(int, point)): 4 * multiples[tuple(map(int, project*point))] % 7
            for point in root.points()}
    twist_fixed_lines.fixed_lines.PRIME = p
    pencil = run_path(str(PAPER / "elliptic-factor.py"))
    original, triples = pencil["cubic_identity"]()
    pencil["check_smooth"](original, field, 6/(s-1))

    global CONTEXT
    CONTEXT = p, s, triples, root, logs, binary, enumerator, verify
    if workers == 1:
        classes = list(map(measure_class, range(4)))
    else:
        with multiprocessing.get_context("fork").Pool(workers) as pool:
            classes = pool.map(measure_class, range(4), chunksize=1)
    return {"p": p, "source": source, "parameter": int(value), "s": marking,
            "root_a4_a6": list(ab), "order": order,
            "seven_torsion_generator": list(map(int, generator.xy())), "classes": classes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("p", type=int)
    parser.add_argument("source", choices=("z", "w"))
    parser.add_argument("marking", type=int)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--rpc", type=Path, required=True)
    parser.add_argument("--enumerator", choices=("native", "k1"), default="native")
    parser.add_argument("--verify-trace", action="store_true")
    parser.add_argument("--seed", action="store_true")
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=1)
    args = parser.parse_args()
    result = marked_sums(args.p, args.source, args.marking, args.binary, args.rpc,
                         args.enumerator, args.verify_trace, args.workers, args.seed)
    print(json.dumps(result, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
