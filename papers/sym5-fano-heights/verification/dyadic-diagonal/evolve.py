"""Bounded native-labeled holdout for the dyadic formula checks."""

from pathlib import Path
import hashlib
import json
import subprocess
import sys

native, runner, work = map(Path, sys.argv[1:])
(work / "data").mkdir(parents=True)
parts = {"train": [], "holdout": []}
for line in native.read_text().splitlines():
    _, prime, s, kind, control, rank = line.split()
    prime, s, kind, control, rank = map(int, (prime, s, kind, control, rank))
    rows = parts["train" if prime == 23 else "holdout"]
    rows.append({"id": len(rows), "values": [kind, control], "expected": rank == 0})
assert all(len(rows) == 28 for rows in parts.values())
inputs = {}
for partition, rows in parts.items():
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": partition,
        "problem": "dyadic-diagonal-formula-control",
        "fields": ["formula", "perturbed_equation"],
        "rows": len(rows),
    }
    payload = "".join(json.dumps(row) + "\n" for row in [header, *rows]).encode()
    name = f"formulas-{partition}.jsonl"
    (work / "data" / name).write_bytes(payload)
    inputs[name] = {
        "bytes": len(payload),
        "sha256": hashlib.sha256(payload).hexdigest(),
    }
report = json.loads(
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
    k: report[k]
    for k in ("training_rows", "holdout_rows", "holdout_perfect", "proposed_plan")
}
assert summary["holdout_perfect"] == 1
print(
    json.dumps(
        {
            "evolve": summary,
            "inputs": inputs,
            "scope": "Finite formula/control labels, two markings per prime; not a geometric rule",
        },
        indent=2,
        sort_keys=True,
    )
)
