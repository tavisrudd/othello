"""Check the CM tensor support on disjoint five-letter words."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys

native, runner, work = map(Path, sys.argv[1:])
(work / "data").mkdir(parents=True)
rows = [list(map(int, line.split(",")[1:])) for line in native.read_text().splitlines()
        if line.startswith("word,")]
assert len(rows) == 32
inputs = {}
for name in ["train", "holdout"]:
    selected = [row for row in rows if (row[0] % 2 == 0) == (name == "train")]
    data = [{"id": i, "values": [weight], "expected": coefficient != 0}
            for i, (_, weight, coefficient) in enumerate(selected)]
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": name,
        "problem": "cm-insertion-support",
        "fields": ["weight"],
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
            "scope": "Five tensor slots in the split eigenbasis mod 97, fixed remaining letter 0; even words train and odd words held out.",
        },
        sort_keys=True,
        indent=2,
    )
)
