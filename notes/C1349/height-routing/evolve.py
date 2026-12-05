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
    if x.startswith("control,")
]
assert len(rows) == 22
inputs = {}
for name, split in [("train", 0), ("holdout", 1)]:
    selected = [row for row in rows if row[0] == split]
    data = [
        {"id": index, "values": [r], "expected": bool(label)}
        for index, (_, j, numerator, denominator, r, z, label) in enumerate(selected)
    ]
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": name,
        "problem": "exceptional-residue-control",
        "fields": ["e_mod11"],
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
            "scope": "22 distinct rational lifts: t=0 train,t=1 holdout,j=0..10; finite normalized coordinate z=8 iff e=8; undefined e=0 negative",
        },
        sort_keys=True,
        indent=2,
    )
)
