"""Bounded seed-chart predicate on disjoint native local parameters."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys

native, runner, work = map(Path, sys.argv[1:])
(work / "data").mkdir(parents=True)
rows = [
    list(map(int, x.split(",")[1:]))
    for x in native.read_text().splitlines()
    if x.startswith("disk,") and not x.startswith("disk,j")
]
assert len(rows) == 121
inputs = {}
for name in ["train", "holdout"]:
    selected = [row for row in rows if (row[1] < 6) == (name == "train")]
    data = []
    for j, t, v, d, z, a, b, defined, seed in selected:
        assert bool(seed) == (bool(defined) and z == 2)
        data.append({"id": len(data), "values": [d], "expected": bool(seed)})
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": name,
        "problem": "local-seed-chart-control",
        "fields": ["d"],
        "rows": len(data),
    }
    payload = "".join(json.dumps(x) + "\n" for x in [header, *data]).encode()
    (work / "data" / ("residues-" + name + ".jsonl")).write_bytes(payload)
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
            "scope": "121 disjoint (j,t); t=0..5 train, t=6..10 holdout; all eleven d residues; label chart defined and seed z=2; finite disk only",
        },
        sort_keys=True,
        indent=2,
    )
)
