"""Holdout checks for the poles, addition-wall normals and dyadic quartics."""
import csv
import json
from pathlib import Path
import subprocess
import sys

native, runner, work = map(Path, sys.argv[1:])
with native.open() as stream:
    rows = list(csv.reader(stream))


def check(name, field, splits):
    data_dir = work / name
    data_dir.mkdir(parents=True)
    for label, data in zip(("train", "holdout"), splits, strict=True):
        records = [{"id": i, "values": [value], "expected": expected}
                   for i, value, expected in data]
        assert any(r["expected"] for r in records) and not all(r["expected"] for r in records)
        header = {"schema": "ergodis-campaign-data-v0", "presentation": label,
                  "problem": name, "fields": [field], "rows": len(records)}
        (data_dir / (name + "-" + label + ".jsonl")).write_text(
            "".join(json.dumps(record) + "\n" for record in [header, *records]))
    report = json.loads(subprocess.check_output(
        [str(runner), "evolve", "blind-holdout", "--data-dir", str(data_dir),
         "--run-root", str(work / (name + "-run"))], text=True, timeout=40))["corpora"][0]
    assert report["holdout_perfect"] == 1
    return {k: report[k] for k in
            ("training_rows", "holdout_rows", "holdout_perfect", "proposed_plan")}


pole_rows = [row for row in rows if row[0].isdigit()]
wall_rows = [row for row in rows if row[0] == "wall"]
good_rows = [row for row in rows if row[0] == "dyadic"]
poles = [[(int(a), sum(int(v) == 0 for v in (x, y, z)), bool(int(flag)))
          for p, a, x, y, z, flag in pole_rows if int(p) == prime] for prime in (97, 101)]
normals = [[(6*int(i)+int(j), int(support), int(norm) == 8)
            for _, i, j, norm, support in wall_rows if int(i)%2 == k] for k in (0, 1)]
quartics = [[(int(b), int(b), int(count) == 0) for _, m, b, count in good_rows if int(m) == k]
            for k in (0, 1)]
results = {"poles": check("poles", "vanishing_factors", poles),
           "normals": check("normals", "normal_support", normals),
           "quartics": check("quartics", "pencil_unit", quartics)}
print(json.dumps(results, sort_keys=True, indent=2))
