#!/usr/bin/env python3
"""Run Ergodis on the Paper A binary rank jobs and cross-check every answer.

Usage (from the Othello root, pinned to one core):
  taskset -c 0 python3 notes/C1318/ergodis-frobenius-bench/bench.py \
      JOBDIR WORKDIR ERGODIS RESULTS_JSON TIMINGS_JSON [REPS]

JOBDIR holds the four family .jsonl files written by gen-jobs.sh. For each job
the script writes the compact input record that the paper's replay obtains
with `jq -c .input`, runs `ergodis binary-linear-distance` REPS times, and
checks:
  * Ergodis rank == generator `expected` == an independent Python GF(2)
    elimination;
  * Ergodis minimum weight == exhaustive enumeration of all 2^rank - 1 nonzero
    words of the span (Gray code over a Python-reduced basis);
  * the Ergodis witness support lies in the span and has that weight;
  * four-type ranks == number of odd Smith factors in the committed
    four-type-powers.json.
RESULTS_JSON is canonical (no timings); TIMINGS_JSON holds the medians of one
measurement run on this host.
"""
import json
import statistics
import subprocess
import sys
import time
from pathlib import Path

FAMILIES = ["octet", "four-type", "sextets", "free-row"]


def to_int(support):
    v = 0
    for c in support:
        v |= 1 << c
    return v


def reduce_basis(vectors):
    """Return a list of independent vectors spanning the same GF(2) space."""
    pivots = {}  # leading bit -> vector
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            if h in pivots:
                v ^= pivots[h]
            else:
                pivots[h] = v
                break
    return list(pivots.values())


def in_span(basis, v):
    return len(reduce_basis(basis + [v])) == len(basis)


def min_weight(basis):
    """Exhaustive minimum nonzero weight over the span (Gray-code walk)."""
    k = len(basis)
    if k == 0:
        return None
    word, best = 0, None
    for i in range(1, 1 << k):
        word ^= basis[(i & -i).bit_length() - 1]
        w = word.bit_count()
        if best is None or w < best:
            best = w
    return best


def odd_smith_counts(root):
    path = root / "papers/elliptic-integral-hodge/verification/checks/four-type-powers.json"
    smith = json.loads(path.read_text())["binary_smith"]
    return [sum(1 for f in factors if f % 2) for factors in smith]


def main():
    jobdir, workdir, ergodis = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    results_path, timings_path = Path(sys.argv[4]), Path(sys.argv[5])
    reps = int(sys.argv[6]) if len(sys.argv) > 6 else 5
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    workdir.mkdir(parents=True, exist_ok=True)

    # Process start-up floor: the same executable doing no work.
    floor = []
    for _ in range(50):
        t0 = time.perf_counter_ns()
        subprocess.run([ergodis, "--version"], check=True, stdout=subprocess.DEVNULL)
        floor.append(time.perf_counter_ns() - t0)

    results, timings, failures = [], [], []
    for fam in FAMILIES:
        lines = (jobdir / f"{fam}.jsonl").read_text().splitlines()
        for idx, line in enumerate(lines):
            job = json.loads(line)
            data = json.dumps(job["input"], separators=(",", ":")).encode() + b"\n"
            path = workdir / f"{fam}-{idx:03d}.json"
            path.write_bytes(data)
            vecs = [to_int(s) for s in job["input"]["generators"]]
            basis = reduce_basis(vecs)
            py_rank, py_dmin = len(basis), min_weight(basis)
            walls, comp, search, ev = [], [], [], None
            for _ in range(reps):
                t0 = time.perf_counter_ns()
                out = subprocess.run([ergodis, "binary-linear-distance", "--input", str(path)],
                                     check=True, capture_output=True).stdout
                walls.append(time.perf_counter_ns() - t0)
                ev = json.loads(out)
                comp.append(ev["compile_seconds"])
                search.append(ev["search_seconds"])
            res = ev["result"]
            weight = res.get("weight") if isinstance(res, dict) else None
            support = res.get("support", []) if isinstance(res, dict) else []
            ok = (ev["rank"] == job["expected"] == py_rank and weight == py_dmin
                  and len(support) == weight and in_span(basis, to_int(support)))
            if not ok:
                failures.append(job["input"]["label"])
            results.append({
                "family": fam, "index": idx, "label": job["input"]["label"],
                "coordinates": job["input"]["coordinate_count"],
                "generators": len(vecs), "expected_rank": job["expected"],
                "ergodis_rank": ev["rank"], "python_rank": py_rank,
                "ergodis_dmin": weight, "exhaustive_dmin": py_dmin,
                "witness_support": support, "method": ev["method"],
                "input_sha256": ev["input_sha256"], "ok": ok,
            })
            timings.append({
                "family": fam, "index": idx,
                "wall_ns": int(statistics.median(walls)),
                "compile_ns": int(statistics.median(comp) * 1e9),
                "search_ns": int(statistics.median(search) * 1e9),
            })

    four = [r["ergodis_rank"] for r in results if r["family"] == "four-type"]
    if four != odd_smith_counts(root):
        failures.append("four-type recorded Smith factors")

    summary = {}
    for fam in FAMILIES + ["total"]:
        sel = [t for t in timings if fam == "total" or t["family"] == fam]
        summary[fam] = {
            "jobs": len(sel),
            "wall_s": sum(t["wall_ns"] for t in sel) / 1e9,
            "rank_compile_s": sum(t["compile_ns"] for t in sel) / 1e9,
            "dmin_compile_plus_search_s": sum(t["compile_ns"] + t["search_ns"] for t in sel) / 1e9,
        }
    results_path.write_text(json.dumps({
        "schema": "c1318-ergodis-paper-a-jobs-v1",
        "families": {f: sum(1 for r in results if r["family"] == f) for f in FAMILIES},
        "all_ok": not failures, "failures": failures, "jobs": results,
    }, indent=None, separators=(",", ":"), sort_keys=True) + "\n")
    timings_path.write_text(json.dumps({
        "schema": "c1318-ergodis-paper-a-timings-v1", "reps": reps,
        "process_floor_median_ns": int(statistics.median(floor)),
        "summary": summary, "jobs": timings,
    }, separators=(",", ":"), sort_keys=True) + "\n")
    print(json.dumps({"all_ok": not failures, "failures": failures[:5],
                      "floor_ms": statistics.median(floor) / 1e6, "summary": summary}, indent=1))
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
