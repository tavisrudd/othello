"""C1378: assertions over the outputs, and the comparison with notes/C1377/conjugate/summary.json
(read only as the object under audit).  usage: python3 check.py OUTDIR  (JSON on stdout)"""
import json
import sys
from pathlib import Path

out = Path(sys.argv[1])
here = Path(__file__).resolve().parent
S = json.loads((out / "summary.json").read_text())
old = json.loads((here / "../../C1377/conjugate/summary.json").read_text())
chk = {}
chk["fixed_line_counts_equal_lefschetz_numbers"] = S["all_lefschetz_ok"]
chk["swap_relation_no_failure_on_fixed_lines"] = S["swap_failures"] == 0 and S["swap_tested"] > 0
chk["swap_separating_pair_in_every_run"] = all(r["swap_separating"] > 0 for r in S["rows"])
chk["triangle_relation_no_failure"] = S["triangle_failures"] == 0 and S["triangle_tested"] > 0
chk["systems_consistent_no_conjugation_conflict"] = all(
    r["consistent"] and r["conjugation_conflicts"] == 0 and r["D_in_span"] for r in S["rows"] if "N" in r)
chk["sigma_defined_over_k2"] = all(r["sigma_in_k2"] for r in S["rows"])
chk["scalars"] = all(r["scalars_ok"] for r in S["rows"])
chk["incidence_open_nonempty"] = all(r["incidence_open_lines"] > 0 for r in S["rows"])
N = S["N"]
chk["other_root_same_47_40"] = N["47,40,0"] == N["47,40,1"]
# comparison with C1377: rows of chi(Tr sigma) agree up to one unit of F_7 per residue (the
# choice of chi), and N scales by the same unit
cmp_rows = {}
for key, name in (("47,29,0", "conjugate-47-29"), ("47,40,0", "conjugate-47-40"),
                  ("53,2,0", "conjugate-53-2"), ("53,35,0", "conjugate-53-35")):
    row = next(r for r in S["rows"] if f"{r['p']},{r['t']},{r['neg']}" == key)
    lam = [u for u in range(1, 7)
           if all([(u * x) % 7 for x in old["logs"][name][rep]] == row["log"][rep] for rep in row["log"])]
    cmp_rows[key] = {"unit": lam, "N_here": row["N"], "N_C1377": old["N"][name],
                     "counts_equal": old["fixed_lines"][name] == row["fixed_lines"],
                     "N_agrees": len(lam) == 1 and (lam[0] * old["N"][name]) % 7 == row["N"]}
chk["C1377_rows_and_N_reproduced_up_to_chi"] = all(v["N_agrees"] and v["counts_equal"] for v in cmp_rows.values())
for a in ("geometry-11-2", "geometry-17-3", "geometry-23-7"):
    p, t = a.split("-")[1:]
    row = next(r for r in S["rows"] if r["p"] == int(p) and r["t"] == int(t))
    chk[f"C1377_counts_{a}"] = old["fixed_lines"][a] == row["fixed_lines"]
cond = {k: json.loads((out / f"conditions-{k}.json").read_text()) for k in ("47-40", "47-29", "53-2", "53-35")}
chk["conditions_1_3_5"] = all(c["cond1"] and c["cond3_T"] and c["cond5"] and c["scalars"] and c["nonsquare"]
                              and c["seven_divides_order"] for c in cond.values())
sm = (out / "smooth.txt").read_text().split("\n")
chk["smooth_all_candidates"] = sum("smooth=1" in x for x in sm) == 42 and not any("smooth=0" in x for x in sm)
ident = [x for x in (out / "identities.txt").read_text().split("\n") if ": " in x and not x.startswith("  ")]
chk["identities"] = len(ident) == 12 and all(x.endswith(": 1") for x in ident)
sw = json.loads((out / "swap.json").read_text())
chk["swap_rational_markings"] = sw["failures"] == 0 and sw["total_tested"] > 0 and all(r["separating"] > 0 for r in sw["rows"])
sp = json.loads((out / "spans.json").read_text())
chk["spans"] = (sp["rank_I0"] == 45 and sp["dim_L"] == 3
                and all(sp["by_p_mod_7"][str(p)]["odd_coset"]["D_in_span"] for p in range(2, 7))
                and [sp["by_p_mod_7"][str(p)]["odd_coset"]["rank"] for p in range(2, 7)] == [3, 3, 3, 3, 2]
                and [sp["by_p_mod_7"][str(p)]["A5"]["D_in_span"] for p in range(2, 7)] == [True, False, True, False, True])
sh = json.loads((out / "shapes.json").read_text())
bp = sh["by_p_mod_7"]
chk["row_shapes_forced_by_centralizer_and_swap"] = all(
    v["trace_rows"] == [v["shape_used"]] for v in sh["row_shapes"].values())
chk["rows_have_the_forced_shapes"] = all(
    r["log"]["014532"] == [x * r["log"]["014532"][0] % 7 for x in (1, 1, 2, 2, 0)]
    and r["log"]["104523"] == [x * r["log"]["104523"][0] % 7 for x in (1, 0, 1, 1, 0)]
    and r["log"]["123450"] == [x * r["log"]["123450"][0] % 7 for x in (1, 0, 1, 0, 1)]
    for r in S["rows"] if "N" in r)
chk["L_minus_has_dimension_2_and_D_kills_L_plus"] = len(bp["L_minus"]) == 2 and bp["D_form_on_L_plus_vanishes"]
# l_S in L^- (proved in audit.md 4.5): the vectors l_S, L_minus span a plane
import la  # noqa: E402
chk["l_S_in_L_minus"] = all(len(la.rref(bp["L_minus"] + [r["l_S"]], 3)[0]) == 2
                            for r in S["rows"] if r.get("l_S") is not None)
# empirical relation c = kappa_p a and N = u_p (a - c')  (audit.md 4.5; not proved)
KAPPA = {2: 2, 3: 1, 4: 2, 5: 1, 6: 0}
UNIT = {2: 4, 3: 1, 4: 2, 5: 2, 6: 1}
emp = []
for r in S["rows"]:
    if "N" in r:
        a, c, c2 = (r["log"][k][0] for k in ("014532", "104523", "123450"))
        q = r["p_mod_7"]
        n1, n2 = {2: (1, 3), 3: (6, 6), 4: (4, 5), 5: (5, 5), 6: (1, 6)}[q]
        emp.append({"p": r["p"], "t": r["t"], "a": a, "c": c, "c'": c2, "N": r["N"],
                    "N_formula_ok": r["N"] == (n1 * (a - 2 * c) + n2 * c2) % 7,
                    "c_equals_kappa_a": c == KAPPA[q] * a % 7,
                    "N_equals_u(a-c')": r["N"] == UNIT[q] * (a - c2) % 7})
chk["N_is_n1(a-2c)+n2c'"] = all(e["N_formula_ok"] for e in emp)
chk["empirical_c_equals_kappa_a"] = all(e["c_equals_kappa_a"] for e in emp)
chk["empirical_N_equals_u(a-c')"] = all(e["N_equals_u(a-c')"] for e in emp)
certs = {k: (N[k.replace("-", ",") + ",0"] != 0) for k in cond}
res = {"checks": chk, "all_ok": all(chk.values()), "comparison_with_C1377": cmp_rows,
       "certificate_condition_4": certs, "row_parameters": emp,
       "certificates": sorted(k for k, v in certs.items() if v and chk["conditions_1_3_5"])}
json.dump(res, sys.stdout, indent=1, sort_keys=True)
sys.stdout.write("\n")
