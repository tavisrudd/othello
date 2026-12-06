"""C1377: the number N_s of the appendix "The certificate at 23" of
papers/sym5-griffiths-density, at an arbitrary prime, from raw star logs.

Usage: python3 compute_n.py DETECTOR23_DIR FILE_S.json FILE_MINUS_S.json   (needs NumPy)
The two files are outputs of marked.py (format of the Selmer package's marked-sums-k1)
for the two markings of one residue.  Uses, unmodified and read-only, the modules a5,
detector_la and geometry.Marking of papers/sym5-griffiths-density/verification/detector-23.
For each marking: chi(sigma_{h,i}) = log mod 7 with respect to the generator of the
file; the identity class is zero (forced by the conjugation formula, since 2 is a unit);
sigma is extended to A_5 with a conflict count; b_{g,i}; consistency of the 300 equations
m_{g,i}(l) = b_{g,i} on L; N_s = sum kappa b for one solution of sum kappa m = D on L.
theta: (c_1 N_s + c_2 N_{-s})/10 mod 7 for all c_1, c_2 in {1,2,4} (possible gamma^2).
Prints canonical JSON; exit status 0 iff every theta value is nonzero.
"""
import json
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
from a5 import A5, IDENT, compose, from_oneline, inverse  # noqa: E402
from detector_la import ELL, DetectorSystem, I0_matrix, nullspace_mod, solve_mod  # noqa: E402
from geometry import Marking  # noqa: E402

NAMES = {"013254": "h2", "024153": "h5", "045231": "h5p", "120534": "h3"}
REPS = {"1": IDENT, **{v: from_oneline(k) for k, v in NAMES.items()}}


def extend(rep_logs):
    out, conflicts = {}, 0
    for name, h in REPS.items():
        for k in A5:
            g = compose(compose(k, h), inverse(k))
            ki = inverse(k)
            src = list(rep_logs[name]) + [0]
            vec = [(src[ki[i]] - src[ki[5]]) % ELL for i in range(5)]
            conflicts += g in out and out[g] != vec
            out.setdefault(g, vec)
    assert len(out) == 60
    return out, conflicts


def main():
    files = [json.load(open(f)) for f in sys.argv[2:4]]
    p = files[0]["p"]
    assert files[1]["p"] == p and files[0]["parameter"] == files[1]["parameter"]
    assert (files[0]["s"] + files[1]["s"]) % p == 0
    order = files[0]["order"]
    a = p + 1 - order
    ds = DetectorSystem(p)
    keys = sorted(ds.m.keys())
    A = [[int(ds.m[k][r]) for k in keys] for r in range(ds.dimL)]
    kap, _ = solve_mod(A, [int(v) for v in ds.Dvec])
    out = {"p": p, "p_mod_12": p % 12, "ell": ELL, "residue": files[0]["parameter"], "order_R": order,
           "trace": a, "frobenius_charpoly_mod_7": [1, (-a) % 7, p % 7],
           "linear_algebra": {"I0_rank": 45 - len(nullspace_mod(I0_matrix().tolist(), 45)),
                              "dim_L": ds.dimL, "rank_m": ds.m_rank(), "D_in_span": kap is not None},
           "markings": {}}
    N = []
    for d in files:
        s = d["s"] % p
        logs = {"1": [0] * 5}
        counts = {}
        for c in d["classes"]:
            name = NAMES["".join(map(str, c["permutation"]))]
            logs[name] = [v % ELL for v in c["logs"]]
            counts[name] = c["count"]
        allg, conflicts = extend(logs)
        b = ds.b_vector(allg)
        lS, _ = solve_mod([list(map(int, ds.m[k])) for k in keys], [b[k] for k in keys])
        n = sum(kk * b[k] for kk, k in zip(kap, keys)) % ELL
        N.append(n)
        out["markings"]["s=%d" % s] = {"conditions": Marking(s, p).admissibility(), "fixed_lines": counts,
                                       "chi_sigma": logs, "extension_conflicts": conflicts,
                                       "system_consistent": lS is not None, "equations": len(keys), "N": n}
    table = {"gamma2=(%d,%d)" % (c1, c2): (pow(10, -1, ELL) * (c1 * N[0] + c2 * N[1])) % ELL
             for c1 in (1, 2, 4) for c2 in (1, 2, 4)}
    out["theta"] = {"values": table, "all_nonzero": all(table.values())}
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")
    ok = (out["theta"]["all_nonzero"] and out["linear_algebra"]["D_in_span"]
          and all(m["system_consistent"] and m["conditions"]["ok"] and not m["extension_conflicts"]
                  for m in out["markings"].values()))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
