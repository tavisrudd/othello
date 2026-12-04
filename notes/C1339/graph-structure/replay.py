#!/usr/bin/env python3
"""Replay Paper B's graph certificates and bounded Ergodis searches."""
import argparse
import itertools
import json
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "papers/sym5-fano-selmer/verification"
MU = {23: (4, 2), 97: (1, 2), 653: (6, 1)}
CLASSES = ("013254", "024153", "045231", "120534")


def load(name):
    return json.loads((SOURCE / name).read_text())


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True)) % 7


def add_points(p, left, right):
    if left is None or right is None:
        return right if left is None else left
    x, y = left
    u, v = right
    if x == u and (y + v) % p == 0:
        return None
    if x == u:
        slope = (3 * x * x - 2 * x - 77) * pow(2 * y, -1, p)
    else:
        slope = (v - y) * pow(u - x, -1, p)
    r = (slope * slope + 1 - x - u) % p
    return [r, (slope * (x - r) - y) % p]


def source_rows():
    k1 = load("k1_independence_row.json")
    k2 = load("k2_graph_rows.json")
    descent = load("k2_descent_rows.json")["graph_prime_rows"]
    predictions = load("k2_compare.json")["predicted_graph_rows"]
    observed = []
    for first, second in zip(k1["rows"], k2["rows"], strict=True):
        p = first["p"]
        assert p == second["p"]
        order = first["order_176c2"]
        trace = p + 1 - order
        assert trace % 7 == (1 + p) % 7
        f = next(i for i in range(1, 7) if pow(p, i, 7) == 1)
        record = {
            "prime": p, "residue": p % 7, "trace": trace, "curve_order": order,
            "split_in_Q_sqrt_minus_11": pow(-11, (p - 1) // 2, p) == 1,
            "projective_frobenius_cycle_lengths": [1, 1] + [f] * (6 // f),
            "fixed_symmetric_power_indices": first["fixed_symmetric_power_indices"],
            "detector": first["raw_to_unit_graph"], "point_generator": first["minimal_generator"],
            "reciprocal_scale": first["reciprocal_scale_3u_over_z"], "markings": [],
        }
        multiples = [None]
        for _ in range(7):
            multiples.append(add_points(p, multiples[-1], record["point_generator"]))
        assert multiples[-1] is None and len({str(point) for point in multiples[:-1]}) == 7
        assert all((y * y - x**3 + x*x + 77*x - 289) % p == 0 for x, y in multiples[1:7])
        for marked, control in zip(first["markings"], second["markings"], strict=True):
            source, s = marked["source"], marked["s"]
            assert (source, s) == (control["source"], control["s"])
            raw = load(f"marked-sums-k1/{p}-{source}-{s}.json")
            assert (raw["source"], raw["s"], raw["p"]) == (source, s, p)
            assert (s * s) % p == raw["parameter"]
            assert tuple("".join(map(str, entry["permutation"])) for entry in raw["classes"]) == CLASSES
            logs = [entry["logs"] for entry in raw["classes"]]
            r = [logs[0][0], logs[0][2], logs[1][0], logs[2][0], logs[3][0]]
            r = [value % 7 for value in r]
            assert r == marked["raw_mod_7"]
            control_raw = control["raw_mod_7"]
            scale, = [i for i in range(1, 7) if [i * value % 7 for value in r] == control_raw]
            root_log = 8 * dot(record["detector"], r) % 7
            assert root_log == marked["root_log_mod_7"]
            assert scale * root_log % 7 == control["root_log_mod_7"]
            target = "A" if source == "z" else "B"
            mu = MU[p][target == "B"]
            transport = (9 if target == "A" else 1) * mu % 7
            transported = transport * root_log % 7
            assert first[target] == second[target] == {
                "log_mod_7": transported, "point": multiples[transported],
            }
            record["markings"].append({
                "source": source, "marking": s, "raw": r, "root_log": root_log,
                "root_generator": raw["generator"], "K2_raw_scale": scale,
                "transport": transport, "class_closed_points": [
                    entry["closed_points"] for entry in raw["classes"]
                ],
            })
        record["cycle_logs"] = [first[c]["log_mod_7"] for c in ("A", "B")]
        record["cycle_points"] = [first[c]["point"] for c in ("A", "B")]
        record["descent_row"] = descent[str(p)]["nu"]
        assert record["cycle_logs"] == predictions[str(p)]
        observed.append(record)
    d = descent["103"]
    assert d["nu"] == predictions["103"] == [0, 0]
    assert not any(itertools.chain.from_iterable(d["kernel_line_logs"]))
    predicted = {
        "prime": 103, "residue": 103 % 7, "curve_order": d["N_p"],
        "trace": 104 - d["N_p"], "split_in_Q_sqrt_minus_11": pow(-11, 51, 103) == 1,
        "projective_frobenius_cycle_lengths": [1, 1, 6],
        "fixed_symmetric_power_indices": d["frobenius_fixed_monomials_b"],
        "point_generator": d["generator"], "descent_row": d["nu"],
        "predicted_cycle_logs": predictions["103"],
    }
    return observed, predicted


def independent_rank(matrix):
    columns = list(map(list, zip(*matrix, strict=True)))
    pivots = {}
    for column in columns:
        for i in range(len(column)):
            if column[i] == 0:
                continue
            if i not in pivots:
                pivots[i] = [v * pow(column[i], -1, 7) % 7 for v in column]
                break
            multiplier = column[i]
            column = [(x - multiplier * y) % 7 for x, y in zip(column, pivots[i], strict=True)]
    return len(pivots)


def searches(observed):
    raw = [(row, mark) for row in observed for mark in row["markings"]]
    rnames = [f"r{i}" for i in range(1, 6)]
    yield "cycle_logs", ["A", "B"], [row["cycle_logs"] for row in observed]
    fields = ["p_mod_7", "trace_mod_7", "marking_field_split", "projective_order",
              "class_1_2", "class_1_6"]
    frobenius = [
        [row["residue"], row["trace"] % 7, int(row["split_in_Q_sqrt_minus_11"]),
         max(row["projective_frobenius_cycle_lengths"]),
         int(row["residue"] == 2), int(row["residue"] == 6)]
        for row in observed
    ]
    yield "frobenius_features", fields, frobenius
    yield "frobenius_and_cycle_logs", fields + ["A", "B"], [
        features + row["cycle_logs"] for features, row in zip(frobenius, observed, strict=True)
    ]
    matched = [(features, row["cycle_logs"]) for features, row in zip(frobenius, observed, strict=True)
               if row["prime"] in (23, 653)]
    assert matched[0][0] == matched[1][0]
    yield "matched_frobenius_cycle_difference", ["A", "B"], [
        [(a - b) % 7 for a, b in zip(matched[1][1], matched[0][1], strict=True)]
    ]
    yield "cycle_logs_653", ["A", "B"], [observed[-1]["cycle_logs"]]
    yield "raw_shared", rnames, [mark["raw"] for _, mark in raw]
    yield "raw_and_untransported_log", rnames + ["root_log"], [
        mark["raw"] + [mark["root_log"]] for _, mark in raw
    ]
    for residue in (2, 6):
        selected = [(row, mark) for row, mark in raw if row["residue"] == residue]
        yield f"raw_residue_{residue}", rnames, [mark["raw"] for _, mark in selected]
        yield f"raw_and_log_residue_{residue}", rnames + ["root_log"], [
            mark["raw"] + [mark["root_log"]] for _, mark in selected
        ]
        differences = []
        for plus, minus in zip(selected[::2], selected[1::2], strict=True):
            (row, first), (_, second) = plus, minus
            assert first["source"] == second["source"] and first["marking"] == -second["marking"]
            differences.append([(x - y) % 7 for x, y in zip(first["raw"], second["raw"], strict=True)])
        yield f"marking_differences_residue_{residue}", rnames, differences
    yield "root_logs_ZW", ["z", "w"], [
        [row["markings"][0]["root_log"], row["markings"][2]["root_log"]]
        for row in observed
    ]
    yield "root_logs_ZW_653", ["z", "w"], [
        [observed[-1]["markings"][0]["root_log"], observed[-1]["markings"][2]["root_log"]]
    ]
    yield "descent_and_cycle", ["unit_1", "unit_2", "A", "B"], [
        row["descent_row"] + row["cycle_logs"] for row in observed
    ]


def native_search(executable, observed):
    descriptions = []
    inputs = []
    for name, features, matrix in searches(observed):
        descriptions.append((name, features, matrix))
        inputs.append(" ".join(map(str, [len(matrix), len(features), *itertools.chain.from_iterable(matrix)])))
    output = subprocess.run([executable], input="\n".join(inputs) + "\n", text=True,
                            check=True, capture_output=True, timeout=15).stdout.splitlines()
    result = {}
    for (name, features, matrix), line in zip(descriptions, output, strict=True):
        rank_text, *vectors = line.split()
        rank = int(rank_text)
        basis = [list(map(int, v)) for v in vectors]
        assert rank == independent_rank(matrix) and len(basis) == len(features) - rank
        assert all(dot(v, row) == 0 for v in basis for row in matrix)
        assert not basis or independent_rank(basis) == len(basis)
        words = set()
        for coefficients in itertools.product(range(7), repeat=len(basis)):
            word = [dot(coefficients, column) for column in zip(*basis)] if basis else []
            first = next((x for x in word if x), None)
            if first is not None:
                words.add(tuple(x * pow(first, -1, 7) % 7 for x in word))
        assert len(words) == (7 ** len(basis) - 1) // 6
        mixed_cycle_projections = None
        if name == "frobenius_and_cycle_logs":
            mixed_cycle_projections = sorted({v[-2:] for v in words if any(v[-2:])})
        weight = min((sum(bool(x) for x in word) for word in words), default=None)
        result[name] = {
            "features": features, "rank": rank, "matrix": matrix, "basis": basis,
            "projective_count": len(words), "minimum_weight": weight,
            "minimum_words": sorted(word for word in words if sum(bool(x) for x in word) == weight),
        }
        if mixed_cycle_projections is not None:
            result[name]["mixed_cycle_projections"] = mixed_cycle_projections
    return result


def evolve_search(hadamard, temporary, observed, presentation):
    data = temporary / presentation
    data.mkdir()
    fields = ["r1", "r2", "r3", "r4", "r5", "residue"]
    directions = {}
    for row in observed[:2]:
        left, right = row["markings"][:2]
        direction = [(a - b) % 7 for a, b in zip(left["raw"], right["raw"], strict=True)]
        pivot = next(i for i, v in enumerate(direction) if v)
        directions[row["residue"]] = (pivot, [v * pow(direction[pivot], -1, 7) % 7 for v in direction])
    if presentation == "projected":
        fields.append("detector_projection")
    elif presentation == "quotient":
        fields.extend(f"quotient_r{i}" for i in range(1, 6))
    for stage, rows in (("train", observed[:2]), ("holdout", observed[2:])):
        path = data / f"marking-{stage}.jsonl"
        with path.open("w") as stream:
            print(json.dumps({"schema": "ergodis-campaign-data-v0", "presentation": stage,
                              "problem": "paper-b-marking-invariance", "fields": fields,
                              "rows": len(rows) * 98}), file=stream)
            index = 0
            for row in rows:
                h = row["detector"]
                visible = next(i for i, value in enumerate(h) if value)
                for plus, minus in zip(row["markings"][::2], row["markings"][1::2], strict=True):
                    odd = [(a - b) % 7 for a, b in zip(plus["raw"], minus["raw"], strict=True)]
                    assert dot(h, odd) == 0
                    for odd_scale, perturbation in itertools.product(range(7), repeat=2):
                        vector = [(odd_scale * v + (perturbation if i == visible else 0)) % 7
                                  for i, v in enumerate(odd)]
                        expected = perturbation == 0
                        projection = dot(h, vector)
                        assert expected == (projection == 0)
                        values = vector + [row["residue"]]
                        if presentation == "projected":
                            values.append(projection)
                        elif presentation == "quotient":
                            pivot, direction = directions[row["residue"]]
                            quotient = [(v - vector[pivot] * w) % 7
                                        for v, w in zip(vector, direction, strict=True)]
                            assert expected == (not any(quotient))
                            values.extend(quotient)
                        print(json.dumps({"id": index, "values": values,
                                          "expected": expected}), file=stream)
                        index += 1
    result = subprocess.run([hadamard, "evolve", "blind-holdout", "--data-dir", data,
                             "--run-root", temporary / f"run-{presentation}"],
                            text=True, capture_output=True, timeout=30)
    if result.returncode:
        rejection = "campaign rejected request: plan program length is out of bounds"
        if presentation == "raw" and rejection in result.stderr:
            return {"status": "rejected", "reason": rejection}
        result.check_returncode()
    return json.loads(result.stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native-lib", type=Path, required=True)
    parser.add_argument("--hadamard", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    observed, predicted = source_rows()
    with tempfile.TemporaryDirectory(prefix="paper-b-graph-") as directory:
        temporary = Path(directory)
        executable = temporary / "graph-native"
        library = args.native_lib.resolve()
        subprocess.run(["rustc", "--edition=2024", "-C", "panic=abort", "-L", f"dependency={library.parent}",
                        "--extern", f"ergodis={library}", HERE / "native.rs", "-o", executable],
                       check=True, timeout=30)
        certificate = {
            "observed": observed, "predicted_only": predicted,
            "native": native_search(executable, observed),
            "evolve": {
                presentation: evolve_search(args.hadamard.resolve(), temporary, observed, presentation)
                for presentation in ("raw", "quotient", "projected")
            },
        }
    output = json.dumps(certificate, indent=2, sort_keys=True) + "\n"
    if args.check:
        if (HERE / "certificate.json").read_text() != output:
            raise SystemExit("certificate drift")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
