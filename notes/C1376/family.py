#!/usr/bin/env python3
"""C1376: the detector value log lambda_p(Zbar_s) at EVERY admissible marking s mod p.

Reuses, read-only, the audited independent evaluator
papers/sym5-griffiths-density/verification/detector-23 (run.py, geometry.py, detector_la.py,
a5.py, gf.py); nothing there is modified.  Usage:

    python3 -s family.py DETECTOR_DIR P S > out/pPP/sNN.json

For the prime P = 2, 4, 6 mod 7 and the marking s = S mod P (theta = 6/(s-1), t = s^2) it records admissibility, smoothness
of the cubic (Groebner test copied from detector-23/smoothness.py), the order of R_t(F_p),
eligibility (7 || #R_t(F_p)), and, when all hold, the fixed-line counts against
the Lefschetz numbers, the raw row r, the relation r1+3r2+3r3+3r4, the detector value
8 h.r (three evaluations) and the point value*T1 of R_t(F_p)[7].  The row h.r cross-check uses the printed h_p for p = 2 mod 7 only.

Python rather than Ergodis: the point is to reuse the already audited evaluator unchanged.
"""
import json
import sys

import os
import shutil
import tempfile

det_dir, p_arg, s_arg = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
assert p_arg % 7 in (2, 4, 6) and p_arg not in (2, 3, 5, 7, 11)
# The evaluator fixes the prime in one line of geometry.py ("P = 23"); work on a temporary
# copy with that single line replaced (the tracked package is not touched).
_tmp = tempfile.mkdtemp(prefix="c1376-")
for _f in ("a5.py", "gf.py", "geometry.py", "detector_la.py", "run.py"):
    shutil.copy(os.path.join(det_dir, _f), _tmp)
_g = open(os.path.join(_tmp, "geometry.py")).read()
assert _g.count("\nP = 23\n") == 1
open(os.path.join(_tmp, "geometry.py"), "w").write(_g.replace("\nP = 23\n", "\nP = %d\n" % p_arg))
sys.path.insert(0, _tmp)

import sympy as sp  # noqa: E402

import run as R  # noqa: E402
from a5 import ORBIT_O  # noqa: E402
from detector_la import DetectorSystem  # noqa: E402
from geometry import P, Curve, GF, Marking, fp_points  # noqa: E402

FP = GF(P, 1)


def smooth(theta):
    Xs = sp.symbols("X0:5")
    X = list(Xs) + [-sum(Xs)]
    G = sum(c**3 for c in X) + theta * sum(X[i] * X[j] * X[k] for (i, j, k) in ORBIT_O)
    parts = [sp.Poly(sp.diff(G, v), *Xs, modulus=P) for v in Xs]
    gb = sp.groebner([q.as_expr() for q in parts], *Xs, modulus=P, order="grevlex")
    pure = {v: False for v in Xs}
    for g in gb.exprs:
        lm = sp.Poly(g, *Xs, modulus=P).monoms(order="grevlex")[0]
        nz = [i for i, e in enumerate(lm) if e]
        if len(nz) == 1:
            pure[Xs[nz[0]]] = True
    return all(pure.values())


class CurveData7:
    """Like run.CurveData, but valid for any group order n with 7 || n (also non-cyclic):
    T1 = e*Q for the lexicographically first affine Q with e*Q != O, e = 1 mod 7, e = 0 mod n/7.
    When run.CurveData finds a point of full order its T1 is used instead (same convention as
    the papers)."""

    def __init__(self, A, B):
        self.A, self.B = A, B
        self.pts = fp_points(A, B)
        self.n = len(self.pts)
        self.E = Curve(FP, A, B)
        self.e = next(e for e in range(self.n) if e % 7 == 1 and e % (self.n // 7) == 0)
        self.convention = "first point with nonzero 7-part"
        self.T1 = None
        try:
            cd = R.CurveData(A, B)
            if cd.GR is not None:
                self.T1, self.convention = cd.T1, "papers (G_R of full order)"
        except Exception:
            pass
        if self.T1 is None:
            for (x, y) in sorted(pt for pt in self.pts if pt is not None):
                Q = self.E.mul(self.e, ((x,), (y,)))
                if Q is not None:
                    self.T1 = Q
                    break

    def log(self, Pt):
        Q = self.E.mul(self.e, Pt)
        for c in range(7):
            if self.E.mul(c, self.T1) == Q:
                return c
        raise ValueError("log failed")


def main():
    s = s_arg % P
    out = {"p": P, "s": s}
    if s in (0, 1):
        out["status"] = "excluded: s in {0,1}"
        print(json.dumps(out, indent=1, sort_keys=True))
        return
    try:
        mk = Marking(s)
    except AssertionError as exc:
        out["status"] = "excluded: Marking assertion (%s)" % exc
        print(json.dumps(out, indent=1, sort_keys=True))
        return
    adm = mk.admissibility()
    out["admissibility"] = adm
    out["t"] = mk.t
    out["t_bad"] = (mk.t * (mk.t + 27) * (mk.t - 5)) % P == 0
    n = len(fp_points(mk.A, mk.B)) if adm["R_disc"] else None
    out["order_R"] = n
    out["trace"] = None if n is None else P + 1 - n
    out["smooth_cubic"] = bool(smooth(mk.theta))
    elig = n is not None and n % 7 == 0 and n % 49 != 0
    out["eligible"] = elig
    if not (adm["ok"] and elig and out["smooth_cubic"] and not out["t_bad"]):
        out["status"] = "not evaluated"
        print(json.dumps(out, indent=1, sort_keys=True))
        return
    cd = CurveData7(mk.A, mk.B)
    ds = DetectorSystem(P)
    res, rep_logs, allg = R.run_marking(mk, cd, ds, {})
    val = res["value_theorem_kappa"]
    pt = cd.E.mul(val, cd.T1)
    out.update({
        "status": "evaluated",
        "curve": {"A": cd.A, "B": cd.B, "T1": R.pt_json(cd.T1), "T1_convention": cd.convention},
        "counts": {k: [v["fixed_lines"], v["lefschetz"]] for k, v in res["reps"].items()},
        "counts_ok": all(v["fixed_lines"] == v["lefschetz"] for v in res["reps"].values()),
        "log_sigma": {k: v["log_sigma"] for k, v in res["reps"].items()},
        "raw_row": res["raw_row"], "shapes_ok": res["shapes_ok"],
        "conjugation_conflicts": res["conjugation_conflicts"],
        "relation": res["relation_r1+3r2+3r3+3r4"],
        "value_raw_row": res["value_raw_row"] if P % 7 == 2 else None, "value_kappa": val,
        "value_lS": res["value_theorem_lS"], "lS_consistent": res["lS_consistent"],
        "lS": res["lS"],
        "value_point": R.pt_json(pt),
    })
    print(json.dumps(out, indent=1, sort_keys=True))


try:
    main()
finally:
    shutil.rmtree(_tmp, ignore_errors=True)
