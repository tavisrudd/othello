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
    if x.startswith("case,")
]
assert len(rows) == 120
inputs = {}
for name, family in [("train", 6), ("holdout", 10)]:
    selected = [row for row in rows if row[0] == family]
    data = [
        {"id": index, "values": [row[-2]], "expected": bool(row[-1])}
        for index, row in enumerate(selected)
    ]
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": name,
        "problem": "tate29-secant-control",
        "fields": ["cubic_residual"],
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
            "scope": "six-node 15 secants train; ten-node 45 secants holdout; unperturbed and perturbed points; finite residual predicate only",
        },
        sort_keys=True,
        indent=2,
    )
)
