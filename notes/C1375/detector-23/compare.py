#!/usr/bin/env python3
"""C1375 detector-23: compare results.json with the companion's archived rows.

The archived values below were transcribed AFTER results.json was produced (first access to the
companion's verification outputs 2026-12-06T21:29Z), from ~/src/math-papers/sym5-fano-selmer
commit 3dbbb37bce26334d1123643814d3cc709ec9d3c3:
  verification/marked-sums-k1/23-w-3.json   sha256 faac2c0c7fc1ad29896ef2e50c07e460a456e7c36244b9c901d80efa99cffb2e
  verification/marked-sums-k1/23-w--3.json  sha256 868d36997f428f764cc85958c2fbb10e3f3cc29aeb7f9b4e5f6f23be40ed156f
  verification/marked-sums-k1/23-z-9.json   sha256 c62edb0cd757ccba24ad88c041c3462c507ddb91b5f701d258d4338423120baf
  verification/marked-sums-k1/23-z--9.json  sha256 e2cff4afe45d265bbf23c1dcca6529260ebff884f69a133008c5fe74b942fafd
  verification/detector_rows.json           sha256 c504f86462617de408abd9d2deedb2ece3b06e9c0d0b99d02670db3baceb8aba
Archived logs are full discrete logs mod 21 w.r.t. G_R; here we recompute full logs of our own
sigma points and compare both mod 21 and mod 7.  Prints JSON.
"""
import json
import sys

P = 23
ARCHIVED = {  # marking -> {class one-line: (count, logs mod 21)}
    "w:s=3": {"013254": (555, [3, 3, 3, 3, 0]), "024153": (530, [19, 0, 0, 0, 0]),
              "045231": (530, [12, 0, 0, 0, 0]), "120534": (588, [20, 20, 20, 0, 0])},
    "w:s=20": {"013254": (555, [0, 0, 3, 3, 0]), "024153": (530, [9, 0, 0, 0, 0]),
               "045231": (530, [2, 0, 0, 0, 0]), "120534": (588, [20, 20, 20, 0, 0])},
    "z:s=9": {"013254": (555, [3, 3, 18, 18, 0]), "024153": (530, [5, 0, 0, 0, 0]),
              "045231": (530, [11, 0, 0, 0, 0]), "120534": (588, [18, 18, 18, 0, 0])},
    "z:s=14": {"013254": (555, [15, 15, 18, 18, 0]), "024153": (530, [10, 0, 0, 0, 0]),
               "045231": (530, [16, 0, 0, 0, 0]), "120534": (588, [18, 18, 18, 0, 0])},
}
TABLE2 = {"w:s=3": [3, 3, 5, 5, 6], "w:s=20": [0, 3, 2, 2, 6], "z:s=9": [3, 4, 5, 4, 4], "z:s=14": [1, 4, 3, 2, 4]}
TABLE2_VALUE = {"w:s=3": 4, "w:s=20": 4, "z:s=9": 0, "z:s=14": 0}
ARCHIVED_H23 = [5, 5, 2, 0, 1]


def ec_add(A, P1, P2):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    (x1, y1), (x2, y2) = P1, P2
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if P1 == P2:
        lam = (3 * x1 * x1 + A) * pow(2 * y1, -1, P) % P
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, P) % P
    x3 = (lam * lam - x1 - x2) % P
    return (x3, (lam * (x1 - x3) - y1) % P)


def full_log(A, G, n, Pt):
    cur = None
    for c in range(n):
        if cur == Pt:
            return c
        cur = ec_add(A, cur, G)
    raise ValueError


def main(path):
    res = json.load(open(path))
    rows, all_ok = [], True
    for mkey, arch in ARCHIVED.items():
        m = res["markings"][mkey]
        A, G, n = m["curve"]["A"], tuple(m["curve"]["G_R"]), m["curve"]["order"]
        for rep in m["reps"].values():
            if rep["perm"] not in arch:
                continue
            cnt, alog = arch[rep["perm"]]
            ours21 = [full_log(A, G, n, None if s is None else tuple(s)) for s in rep["sigma"]]
            ok = cnt == rep["fixed_lines"] and ours21 == alog
            all_ok &= ok
            rows.append({"marking": mkey, "class": rep["perm"], "count_ours": rep["fixed_lines"],
                         "count_archived": cnt, "logs21_ours": ours21, "logs21_archived": alog, "match": ok})
        rr = m["raw_row"] == TABLE2[mkey] and m["value_theorem_kappa"] == TABLE2_VALUE[mkey]
        all_ok &= rr
        rows.append({"marking": mkey, "raw_row_ours": m["raw_row"], "raw_row_table2": TABLE2[mkey],
                     "value_ours": m["value_theorem_kappa"], "value_table2": TABLE2_VALUE[mkey], "match": rr})
    out = {"rows": rows, "all_match": all_ok,
           "detector_vector": {"ours": res["detector_vector"]["derived_h"], "archived": ARCHIVED_H23,
                               "equal_mod_relation": res["detector_vector"]["difference_is_multiple_of_relation"]},
           "Lambda23_B": {"ours": res["transport_B"]["Lambda23_B"], "manuscript": [0, 6]}}
    out["all_match"] = all_ok and out["Lambda23_B"]["ours"] == [0, 6]
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0 if out["all_match"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "results.json"))
