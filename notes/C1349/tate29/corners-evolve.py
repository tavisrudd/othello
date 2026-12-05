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
assert len(rows) == 180
inputs = {}
for name in ["train", "holdout"]:
    selected = [row for row in rows if (row[0] < 23) == (name == "train")]
    data = [
        {"id": index, "values": [row[-2]], "expected": bool(row[-1])}
        for index, row in enumerate(selected)
    ]
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": name,
        "problem": "tate29-secant-control",
        "fields": ["corner_mismatches"],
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
            "scope": "45 distinct boxes, four candidate signs each; first23 train,last22 holdout; exact opposite-corner mismatch predicate only",
        },
        sort_keys=True,
        indent=2,
    )
)
