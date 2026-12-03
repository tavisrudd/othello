"""Verify orthant coverage and replay all decisive binary minors with Ergodis."""
import json
import os
from collections import Counter
from itertools import combinations
from pathlib import Path
import subprocess
import sys


def coverage(case):
    slots = case["moving_slots"]
    balance = [case["balanced_increments"][i - 1] for i in slots]
    coefficients = Counter({tuple(balance): 1})
    counts = Counter()
    for mask, floor, above in case["boundary_nodes"]:
        fixed = [i for i, slot in enumerate(slots) if not mask & (1 << (slot - 1))]
        if len(floor) != 6 or len(above) != 6 or any(
            a < 0 or b < a or (i in fixed and a != b)
            for i, (a, b) in enumerate(zip(floor, above))
        ):
            raise ValueError("invalid translated cone")
        counts[6 - len(fixed)] += 1
        for size in range(len(fixed) + 1):
            for subset in combinations(fixed, size):
                power = list(above)
                for i in subset:
                    power[i] += 1
                coefficients[tuple(power)] += (-1) ** size
    if {key: v for key, v in coefficients.items() if v} != {(0,) * 6: 1}:
        raise ValueError("orthant generating functions do not add to one")
    return [counts[i] for i in range(6)]


cases = [json.loads(line) for line in Path("notes/C1320/six-depth-separation.jsonl").read_text().splitlines()]
job_count = 0
ranks = {}
for line in sys.stdin:
    job = json.loads(line)
    data = job["input"]
    data["label"] = "six-depth-minor"
    key = json.dumps(data, separators=(",", ":"))
    if key not in ranks:
        result = subprocess.run(
            [os.environ.get("ERGODIS", "ergodis"), "binary-linear-distance", "--input", "/dev/stdin"],
            input=key, capture_output=True, text=True, check=True,
        )
        ranks[key] = json.loads(result.stdout)["rank"]
    if ranks[key] != job["expected"]:
        raise ValueError("native rank disagreement")
    job_count += 1
regions = [coverage(case) for case in cases]
if job_count != 9*len(cases) + 2*sum(map(sum, regions)):
    raise ValueError("incomplete native rank stream")
print(json.dumps({"boundary_counts_by_dimension": regions, "native_checks": job_count,
                  "distinct_native_minors": len(ranks)}))
