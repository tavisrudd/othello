"""Linear algebra over F_7 at the certificate (47, 40), from the fixed-line outputs of conjcert.gp.

  python3 solve47.py [DIR]     canonical JSON on stdout, from DIR/fixed-47-40-<neg>-<rep>.json
                               (default: this directory)
  python3 solve47.py --check   recompute from the tracked outputs and compare with solve47.json

Standard library only (module la.py of this directory).  For each root s of s^2 = 40 in
F_{47^2} (neg = 0, 1) it records, for the three representatives g of the odd coset, the
fixed-line count against the Lefschetz number, the lines in the incidence open, the points
Tr sigma_{g,i} of R_40(F_47) and their values under chi, the swap and triangle relations on
the fixed lines; then rank 45 of I_0, dim L, the rank of the forms m_{g,i} (g odd, p = 47)
and whether D lies in their span, the consistency of the 300 equations m_{g,i}(l) = b_{g,i},
and N = D(l).
"""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import la  # noqa: E402

REPS = ("014532", "104523", "123450")
KEYS = ("order", "field_degree", "scalars_ok", "trace", "order_R", "fixed_lines", "lefschetz",
        "incidence_open_lines", "sigma_in_k2", "swap_tested", "swap_minus", "separating",
        "triangle_tested", "triangle_failures", "triangle_routes", "agreeing_expressions",
        "T1", "e", "trace_points", "log")


def compute(directory):
    S = la.Setup()
    out = {"rank_I0": S.rank_I0, "dim_L": S.dimL, "D": S.D,
           "odd_coset_forms_p47": la.span_info(S, la.ODD, 47)}
    for neg in (0, 1):
        runs = {rep: json.loads((Path(directory) / f"fixed-47-40-{neg}-{rep}.json").read_text())
                for rep in REPS}
        out[f"root_{neg}"] = {"classes": {rep: {k: runs[rep][k] for k in KEYS} for rep in REPS},
                              "solve": la.solve(str(directory), 47, 40, neg)}
    r0, r1 = out["root_0"], out["root_1"]
    out["both_roots_same_trace_points"] = all(
        r0["classes"][rep]["trace_points"] == r1["classes"][rep]["trace_points"] for rep in REPS)
    out["both_roots_same_N"] = r0["solve"]["N"] == r1["solve"]["N"]
    out["all_counts_equal_lefschetz"] = all(
        r["classes"][rep]["fixed_lines"] == r["classes"][rep]["lefschetz"] for r in (r0, r1) for rep in REPS)
    out["swap_relation_all_fixed_lines"] = all(
        r["classes"][rep]["swap_minus"] == r["classes"][rep]["swap_tested"] > 0 for r in (r0, r1) for rep in REPS)
    out["triangle_relation_no_failure"] = all(
        r["classes"][rep]["triangle_failures"] == 0 for r in (r0, r1) for rep in REPS)
    return out


def render(directory):
    return json.dumps(compute(directory), indent=1, sort_keys=True) + "\n"


def main():
    if sys.argv[1:] == ["--check"]:
        if render(HERE) != (HERE / "solve47.json").read_text():
            raise SystemExit("solve47.json differs from a fresh computation")
        print("solve47.json verified")
    else:
        sys.stdout.write(render(sys.argv[1] if sys.argv[1:] else HERE))


if __name__ == "__main__":
    main()
