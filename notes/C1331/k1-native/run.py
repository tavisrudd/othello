"""Inject the native line enumerator into the unchanged K1 producer.

Compare mode checks complete sets for each of the four actual descended cubics.
Certify mode checks containment and the independently computed size of each set.
Produce mode retains the archived output schema. Its optional incidence
evaluator uses the quadratic algebra of the original conic intersection.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parents[2] / "papers" / "sym5-fano-selmer" / "verification"
sys.dont_write_bytecode = True
sys.path.insert(0, str(VERIFY))

import adapter
import k1_lines
import k1_marked_sums as original
from sage.all import GF
from twist_fixed_lines import (SEED, cubic_coefficients, descended_basis,
                               fixed_lines, run_path)


def compare(p, source, marking, binary):
    s = GF(p)(marking)
    if s * s != original.parameter(p, source):
        raise ValueError("marking does not square to the selected parameter")
    fixed_lines.PRIME = p
    pencil = run_path(str(SEED / "elliptic-factor.py"))
    cubic, triples = pencil["cubic_identity"]()
    pencil["check_smooth"](cubic, GF(p), 6 / (s - 1))
    counts = []
    for g in fixed_lines.class_representatives()[1:]:
        _, basis = descended_basis(g, p)
        coeffs = cubic_coefficients(basis, 6 / (s - 1), triples)
        native = set(adapter.rational_lines(coeffs, p, binary))
        reference = k1_lines.rational_lines(coeffs, p)
        if native != reference:
            raise AssertionError(f"{g}: native-only={len(native-reference)}, "
                                 f"K1-only={len(reference-native)}")
        counts.append({"permutation": list(g), "count": len(native)})
    return {"p": p, "source": source, "s": marking, "classes": counts}


def certify(p, source, marking, binary, rpc, class_index):
    import hashlib
    import struct
    from itertools import islice

    import numpy as np

    if not 3 < p < 65536:
        raise ValueError("certification requires a prime between 3 and 65536")
    trace_checker = run_path(str(HERE / "trace.py"))
    parameter = -11 % p if source == "z" else (729 * pow(-11, -1, p)) % p
    coefficients = trace_checker["root_coefficients"](p, parameter)
    # The RPC rejects nonprime moduli before we construct the descended field.
    root_trace = trace_checker["elliptic_traces"](rpc, p, {"root": coefficients})["root"]
    expected = trace_checker["class_counts"](p, root_trace)
    if marking**2 % p != parameter:
        raise ValueError("marking does not square to the selected parameter")
    s = GF(p)(marking)
    fixed_lines.PRIME = p
    pencil = run_path(str(SEED / "elliptic-factor.py"))
    cubic, triples = pencil["cubic_identity"]()
    pencil["check_smooth"](cubic, GF(p), 6 / (s - 1))
    representatives = fixed_lines.class_representatives()[1:]
    if [list(g) for g in representatives] != [row["permutation"] for row in expected]:
        raise ValueError("unexpected fixed-class representatives")

    counts = []
    key = struct.Struct(">10H")
    indices = range(len(expected)) if class_index is None else (class_index,)
    for index in indices:
        g = representatives[index]
        _, basis = descended_basis(g, p)
        coeffs = cubic_coefficients(basis, 6 / (s - 1), triples)
        # Place each monomial once in an ordered tensor. This differs from the
        # enumerator's symmetric polarization and needs no division by 2 or 3.
        tensor = np.zeros((5, 5, 5), dtype=np.int64)
        for powers, coefficient in coeffs:
            factors = tuple(i for i, power in enumerate(powers) for _ in range(power))
            if len(factors) != 3:
                raise ValueError("descended equation is not homogeneous cubic")
            tensor[factors] += coefficient % p
        packed = []
        lines = adapter.rational_lines(coeffs, p, binary)
        try:
            while batch := list(islice(lines, 8192)):
                a, b = np.split(np.asarray(batch, dtype=np.int64), 2, axis=1)
                ta = np.einsum("ni,ijk->njk", a, tensor) % p
                tb = np.einsum("ni,ijk->njk", b, tensor) % p

                def evaluate(form, u, v):
                    partial = np.einsum("njk,nj->nk", form, u) % p
                    return np.einsum("nk,nk->n", partial, v) % p

                restricted = (
                    evaluate(ta, a, a),
                    evaluate(ta, a, b) + evaluate(ta, b, a) + evaluate(tb, a, a),
                    evaluate(ta, b, b) + evaluate(tb, a, b) + evaluate(tb, b, a),
                    evaluate(tb, b, b),
                )
                invalid = np.flatnonzero(np.any(np.asarray(restricted) % p != 0, axis=0))
                if invalid.size:
                    raise ValueError(f"class {index}: line outside cubic: {batch[invalid[0]]}")
                packed.extend(key.pack(*line) for line in batch)
        finally:
            lines.close()
        count = len(packed)
        if count != expected[index]["count"]:
            raise ValueError(f"class {index}: found {count}, expected {expected[index]['count']}")
        packed.sort()
        digest = hashlib.sha256()
        for line in packed:
            digest.update(line)
        counts.append({
            "class_index": index, "permutation": list(g), "count": count,
            "sha256_sorted_rref_be_u16": digest.hexdigest(),
        })
    return {"p": p, "source": source, "s": marking, "trace": root_trace, "classes": counts}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", required=True, type=Path)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("compare", "certify", "produce"):
        cmd = sub.add_parser(name)
        cmd.add_argument("p", type=int)
        cmd.add_argument("source", choices=("z", "w"))
        cmd.add_argument("marking", type=int)
        if name == "certify":
            cmd.add_argument("--rpc", required=True, type=Path)
            cmd.add_argument("--class-index", type=int, choices=range(4))
        if name == "produce":
            cmd.add_argument("--workers", type=int, default=4)
            cmd.add_argument("--chords", action="store_true")
            cmd.add_argument("--cross-check", action="store_true")
            cmd.add_argument("--reuse-lines", action="store_true",
                             help="reuse each checked enumeration for the second chord sum")
            cmd.add_argument("--pair-trace", choices=("use", "verify"),
                             help="compute the conic sum in the parameter algebra or compare both evaluations")
    args = parser.parse_args()
    binary = args.binary.resolve(strict=True)
    if args.command == "compare":
        result = compare(args.p, args.source, args.marking, binary)
    elif args.command == "certify":
        result = certify(args.p, args.source, args.marking, binary,
                         args.rpc.resolve(strict=True), args.class_index)
    else:
        # The forked workers inherit this replacement. All remaining producer
        # operations use the original routines unless pair tracing is requested.
        if args.pair_trace:
            import pair_trace
            pair_trace.install(verify=args.pair_trace == "verify")
        def native(coeffs, p):
            return adapter.rational_lines(coeffs, p, binary)
        k1_lines.rational_lines = adapter.reuse_last_enumeration(native) if args.reuse_lines else native
        result = original.marked_sums(args.p, args.source, args.marking, "k1",
                                      args.chords, args.workers, args.cross_check)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
