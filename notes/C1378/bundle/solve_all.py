"""C1378: N for every run of runs.txt that has chi (7 || #R), and the summary table.
usage: python3 solve_all.py OUTDIR  -> writes OUTDIR/solve-P-T-NEG.json and OUTDIR/summary.json"""
import json
import sys
from pathlib import Path

import la

out = Path(sys.argv[1])
here = Path(__file__).resolve().parent
S_rows = []
for line in (here / "runs.txt").read_text().split("\n"):
    if not line.strip():
        continue
    p, t, neg = map(int, line.split())
    cls = {rep: json.loads((out / f"fixed-{p}-{t}-{neg}-{rep}.json").read_text())
           for rep in ("014532", "104523", "123450")}
    row = {"p": p, "t": t, "neg": neg, "p_mod_7": p % 7, "trace": cls["014532"]["trace"],
           "order_R": cls["014532"]["order_R"],
           "fixed_lines": {r: d["fixed_lines"] for r, d in cls.items()},
           "lefschetz_ok": all(d["fixed_lines"] == d["lefschetz"] for d in cls.values()),
           "scalars_ok": all(d["scalars_ok"] == 1 for d in cls.values()),
           "incidence_open_lines": sum(d["incidence_open_lines"] for d in cls.values()),
           "swap_tested": sum(d["swap_tested"] for d in cls.values()),
           "swap_failures": sum(d["swap_tested"] - d["swap_minus"] for d in cls.values()),
           "swap_separating": sum(d["separating"] for d in cls.values()),
           "triangle_tested": sum(d["triangle_tested"] for d in cls.values()),
           "triangle_failures": sum(d["triangle_failures"] for d in cls.values()),
           "sigma_in_k2": all(d["sigma_in_k2"] == 1 for d in cls.values()),
           "log": {r: d["log"] for r, d in cls.items()}}
    if cls["014532"]["log"] is not None:
        res = la.solve(str(out), p, t, neg)
        (out / f"solve-{p}-{t}-{neg}.json").write_text(json.dumps(res, indent=1, sort_keys=True) + "\n")
        row.update({k: res[k] for k in ("rank_m", "consistent", "conjugation_conflicts", "D_in_span", "l_S", "N")})
    S_rows.append(row)
summary = {"rows": S_rows,
           "all_lefschetz_ok": all(r["lefschetz_ok"] for r in S_rows),
           "swap_failures": sum(r["swap_failures"] for r in S_rows),
           "swap_tested": sum(r["swap_tested"] for r in S_rows),
           "triangle_failures": sum(r["triangle_failures"] for r in S_rows),
           "triangle_tested": sum(r["triangle_tested"] for r in S_rows),
           "all_consistent": all(r.get("consistent", True) for r in S_rows),
           "N": {f"{r['p']},{r['t']},{r['neg']}": r["N"] for r in S_rows if "N" in r}}
(out / "summary.json").write_text(json.dumps(summary, indent=1, sort_keys=True) + "\n")
