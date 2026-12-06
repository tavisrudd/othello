"""Validate the cyclic seven-primary order filter on disjoint native primes."""
import json
import math
import subprocess
import sys
from pathlib import Path

source, runner, work = map(Path, sys.argv[1:])
rows = json.loads(source.read_text())
data = work / "data"
data.mkdir(parents=True)
for name, part in (("train", rows[::2]), ("holdout", rows[1::2])):
    records = []
    for p, n in part:
        # Project to a point of exact order seven only when v_7(n)=1.
        gcd7 = math.gcd(n, 49)
        records.append({"id": p, "values": [gcd7], "expected": n % 7 == 0 and n % 49 != 0})
    head = {"schema": "ergodis-campaign-data-v0", "presentation": name,
            "problem": "cyclic-seven-primary-order", "fields": ["gcd49"], "rows": len(records)}
    (data / ("residues-" + name + ".jsonl")).write_text("".join(
        json.dumps(obj) + "\n" for obj in [head, *records]))
result = json.loads(subprocess.check_output([str(runner), "evolve", "blind-holdout",
    "--data-dir", str(data), "--run-root", str(work / "run")], text=True))["corpora"][0]
assert result["holdout_perfect"] == 1
print(json.dumps({k: result[k] for k in ("training_rows", "holdout_rows","holdout_perfect","proposed_plan")}, sort_keys=True))
