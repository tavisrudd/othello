"""Check the bad-reduction predicate on disjoint projective residues."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys

native, runner, work = map(Path, sys.argv[1:])
(work / "data").mkdir(parents=True)
rows = [list(map(int, x.split(","))) for x in native.read_text().splitlines()[1:]]
assert len(rows) == 30


def training(row):
    a, b = row[:2]
    magnitude = min(a, 29 - a)
    return b == 1 and (magnitude <= 6 or magnitude == 11)


inputs = {}
for name in ["train", "holdout"]:
    selected = [row for row in rows if training(row) == (name == "train")]
    data = [
        {"id": i, "values": [row[5]], "expected": row[6] == 0}
        for i, row in enumerate(selected)
    ]
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": name,
        "problem": "projective-29-discriminant",
        "fields": ["NDP"],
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
            "scope": "P1(F29); training on 0, +/-(1..6), +/-11; all other points held out, including +/-13 and infinity; input NDP, label vanishing of Weierstrass discriminant",
        },
        sort_keys=True,
        indent=2,
    )
)
