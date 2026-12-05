"""Check the smooth exceptional chart selector on lifts from opposite sheets."""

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
    if x.startswith("selector,")
]
assert len(rows) == 44
inputs = {}
for name, sign in [("train", 1), ("holdout", -1)]:
    selected = [row for row in rows if row[0] == sign]
    data = [
        {"id": index, "values": [row[-4], row[-3], row[-2]], "expected": bool(row[-1])}
        for index, row in enumerate(selected)
    ]
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": name,
        "problem": "eleven-section-open-sign-control",
        "fields": ["direct_open", "reciprocal_open", "sign_ok"],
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
            "scope": "44 bounded cases; positive lifts train, negative lifts holdout; all eleven e residues and both candidate signs; finite selector only",
        },
        sort_keys=True,
        indent=2,
    )
)
