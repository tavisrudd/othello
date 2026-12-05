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
