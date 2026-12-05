"""Bounded native-labeled gauge-cancellation holdout, including corrupted gauges."""

from pathlib import Path
import hashlib
import json
import subprocess
import sys

native, runner, work = map(Path, sys.argv[1:])
(work / "data").mkdir(parents=True)
parts = {"train": [], "holdout": []}
for line in native.read_text().splitlines():
    prime, chart, control, rank, b1, f0, residue = map(int, line.split())
    rows = parts["train" if prime == 23 else "holdout"]
    rows.append({"id": len(rows), "values": [chart, control], "expected": rank == 0})
assert all(len(rows) == 6 for rows in parts.values())
inputs = {}
for partition, rows in parts.items():
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": partition,
        "problem": "diagonal-gauge-cancellation",
        "fields": ["chart", "corrupted_gauge"],
        "rows": len(rows),
    }
    payload = "".join(json.dumps(row) + "\n" for row in [header, *rows]).encode()
    name = f"gauges-{partition}.jsonl"
    (work / "data" / name).write_bytes(payload)
    inputs[name] = {
        "sha256": hashlib.sha256(payload).hexdigest(),
        "bytes": len(payload),
    }
result = json.loads(
    subprocess.check_output(
        [
            str(runner),
            "evolve",
            "blind-holdout",
            "--data-dir",
            str(work / "data"),
            "--run-root",
            str(work / "run"),
        ],
        text=True,
        timeout=30,
    )
)["corpora"][0]
summary = {
    key: result[key]
    for key in ("training_rows", "holdout_rows", "holdout_perfect", "proposed_plan")
}
assert summary["holdout_perfect"] == 1
print(
    json.dumps(
        {
            "inputs": inputs,
            "evolve": summary,
            "scope": "Six held-out finite-field gauge/control labels; not rational residues or analytic asymptotics",
        },
        indent=2,
        sort_keys=True,
    )
)
