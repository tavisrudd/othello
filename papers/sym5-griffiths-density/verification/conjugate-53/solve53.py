"""Linear algebra over F_7 at the certificate (53, 2), from the fixed-line outputs of conjcert.gp.

  python3 solve53.py [DIR]     canonical JSON on stdout, from DIR/fixed-53-2-<neg>-<rep>.json
                               (default: this directory)
  python3 solve53.py --check   recompute from the tracked outputs and compare with solve53.json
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
           "odd_coset_forms_p53": la.span_info(S, la.ODD, 53)}
    for neg in (0, 1):
        runs = {rep: json.loads((Path(directory) / f"fixed-53-2-{neg}-{rep}.json").read_text())
                for rep in REPS}
        out[f"root_{neg}"] = {"classes": {rep: {k: runs[rep][k] for k in KEYS} for rep in REPS},
                              "solve": la.solve(str(directory), 53, 2, neg)}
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
        if render(HERE) != (HERE / "solve53.json").read_text():
            raise SystemExit("solve53.json differs from a fresh computation")
        print("solve53.json verified")
    else:
        sys.stdout.write(render(sys.argv[1] if sys.argv[1:] else HERE))


if __name__ == "__main__":
    main()
