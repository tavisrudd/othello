import csv, json, subprocess, sys
from pathlib import Path

source, runner, work = map(Path, sys.argv[1:])
data = work / "data"
data.mkdir(parents=True)
with source.open() as fp:
    rows = list(csv.reader(fp))
roots = [r for r in rows if r[0] == "root"]
rows = [r for r in rows if r[0] != "root"]
for model, name in enumerate(("train", "holdout")):
    records = [
        {
            "id": 7 * int(b) + int(pt),
            "values": [int(q) + int(g)],
            "expected": bool(int(flag)),
        }
        for m, b, pt, q, g, flag in rows
        if int(m) == model
    ]
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": name,
        "problem": "dyadic-cusp-nodes",
        "fields": ["nonzero_tests"],
        "rows": len(records),
    }
    (data / ("nodes-" + name + ".jsonl")).write_text(
        "".join(json.dumps(x) + "\n" for x in [header, *records])
    )
report = json.loads(
    subprocess.check_output(
        [
            str(runner),
            "evolve",
            "blind-holdout",
            "--data-dir",
            str(data),
            "--run-root",
            str(work / "run"),
        ],
        text=True,
        timeout=30,
    )
)["corpora"][0]
assert report["holdout_perfect"] == 1
fields = ("training_rows", "holdout_rows", "holdout_perfect", "proposed_plan")
results = {"nodes": {k: report[k] for k in fields}}
data = work / "roots"
data.mkdir()
for p, name in ((97, "train"), (101, "holdout")):
    records = [
        {"id": int(x), "values": [int(val)], "expected": bool(int(flag))}
        for _, prime, x, val, flag in roots
        if int(prime) == p
    ]
    header = {
        "schema": "ergodis-campaign-data-v0",
        "presentation": name,
        "problem": "period-cubic",
        "fields": ["cubic"],
        "rows": len(records),
    }
    (data / ("roots-" + name + ".jsonl")).write_text(
        "".join(json.dumps(x) + "\n" for x in [header, *records])
    )
report = json.loads(
    subprocess.check_output(
        [
            str(runner),
            "evolve",
            "blind-holdout",
            "--data-dir",
            str(data),
            "--run-root",
            str(work / "roots-run"),
        ],
        text=True,
        timeout=30,
    )
)["corpora"][0]
assert report["holdout_perfect"] == 1
results["roots"] = {k: report[k] for k in fields}
print(json.dumps(results, sort_keys=True, indent=2))
