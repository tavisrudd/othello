"""Evaluate an Ergodis-Evolve rule on vectors omitted from fitting."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def check(rows, runner, work):
    data = work / "data"
    data.mkdir()
    parts = {"train": [], "holdout": []}
    for line in rows.read_text().splitlines():
        index, twist, first, second, member = map(int, line.split())
        # Omit both conjugates of each held-out vector.
        name = "holdout" if index % 256 % 3 == 0 else "train"
        parts[name].append({"id": index, "values": [twist, first, second], "expected": bool(member)})
    hashes = {}
    for name, entries in parts.items():
        header = {"schema": "ergodis-campaign-data-v0", "presentation": name,
                  "problem": "conjugate-kernel-membership", "fields": ["conjugation", "first", "second"],
                  "rows": len(entries)}
        payload = "".join(json.dumps(x) + "\n" for x in [header, *entries]).encode()
        (data / f"kernel-{name}.jsonl").write_bytes(payload)
        hashes[name] = {"sha256": hashlib.sha256(payload).hexdigest(), "bytes": len(payload),
                        "positives": sum(row["expected"] for row in entries)}
    raw = subprocess.check_output([runner, "evolve", "blind-holdout", "--data-dir", data,
                                   "--run-root", work / "evolve"], timeout=60, text=True)
    result = json.loads(raw)["corpora"][0]
    print(json.dumps({"data": hashes, **{k: result[k] for k in ("training_rows", "holdout_rows",
                      "proposed_plan", "holdout_perfect")}}, indent=2, sort_keys=True))


if __name__ == "__main__":
    check(*(Path(s).resolve() for s in sys.argv[1:]))
