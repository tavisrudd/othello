"""Evaluate a blind rank-classification holdout on the sampled target fibers."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys


def main(native, runner, work):
    data = work / "data"
    data.mkdir()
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

    inputs = {}
    for partition, rows in partitions.items():
        header = {
            "schema": "ergodis-campaign-data-v0",
            "presentation": partition,
            "problem": "marked-cubic-full-rank",
            "fields": ["prime", "reciprocal_marking"],
            "rows": len(rows),
        }
        payload = "".join(json.dumps(row) + "\n" for row in [header, *rows]).encode()
        name = f"rank-{partition}.jsonl"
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


if __name__ == "__main__":
    main(*(Path(arg).resolve() for arg in sys.argv[1:]))
