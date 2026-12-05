"""Bind the local geometry, measured sums, two transports and native rank check."""
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PAPER = ROOT / "papers/sym5-fano-selmer/verification"
MODULUS = 7


def load(path):
    return json.loads(path.read_text())


def native_rank(rows):
    default = Path.home() / ".cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"
    library = Path(os.environ.get("ERGODIS_RLIB", default)).resolve()
    source = ROOT / "notes/C1339/graph-structure/native.rs"
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "rank"
        subprocess.run(["rustc", "--edition=2024", "-C", "panic=abort",
                        "-L", f"dependency={library.parent}", "--extern", f"ergodis={library}",
                        str(source), "-o", str(exe)], check=True)
        entries = [c for row in rows for c in row]
        matrix = "2 2 " + " ".join(map(str, entries)) + "\n"
        output = subprocess.check_output([str(exe)], input=matrix, text=True)
    rank_text, *words = output.split()
    rank = int(rank_text)
    kernel = [[int(c) for c in word] for word in words]
    assert len(kernel) == 2 - rank and all(len(v) == 2 for v in kernel)
    return rank, kernel


def assemble():
    geometry = load(HERE / "geometry/certificate.json")
    domains = {(e["p"], e["source"], e["s"]): e for e in load(HERE / "lines.json")}
    controls = {e["p"]: e for e in load(HERE / "transport/control.json")["rows"]}
    seed = load(PAPER / "k1_independence_row.json")
    detector = next(e["raw_to_unit_graph"] for e in seed["rows"] if e["p"] == 97)
    assert detector == [0, 2, 2, 5, 3] and len(geometry) == len(domains) == 8
    raw_files = []
    projected = {}
    total = 0
    chord_checks = 0
    for g in geometry:
        p, source, marking = (g[k] for k in ("p", "source", "s"))
        assert p in (167, 223) and p % 7 == 97 % 7
        path = HERE / "measure" / f"{p}-{source}-{marking}.json"
        record = load(path)
        raw_files.append(path)
        assert all(g[k] == record[k] for k in ("p", "source", "s", "parameter", "order", "root_a4_a6"))
        key = p, source, marking
        assert key not in projected and len(record["classes"]) == 4
        for measure, expected, domain in zip(record["classes"], g["classes"], domains[key]["classes"], strict=True):
            assert measure["permutation"] == domain["permutation"] == expected["permutation"]
            line_count = sum(int(k)*v for k, v in measure["closed_points"].items())
            assert line_count == measure["count"] == expected["count"] == domain["count"]
            assert 0 < measure["chord_checks"] <= sum(measure["closed_points"].values())
            total += line_count
            chord_checks += measure["chord_checks"]
        classes = record["classes"]
        raw = [classes[k]["logs"][i] for k, i in ((0, 0), (0, 2), (1, 0), (2, 0), (3, 0))]
        projected[key] = 8*sum(c*x for c, x in zip(detector, raw)) % MODULUS
    verifier = HERE / "transport/verify.py"
    detail = json.loads(subprocess.check_output(
        [sys.executable, str(verifier), "--detectors", str(HERE / "transport/detectors.json"), *raw_files],
        text=True))
    assert [entry["p"] for entry in detail["rows"]] == [167, 223]
    rows = []
    for entry in detail["rows"]:
        p = entry["p"]
        assert list(entry["target_generator"]) == controls[p]["target_generator"]
        row = []
        for source, column in (("z", "A"), ("w", "B")):
            logs = [v for (q, side, _), v in projected.items() if q == p and side == source]
            assert len(logs) == 2
            factor = controls[p]["sources"][source]["one_marking_half_trace_log"]
            value = factor * sum(logs) % MODULUS
            assert value == entry[column]["log"]
            row.append(value)
        rows.append(row)
    rank, basis = native_rank(rows)
    ker = [(a,b) for a,b in itertools.product(range(7), repeat=2)
           if all((a*r[0]+b*r[1]) % 7 == 0 for r in rows)]
    assert len(ker) == 7**(2-rank) and all(tuple(v) in ker for v in basis)
    assert (rank == 2) == detail["local_rows_independent"]
    return {"matrix_A_B_mod_7": rows, "primes": [167, 223], "rank_mod_7": rank,
            "det_mod_7": detail["determinant_mod_7"], "kernel_basis_mod_7": basis,
            "fixed_lines_across_all_markings_and_twists": total,
            "transverse_chord_checks": chord_checks, "rows": detail["rows"]}


if __name__ == "__main__":
    print(json.dumps(assemble(), indent=2, sort_keys=True))
