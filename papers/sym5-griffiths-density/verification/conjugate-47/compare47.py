"""Comparison of the two implementations at the certificate (47, 40).

  python3 compare47.py [DIR]    canonical JSON on stdout, from DIR/fixed-47-40-0-<rep>.json
                                (conjcert.gp) and DIR/conj-47-40.json (conj.py); default DIR is
                                this directory
  python3 compare47.py --check  compare a fresh comparison with comparison47.json

The two programs share only the defining formulas.  The points Tr sigma_{g,i} of R_40(F_47)
are compared as points; the values under chi are compared up to one unit u of F_7, since
each program fixes its own generator of the 7-part of R_40(F_47), and N must scale by u.
"""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REPS = ("014532", "104523", "123450")


def compute(directory):
    d = Path(directory)
    gp = {rep: json.loads((d / f"fixed-47-40-0-{rep}.json").read_text()) for rep in REPS}
    py = json.loads((d / "conj-47-40.json").read_text())
    solve = json.loads((HERE / "solve47.json").read_text())["root_0"]["solve"]
    out = {"classes": {}}
    for rep in REPS:
        a, b = gp[rep], py["classes"][rep]
        pts_py = ["O" if q is None else q for q in b["points"]]
        out["classes"][rep] = {
            "fixed_lines": [a["fixed_lines"], b["fixed_lines"]],
            "lefschetz": [a["lefschetz"], b["lefschetz"]],
            "incidence_open_lines": [a["incidence_open_lines"], b["incidence_open_lines"]],
            "trace_points_equal": a["trace_points"] == pts_py,
            "log": [a["log"], b["log"]]}
    units = [u for u in range(1, 7)
             if all([(u * x) % 7 for x in py["classes"][rep]["log"]] == gp[rep]["log"] for rep in REPS)]
    out["unit_u_with_u_times_second_equal_first"] = units
    out["N"] = [solve["N"], py["N"]]
    out["N_scales_by_u"] = len(units) == 1 and (units[0] * py["N"]) % 7 == solve["N"]
    out["agree"] = (out["N_scales_by_u"] and all(
        c["trace_points_equal"] and c["fixed_lines"][0] == c["fixed_lines"][1] == c["lefschetz"][0]
        and c["incidence_open_lines"][0] == c["incidence_open_lines"][1] for c in out["classes"].values()))
    return out


def render(directory):
    return json.dumps(compute(directory), indent=1, sort_keys=True) + "\n"


def main():
    if sys.argv[1:] == ["--check"]:
        if render(HERE) != (HERE / "comparison47.json").read_text():
            raise SystemExit("comparison47.json differs from a fresh comparison")
        print("comparison47.json verified")
    else:
        sys.stdout.write(render(sys.argv[1] if sys.argv[1:] else HERE))


if __name__ == "__main__":
    main()
