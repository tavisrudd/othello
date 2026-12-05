"""Evaluate a blind rank-classification holdout on the sampled target fibers."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys


def run_holdout(runner, work, partitions, problem, fields, prefix):
    data = work / "data"
    data.mkdir()
    inputs = {}
    for partition, rows in partitions.items():
        header = {
            "schema": "ergodis-campaign-data-v0",
            "presentation": partition,
            "problem": problem,
            "fields": fields,
            "rows": len(rows),
        }
        payload = "".join(json.dumps(row) + "\n" for row in [header, *rows]).encode()
        name = f"{prefix}-{partition}.jsonl"
        (data / name).write_bytes(payload)
        inputs[name] = {"sha256": hashlib.sha256(payload).hexdigest(), "bytes": len(payload)}

    result = subprocess.check_output(
        [runner, "evolve", "blind-holdout", "--data-dir", data, "--run-root", work / "run"],
        timeout=30,
        text=True,
    )
    report = json.loads(result)["corpora"][0]
    summary = {key: report[key] for key in (
        "training_rows", "holdout_rows", "holdout_perfect", "proposed_plan",
    )}
    summary["inputs"] = inputs
    summary["holdout_positives"] = sum(row["expected"] for row in partitions["holdout"])
    print(json.dumps(summary, indent=2, sort_keys=True))


def main(native, runner, work):
    partitions = {"train": [], "holdout": []}
    for index, line in enumerate(native.read_text().splitlines()):
        mark, prime, rank = line.split()
        prime = int(prime)
        holdout = prime in {31, 37, 59} or (mark, prime) in {
            ("B", 2), ("B", 3), ("A", 11),
        }
        partition = "holdout" if holdout else "train"
        partitions[partition].append({
            "id": index, "values": [prime, int(mark == "B")], "expected": int(rank) == 420,
        })

    run_holdout(runner, work, partitions, "marked-cubic-full-rank",
                ["prime", "reciprocal_marking"], "rank")


def seven(native, runner, work):
    partitions = {"train": [], "holdout": []}
    coefficient_lists = [line.split()[1:] for line in native.read_text().splitlines()
                         if line.startswith("G ")]
    assert len(coefficient_lists) == 2
    for partition, coefficients in zip(partitions.values(), coefficient_lists, strict=True):
        assert len(coefficients) == 13
        for degree, coefficient in enumerate(coefficients):
            partition.append({
                "id": degree, "values": [degree, degree % 2], "expected": int(coefficient) != 0,
            })
    run_holdout(runner, work, partitions, "seven-adic-smoothing-support",
                ["degree", "degree_parity"], "seven")


if __name__ == "__main__":
    mode = seven if sys.argv[1:2] == ["--seven"] else main
    paths = sys.argv[2:] if mode is seven else sys.argv[1:]
    mode(*(Path(arg).resolve() for arg in paths))
