"""Fit the fixed-plane criterion on one marking and test the full other fibre."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

native, runner, work = map(Path, sys.argv[1:])
data = work / "data"
data.mkdir(parents=True)
partitions = {"train": [], "holdout": []}
for line in native.read_text().splitlines():
    if not line.startswith("pair "):
        continue
    _, marking, i, j, on, _ = line.split(maxsplit=5)
    i, j, on = int(i), int(j), bool(int(on))
    rows = partitions["train" if marking == "52" else "holdout"]
    rows.append({"id": len(rows), "values": [(i + j) % 5, j - i], "expected": on})
inputs = {}
for partition, rows in partitions.items():
    assert len(rows) == 10 and sum(row["expected"] for row in rows) == 2
    header = {"schema": "ergodis-campaign-data-v0", "presentation": partition,
              "problem": "fixed-planes", "fields": ["weight_sum_mod5", "distance"], "rows": len(rows)}
    payload = "".join(json.dumps(row) + "\n" for row in [header, *rows]).encode()
    name = f"planes-{partition}.jsonl"
    (data / name).write_bytes(payload)
    inputs[name] = {"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}
result = json.loads(subprocess.check_output(
    [runner, "evolve", "blind-holdout", "--data-dir", data, "--run-root", work / "run"],
    text=True, timeout=30))["corpora"][0]
assert result["holdout_perfect"] == 1
print(json.dumps({"evolve": {k: result[k] for k in
                 ("training_rows", "holdout_rows", "holdout_perfect", "proposed_plan")},
                 "inputs": inputs}, sort_keys=True, indent=2))
