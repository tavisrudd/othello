"""C1363: bind the local geometry, measured sums, transports and the rank check at u = 9/5.

Adapted from the family-graphs bundle (u = 3/2). Differences: fibre constants come from
fibre.py; the detector is Paper B's for the residue of p mod 7; only measured markings are
used (a prime may carry one column); domains come from lines-P.json per prime.
"""
import itertools
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PAPER = HERE / "previous-paper"
MODULUS = 7
sys.path.insert(0, str(HERE))
import fibre


def load(path):
    return json.loads(path.read_text())


def assemble():
    geometry = load(HERE / "geometry/certificate.json")
    domains = {}
    for p in fibre.PRIMES:
        path = HERE / f"lines-{p}.json"
        if path.exists():
            domains |= {(e["p"], e["source"], e["s"]): e for e in load(path)}
    controls = {e["p"]: e for e in load(HERE / "transport/control.json")["rows"]}
    seed = load(PAPER / "k1_independence_row.json")
    # Paper B's detector for the residue of p mod 7 (rows at 23, 653: residue 2; 97: residue 6)
    seed_detectors = {e["p_mod_7"]: e["raw_to_unit_graph"] for e in seed["rows"]}
    assert seed_detectors == fibre.DETECTORS and len(geometry) == 4 * len(fibre.PRIMES)
    raw_files, projected, measured = [], {}, []
    total = chord_checks = 0
    for g in geometry:
        p, source, marking = (g[k] for k in ("p", "source", "s"))
        assert p in fibre.PRIMES and (p - 1) % 7
        path = HERE / "measure" / f"{p}-{source}-{marking}.json"
        if not path.exists():
            continue
        record = load(path)
        raw_files.append(path)
        measured.append(f"{p}-{source}-{marking}")
        assert all(g[k] == record[k] for k in ("p", "source", "s", "parameter", "order", "root_a4_a6"))
        key = p, source, marking
        assert key not in projected and len(record["classes"]) == 4
        for measure, expected, domain in zip(record["classes"], g["classes"],
                                             domains[key]["classes"], strict=True):
            assert measure["permutation"] == domain["permutation"] == expected["permutation"]
            line_count = sum(int(k)*v for k, v in measure["closed_points"].items())
            assert line_count == measure["count"] == expected["count"] == domain["count"]
            assert 0 < measure["chord_checks"] <= sum(measure["closed_points"].values())
            total += line_count
            chord_checks += measure["chord_checks"]
        classes = record["classes"]
        raw = [classes[k]["logs"][i] for k, i in ((0, 0), (0, 2), (1, 0), (2, 0), (3, 0))]
        projected[key] = 8*sum(c*x for c, x in zip(seed_detectors[p % 7], raw)) % MODULUS
    detail = json.loads(subprocess.check_output(
        [sys.executable, str(HERE / "transport/verify.py"),
         "--detectors", str(HERE / "transport/detectors.json"), *map(str, raw_files)], text=True))
    entries = {}
    for entry in detail["rows"]:
        p = entry["p"]
        assert list(entry["target_generator"]) == controls[p]["target_generator"]
        for source, column in (("z", "A"), ("w", "B")):
            logs = [v for (q, side, _), v in projected.items() if q == p and side == source]
            if not logs:
                assert column not in entry
                continue
            assert len(logs) == 2
            factor = controls[p]["sources"][source]["one_marking_half_trace_log"]
            value = factor * sum(logs) % MODULUS
            assert value == entry[column]["log"]
            entries[f"{p}:{column}"] = value
    full = [p for p in fibre.PRIMES if f"{p}:A" in entries and f"{p}:B" in entries]
    pairs = []
    for p, q in itertools.combinations(sorted({int(k.split(":")[0]) for k in entries}), 2):
        get = lambda r, c: entries.get(f"{r}:{c}")
        a, b, c, d = get(p, "A"), get(p, "B"), get(q, "A"), get(q, "B")
        known = None
        if None not in (a, b, c, d):
            known = (a*d - b*c) % 7
        elif a == 0 and b is not None and c is not None:   # det = -b*c
            known = (-b*c) % 7
        elif c == 0 and d is not None and a is not None:   # det = a*d
            known = (a*d) % 7
        pairs.append({"rows": [p, q], "det_mod_7": known})
    independent = any(e["det_mod_7"] not in (None, 0) for e in pairs)
    return {"fibre_u": str(fibre.U), "measured_markings": measured,
            "graph_values_mod_7": entries, "complete_rows": full,
            "row_pairs": pairs, "independent_mod_7": independent,
            "fixed_lines_across_measured_markings": total,
            "transverse_chord_checks": chord_checks, "transport_detail": detail["rows"]}


if __name__ == "__main__":
    print(json.dumps(assemble(), indent=2, sort_keys=True))
