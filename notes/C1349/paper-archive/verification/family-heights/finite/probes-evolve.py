"""Test the circle and initial-order predicate on conjugate inputs."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys

source, runner, work = map(Path, sys.argv[1:])
data_dir = work / "data"
data_dir.mkdir(parents=True)
cases = [
    list(map(int, s.split(",")[1:]))
    for s in source.read_text().splitlines()
    if s.startswith("case,")
]
assert len(cases) == 48
inputs = {}
for partition, sign in (("train", 1), ("holdout", -1)):
    selected = [case for case in cases if case[0] == sign]
    rows = [
        {"id": i, "values": [unit, leading, diff], "expected": bool(label)}
        for i, (_, _, _, unit, leading, diff, label) in enumerate(selected)
    ]
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": partition,
        "problem": "unit-circle-initial-form",
        "fields": ["unit", "leading_nonzero", "order_difference"],
        "rows": len(rows),
    }
    payload = "".join(json.dumps(o) + "\n" for o in [header, *rows]).encode()
    (data_dir / ("probes-" + partition + ".jsonl")).write_bytes(payload)
    inputs[partition] = {"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}
raw = subprocess.check_output(
    [
        str(runner), "evolve", "blind-holdout",
        "--data-dir", str(data_dir), "--run-root", str(work / "run"),
    ],
    timeout=30,
)
report = json.loads(raw)["corpora"][0]
assert report["holdout_perfect"] == 1
keys = ("training_rows", "holdout_rows", "holdout_perfect", "proposed_plan")
print(json.dumps({
    "scope": "Two residue fields, both parameter signs, unit and order controls",
    "inputs": inputs,
    "evolve": {k: report[k] for k in keys},
}, sort_keys=True, indent=2))
