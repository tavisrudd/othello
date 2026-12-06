#!/usr/bin/env python3
"""Finite checks cited by the appendix "The certificate at 23".

For p = 23, l = 7 and the two markings s = 3, -3 of the residue 9 this prints, as canonical JSON:

  linear_algebra   rank of I_0 over F_7 (45 = nondegenerate), dim L, the rank of the forms
                   m_{g,i} on L, and whether D lies in their span;
  markings         for each s: the scalar conditions of a good residue, the number of
                   F_23-rational lines in the incidence open of f_45, and for each class
                   representative h the number of hF-fixed lines, the route by which each
                   value f_{i5}(L) was obtained, the reasons the recipe was undefined on the
                   other routes, the agreement of all defined direct routes, and log sigma;
                   consistency of the system m_{g,i}(l) = b_{g,i} on L (300 equations), and
                   N_s = sum kappa_{g,i} b_{g,i} for a solution of sum kappa m = D on L;
  theta            (c_3 N_3 + c_{-3} N_{-3})/10 mod 7 for all c_3, c_{-3} in {1, 2, 4}, the
                   possible values of gamma^2 mod 7; the value of the cup product of the
                   appendix on the class of the reduced cycle is the entry for the actual pair.

Routes for f_{i5}(L), in the order tried (the first defined one is used):
  direct_1, direct_2   f_45(g^{-1} L) for the two g in A_5 with g(4) = i, g(5) = 5;
  reversed_1, reversed_2   -f_45(g^{-1} L) for the two g with g(4) = 5, g(5) = i;
  triangle             f_ij(L) + f_j5(L) for the first label j for which both are defined.
The recipe for f_45 is undefined on a line that meets l_0, whose projection from l_0 is
tangent to the conic Q_0, or whose projection passes through the point of Q_0 with L_w = 0.

The log sigma rows are asserted equal to those of results.json.  Same modules, conventions
and normalizations as run.py.  About two minutes on one core.
"""
import json
import sys
from pathlib import Path

from a5 import A5
from detector_la import ELL, DetectorSystem, I0_matrix, nullspace_mod, solve_mod
from geometry import EDGE_G, Degenerate, EdgeEvaluator, Marking, P, inverse, act
from run import REPS, CurveData, fixed_lines, logsig_all, to_fp

REASONS = {"meets l0": "meets_l0", "tangent to Q0": "tangent_to_Q0",
           "Q0 point with L_w = 0 (D at infinity)": "Lw_zero"}


class Routes:
    def __init__(self, K, mk):
        self.ev = EdgeEvaluator(K, mk)
        self.R = self.ev.R
        self.used = {k: 0 for k in ("direct_1", "direct_2", "reversed_1", "reversed_2", "triangle")}
        self.reasons = {v: 0 for v in REASONS.values()}
        self.comparisons = self.mismatches = 0

    def candidates(self, i, j, L):
        """Values of the four direct routes for f_ij(L); None where the recipe is undefined."""
        out = []
        for (a, b, sgn) in ((i, j, 1), (j, i, -1)):
            for g in EDGE_G[(a, b)]:
                gi = inverse(g)
                try:
                    val = self.ev.f45(act(gi, L[0]), act(gi, L[1]))
                    out.append((True, val if sgn == 1 else self.R.neg(val)))
                except Degenerate as exc:
                    self.reasons[REASONS[str(exc)]] += 1
                    out.append((False, None))
        return out

    def fij(self, i, j, L):
        cand = self.candidates(i, j, L)
        vals = [(n, v) for n, (ok, v) in enumerate(cand) if ok]
        for (_, v) in vals[1:]:
            self.comparisons += 1
            self.mismatches += v != vals[0][1]
        return vals[0] if vals else None

    def fi5(self, i, L):
        hit = self.fij(i, 5, L)
        if hit is not None:
            self.used[("direct_1", "direct_2", "reversed_1", "reversed_2")[hit[0]]] += 1
            return hit[1]
        for j in range(5):
            if j == i:
                continue
            a, b = self.fij(i, j, L), self.fij(j, 5, L)
            if a is not None and b is not None:
                self.used["triangle"] += 1
                return self.R.add(a[1], b[1])
        raise Degenerate("no route for f_%d5" % i)


def incidence_open_count(K, mk, lines):
    """F_23-lines on which the recipe for f_45 itself is defined and neither incidence point
    is a branch point of D (r != 0), i.e. lines of the incidence open."""
    ev = EdgeEvaluator(K, mk)
    seen = []
    on = ev.R.on

    def record(Pt):
        seen.append(Pt)
        return on(Pt)

    ev.R.on = record
    count = 0
    for L in lines:
        del seen[:]
        try:
            ev.f45(L[0], L[1])
        except Degenerate:
            continue
        count += len(seen) == 2 and all(Pt[1] != K.zero for Pt in seen)
    return count


def main():
    here = Path(__file__).resolve().parent
    published = json.loads((here / "results.json").read_text())["markings"]
    ds = DetectorSystem(P)
    keys = sorted(ds.m.keys())
    A = [[int(ds.m[k][r]) for k in keys] for r in range(ds.dimL)]      # dim L x 300
    kap, _ = solve_mod(A, [int(v) for v in ds.Dvec])
    out = {"p": P, "ell": ELL,
           "linear_algebra": {"I0_rank": 45 - len(nullspace_mod(I0_matrix().tolist(), 45)),
                              "dim_L": ds.dimL, "rank_m": ds.m_rank(), "D_in_span": kap is not None},
           "markings": {}}
    N = {}
    for s in (3, -3):
        mk = Marking(s)
        cd = CurveData(mk.A, mk.B)
        res = {"conditions": mk.admissibility(), "classes": {}}
        logs = {}
        for name, h in REPS.items():
            K, _, lines, _ = fixed_lines(mk, h)
            rt = Routes(K, mk)
            row = []
            for i in range(5):
                tot = None
                for L in lines:
                    tot = rt.R.add(tot, rt.fi5(i, L))
                row.append(cd.log(to_fp(K, tot)))
            logs[name] = row
            res["classes"][name] = {"fixed_lines": len(lines), "log_sigma": row, "routes": rt.used,
                                    "undefined": rt.reasons,
                                    "direct_route_agreement": {"comparisons": rt.comparisons,
                                                               "mismatches": rt.mismatches}}
            if name == "1":
                res["incidence_open_F23_lines"] = incidence_open_count(K, mk, lines)
        key = "s=%d" % (s % P)
        assert all(logs[n] == published["w:" + key]["reps"][n]["log_sigma"] for n in REPS), key
        allg, conflicts = logsig_all(logs)
        assert conflicts == 0
        b = ds.b_vector(allg)
        lS, _ = solve_mod([list(map(int, ds.m[k])) for k in keys], [b[k] for k in keys])
        N[s] = sum(kk * b[k] for kk, k in zip(kap, keys)) % ELL
        res.update({"system_consistent": lS is not None, "equations": len(keys), "N": N[s]})
        out["markings"][key] = res
    table = {"gamma2=(%d,%d)" % (c1, c2): (pow(10, -1, ELL) * (c1 * N[3] + c2 * N[-3])) % ELL
             for c1 in (1, 2, 4) for c2 in (1, 2, 4)}
    out["theta"] = {"values": table, "all_nonzero": all(table.values())}
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")
    ok = (out["linear_algebra"] == {"I0_rank": 45, "dim_L": 3, "rank_m": 2, "D_in_span": True}
          and out["theta"]["all_nonzero"]
          and all(m["system_consistent"] and m["conditions"]["ok"] and m["incidence_open_F23_lines"]
                  and not any(c["direct_route_agreement"]["mismatches"] for c in m["classes"].values())
                  for m in out["markings"].values()))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
