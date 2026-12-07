"""C1377 conjugate markings: assertions over the outputs of conj.py, and a compact summary.
  python3 check.py DIR > summary.json      (DIR holds out/*.json, la_odd.json, smoothness.json,
                                            candidates.json, sibling.json; default: this directory)
Exits nonzero if any expected fact fails.  Standard library.
"""
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
d = Path(sys.argv[1]) if len(sys.argv) > 1 else here
DET = here.parents[2] / "papers" / "sym5-griffiths-density" / "verification" / "detector-23"
load = lambda rel: json.loads((d / rel).read_text())
runs = [ln.split()[0] for ln in (here / "runs.txt").read_text().splitlines() if ln.strip()]
R = {n: load("out/%s.json" % n) for n in runs}
ok = {}

# every run: fixed-line counts equal the Lefschetz numbers; triangle relation; conditions
ok["lefschetz_all_classes"] = all(c["fixed_lines"] == c["lefschetz"] for r in R.values() for c in r["classes"].values())
ok["triangle_no_failure"] = all(c["triangle_relation"]["failures"] == 0 and c["triangle_relation"]["tested"] > 0
                                for r in R.values() for c in r["classes"].values())
ok["scalar_conditions"] = all(r["conditions"]["ok"] for r in R.values())
ok["incidence_open_nonempty"] = all(c["incidence_open_lines"] > 0 for r in R.values() for c in r["classes"].values())
odd = {n: r for n, r in R.items() if r["mode"] != "rational"}
ok["swap_sign_minus_everywhere"] = all(c["swap_relation"]["minus"] == c["swap_relation"]["tested"] > 0
                                       for r in odd.values() for c in r["classes"].values())
ok["swap_separating_pair_each_run"] = all(any(c["swap_relation"]["separating_pairs"] > 0 for c in r["classes"].values())
                                          for r in odd.values())
chi = {n: r for n, r in R.items() if "system" in r}
ok["systems_consistent"] = all(r["system"]["consistent"] and r["system"]["D_in_span"]
                               and r["system"]["conjugation_conflicts"] == 0 and r["system"]["b_nonzero"] > 0
                               for r in chi.values())
ok["N_equals_D(l_S)"] = all(r["N"] == r["D(l_S)"] for r in chi.values())

# control: the published rows at 23
pub = json.loads((DET / "results.json").read_text())["markings"]
cert = json.loads((DET / "certificate.json").read_text())["markings"]
for s in (3, 20):
    r = R["rational-23-%d" % s]
    rows = {v["perm"]: v for v in pub["w:s=%d" % s]["reps"].values()}
    ok["published_rows_23_s=%d" % s] = (set(rows) == set(r["classes"]) and all(
        r["classes"][g]["log"] == rows[g]["log_sigma"] and r["classes"][g]["fixed_lines"] == rows[g]["fixed_lines"]
        for g in rows))
    ok["published_N_23_s=%d" % s] = r["N"] == cert["s=%d" % s]["N"] == 5
    ok["published_incidence_open_23_s=%d" % s] = (r["classes"]["012345"]["incidence_open_lines"]
                                                  == cert["s=%d" % s]["incidence_open_F23_lines"])

# the two square roots give the same traces
for a, b in (("conjugate-47-40", "conjugate-47-40-neg"), ("twist-47-22", "twist-47-22-neg")):
    ok["other_root_same_%s" % a] = (R[a]["N"] == R[b]["N"] and R[a]["system"]["l_S"] == R[b]["system"]["l_S"] and all(
        R[a]["classes"][g]["points"] == R[b]["classes"][g]["points"] for g in R[a]["classes"]))

# predicted zero: the anti-trace functional
ok["twist_control_zero"] = all(R[n]["N"] == 0 for n in runs if n.startswith("twist"))

la = load("la_odd.json")
ok["odd_coset_rank_3_and_D"] = all(v["odd"] == {"D_in_span": True, "rank_m": 3} for v in la.values())
sm = load("smoothness.json")
ok["smoothness"] = all(v["smooth"] != k.startswith("negative") for k, v in sm.items())
sib = load("sibling.json")
ok["conditions_1_3_5"] = all(v["p mod 3"] == 2 and v["T"] and v["w non-square"] and v["direct"]["condition_5"]
                             and v["sibling_sign_closed_form"] == -1 and v["#R"] % 7 == 0 for v in sib.values())

summary = {"checks": ok,
           "N": {n: r["N"] for n, r in chi.items()},
           "l_S": {n: r["system"]["l_S"] for n, r in chi.items()},
           "logs": {n: {g: c["log"] for g, c in r["classes"].items()} for n, r in chi.items()},
           "fixed_lines": {n: {g: c["fixed_lines"] for g, c in r["classes"].items()} for n, r in R.items()},
           "conjugate_certificates": [n for n, r in chi.items() if n.startswith("conjugate") and r["N"]],
           "all_ok": all(ok.values())}
json.dump(summary, sys.stdout, indent=1, sort_keys=True)
sys.stdout.write("\n")
sys.exit(0 if summary["all_ok"] else 1)
