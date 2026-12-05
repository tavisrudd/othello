"""Native equivariance labels; hold out unseen scales and conjugated generators."""

from pathlib import Path
import json
import subprocess
import sys
from representation_corpus import native_input, payloads

native, runner, work = map(Path, sys.argv[1:])
(work / "data").mkdir(parents=True)
labels = list(
    map(
        int,
        subprocess.check_output(
            [str(native), "candidate"], input=native_input(), text=True
        ).splitlines(),
    )
)
contents, inputs = payloads(labels)
for name, content in contents.items():
    (work / "data" / name).write_bytes(content)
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
    key: report[key]
    for key in ("training_rows", "holdout_rows", "holdout_perfect", "proposed_plan")
}
assert summary["holdout_perfect"] == 1
print(
    json.dumps(
        {
            "evolve": summary,
            "inputs": inputs,
            "scope": "All 1024 nonzero coefficient candidates with four twists; native generator-defect ranks, unseen scalar/conjugation holdout, no cohomological assertion",
        },
        indent=2,
        sort_keys=True,
    )
)
