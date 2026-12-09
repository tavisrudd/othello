#!/usr/bin/env python3
"""Run and certify the period-one Fano fixed-line detector at p=43 over F_{43^2}.

Evaluates all four non-identity A5 conjugacy-class representatives (h2, h5, h5p, h3)
and all five star coordinates i=0..4 at both conjugate markings +s and -s (s^2 = 8 in F_{43^2}),
checks exact Lefschetz line counts, coordinate shapes, 60-element conjugation consistency,
and computes the mod-17 graph functional r_2 + 14 r_3 + 3 r_4 + 10 r_5 (mod 17).
"""
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
DET23_DIR = HERE.parents[1] / "papers/sym5-griffiths-tower/verification/detector-23"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(DET23_DIR))

from a5 import A5, IDENT, compose, from_oneline, inverse, nfix, order  # noqa: E402
from setup_case import Fq, REPS, marking_data  # noqa: E402

P = 43
NONRES = 8
ELL = 17
N_R8 = 1836  # #R_8(F_{43^2}) = 17 * 108
COFACTOR_E = 324  # 324 == 1 mod 17, 324 == 0 mod 108
RAW_WEIGHTS = (0, 1, 14, 3, 10)  # Packet 05 Proposition 2.1 at q = 43^2 == 13 (mod 17)


def ec_on_fq(F, A, B, pt):
    if pt is None:
        return True
    x, y = pt
    lhs = F.mul(y, y)
    rhs = F.add(F.add(F.mul(F.mul(x, x), x), F.mul(A, x)), B)
    return lhs == rhs


def ec_add_fq(F, A, P1, P2):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2:
        if F.add(y1, y2) == 0:
            return None
        lam = F.div(F.add(F.smul(3, F.mul(x1, x1)), A), F.smul(2, y1))
    else:
        lam = F.div(F.sub(y2, y1), F.sub(x2, x1))
    x3 = F.sub(F.sub(F.mul(lam, lam), x1), x2)
    y3 = F.sub(F.mul(lam, F.sub(x1, x3)), y1)
    return (x3, y3)


def ec_mul_fq(F, A, n, Pt):
    R, Q = None, Pt
    while n > 0:
        if n & 1:
            R = ec_add_fq(F, A, R, Q)
        Q = ec_add_fq(F, A, Q, Q)
        n >>= 1
    return R


def find_T1_fq(F, A, B):
    """Find the lexicographically first point of exact order 17 in R_8(F_{43^2})."""
    # Check #R_8(F_{43^2}) = 1836 = 17 * 108 and pick a deterministic generator of R_8(F_{43^2})[17]
    for x in range(F.q):
        rhs = F.add(F.add(F.mul(F.mul(x, x), x), F.mul(A, x)), B)
        # find y with y^2 == rhs
        for y in range(F.q):
            if F.mul(y, y) == rhs:
                P0 = (x, y)
                T = ec_mul_fq(F, A, N_R8 // ELL, P0)
                if T is not None:
                    assert ec_mul_fq(F, A, ELL, T) is None
                    return P0, T
    raise RuntimeError("no 17-torsion point found")


def dlog17(F, A, T1, Pt):
    Q = ec_mul_fq(F, A, COFACTOR_E, Pt)
    cur = None
    for c in range(ELL):
        if cur == Q:
            return c
        cur = ec_add_fq(F, A, cur, T1)
    raise ValueError(f"point {Pt} not in 17-primary projection")


def lefschetz_q(h, a_q, q):
    c1 = nfix(h) - 1
    c2 = nfix(compose(h, h)) - 1
    a2 = a_q * a_q - 2 * q
    return 1 - a_q * c1 + (a_q * a_q * c1 * c1 - c2 * a2) // 2 - q * a_q * c1 + q * q


def check_conjugation(rep_logs):
    out, conflicts = {}, 0
    for name, h in REPS.items():
        if name not in rep_logs:
            continue
        for k in A5:
            g = compose(compose(k, h), inverse(k))
            ki = inverse(k)
            src = list(rep_logs[name]) + [0]
            vec = [(src[ki[i]] - src[ki[5]]) % ELL for i in range(5)]
            if g in out and out[g] != vec:
                conflicts += 1
            out.setdefault(g, vec)
    return len(out), conflicts


def main():
    bin_path = Path("/tmp/fano_enum")
    if not bin_path.exists():
        subprocess.run(["gcc", "-O3", "-fopenmp", "-o", str(bin_path), str(HERE / "fano_enum.c")], check=True)

    F = Fq(P, 2, NONRES)
    mk_plus = marking_data(F, F.from_pair(0, 1))
    A, B = mk_plus["A"], mk_plus["B"]
    assert A == 13 and B == 30, (A, B)
    P0, T1 = find_T1_fq(F, A, B)
    print(f"R_8: y^2 = x^3 + {A}x + {B} over F_{{43^2}}, #R_8 = {N_R8} = 17*108, e = {COFACTOR_E}")
    print(f"Generator T1 of R_8(F_{{43^2}})[17]: {T1} = (x={F.to_pair(T1[0])}, y={F.to_pair(T1[1])})")

    out_all = {
        "p": P, "q": P * P, "ell": ELL,
        "curve": {"A": A, "B": B, "order": N_R8, "cofactor_e": COFACTOR_E,
                  "T1": list(T1), "T1_pair": [list(F.to_pair(T1[0])), list(F.to_pair(T1[1]))]},
        "markings": {},
    }

    with tempfile.TemporaryDirectory(prefix="c1399_det43_") as td:
        for label, s1 in [("+s", 1), ("-s", P - 1)]:
            print(f"\n=== Marking {label} (s = (0, {s1})) ===")
            mres = {"s_pair": [0, s1], "reps": {}}
            rep_logs = {"1": [0, 0, 0, 0, 0]}
            for rep in ("h2", "h5", "h5p", "h3"):
                t0 = time.time()
                cfg = Path(td) / f"cfg_{s1}_{rep}.txt"
                subprocess.run(
                    ["python3", str(HERE / "setup_case.py"),
                     "--p", str(P), "--d0", "2", "--nonres", str(NONRES),
                     "--s0", "0", "--s1", str(s1), "--rep", rep, "--out", str(cfg)],
                    check=True, stdout=subprocess.DEVNULL,
                )
                raw = subprocess.check_output(
                    ["choom", "-n", "1000", "--", str(bin_path), str(cfg), "31", "12", "1", "1"]
                ).decode()
                dt = time.time() - t0
                got = json.loads(raw)
                exp_lines = lefschetz_q(REPS[rep], 14, P * P)
                assert got["lines"] == exp_lines, (label, rep, got["lines"], exp_lines)
                assert got["stats"]["tri_fails"] == 0, (label, rep, got["stats"])
                pts = [None if p is None else tuple(p) for p in got["sigma"]]
                for pt in pts:
                    assert ec_on_fq(F, A, B, pt), (label, rep, pt)
                logs = [dlog17(F, A, T1, pt) for pt in pts]
                rep_logs[rep] = logs
                mres["reps"][rep] = {
                    "lines": got["lines"],
                    "lefschetz": exp_lines,
                    "chart_counts": got["chart_counts"],
                    "stats": got["stats"],
                    "sigma": got["sigma"],
                    "log17": logs,
                    "wall_sec": round(dt, 2),
                }
                print(f"  {rep:3s}: lines={got['lines']} (exact), log17={logs}, sigma={got['sigma']} ({dt:.1f}s)")

            s2, s5, s5p, s3 = rep_logs["h2"], rep_logs["h5"], rep_logs["h5p"], rep_logs["h3"]
            shapes_ok = (
                s2[0] == s2[1] and s2[2] == s2[3] and s2[4] == 0
                and s5[1:] == [0, 0, 0, 0]
                and s5p[1:] == [0, 0, 0, 0]
                and s3[0] == s3[1] == s3[2] and s3[3:] == [0, 0]
            )
            r = [s2[0], s2[2], s5[0], s5p[0], s3[0]]
            n_g, conflicts = check_conjugation(rep_logs)
            val_raw = sum(a * b for a, b in zip(RAW_WEIGHTS, r)) % ELL
            val_8 = (8 * val_raw) % ELL
            mres.update({
                "raw_row": r,
                "shapes_ok": shapes_ok,
                "conjugation_covered": n_g,
                "conjugation_conflicts": conflicts,
                "functional_r2_14r3_3r4_10r5_mod17": val_raw,
                "functional_8x_mod17": val_8,
            })
            out_all["markings"][label] = mres
            print(f"  => raw_row r = {r}, shapes_ok={shapes_ok}, conj_conflicts={conflicts}")
            print(f"  => r2 + 14*r3 + 3*r4 + 10*r5 == {val_raw} (mod 17), 8x == {val_8} (mod 17)")

    out_path = HERE / "detector_43_results.json"
    out_path.write_text(json.dumps(out_all, indent=2, sort_keys=True) + "\n")
    print(f"\nWrote {out_path}")


if __name__ == "__main__":
    main()
