"""Native-labeled point/control holdout: prime 23 trains, prime 47 holds out."""

from pathlib import Path
import hashlib
import json
import subprocess
import sys

native, runner, work = map(Path, sys.argv[1:])
(work / "data").mkdir(parents=True)
parts = {"train": [], "holdout": []}
for line in native.read_text().splitlines():
    if not line.startswith("case "):
        continue
    prime, s, point, control, rank = map(int, line.split()[1:])
    rows = parts["train" if prime == 23 else "holdout"]
    rows.append({"id": len(rows), "values": [point, control], "expected": rank == 0})
assert all(len(rows) == 20 for rows in parts.values())
inputs = {}
for partition, rows in parts.items():
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": partition,
        "problem": "ternary-diagonal-point-control",
        "fields": ["point", "coefficient_B_corrupted"],
        "rows": len(rows),
    }
    payload = "".join(json.dumps(row) + "\n" for row in [header, *rows]).encode()
    name = f"points-{partition}.jsonl"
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
            "scope": "Five markings at two primes, both points, correct curve versus B+1 controls; no trait assertion",
        },
        indent=2,
        sort_keys=True,
    )
)
