"""C1377 conjugate markings: candidate residues with non-square parameter.

Standard-library Python; prints canonical JSON.   python3 candidates.py > candidates.json
Uses the class Prime of ../depth1/scan.py (root models, traces, forward map f, condition (T),
closed-form sibling sign).  For each prime p = 2 mod 3, 5 <= p <= BOUND, p != 7, lists the
non-square residues w (every non-square is -3 u^2 there) that satisfy the certificate
conditions other than the marking being rational, the geometric part of the good-residue
condition, and the nonvanishing (4):
  w(w+27)(w-5) != 0, w != -3 (s^2 != -3), with s = sqrt(w) in F_{p^2}: theta = 6/(s-1),
  mu = theta^2+3theta+9 != 0, theta^3+3theta^2-27theta-54 != 0  (s != 1 is automatic);
  condition (T) for the trace a of R_w;  w on a cycle of f;  sibling sign -1 at the step into w;
  7 | #R_w(F_p) = p+1-a  (necessary for the coordinate read by the functional);
  p != +-1 mod 7 is recorded (needed by the argument over F_{p^2}).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "depth1"))
from scan import Prime, primes  # noqa: E402

BOUND = 60


def scalars_ok(K, w):
    """Scalar conditions for s in F_{p^2} = F_p[s]/(s^2 - w), w a non-square."""
    p = K.p
    mul = lambda u, v: ((u[0] * v[0] + w * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)
    add = lambda u, v: ((u[0] + v[0]) % p, (u[1] + v[1]) % p)
    c = lambda n: (n % p, 0)
    # 1/(s-1) = (s+1)/(w-1)
    th = mul((6 * K.inv(w - 1) % p, 0), (1, 1))
    th2 = mul(th, th)
    mu = add(add(th2, mul(c(3), th)), c(9))
    cub = add(add(add(mul(th2, th), mul(c(3), th2)), mul(c(-27), th)), c(-54))
    return (w + 3) % p != 0 and mu != (0, 0) and cub != (0, 0)


def main():
    out = {"bound": BOUND, "primes": {}}
    for p in primes(5, BOUND):
        if p == 7 or p % 3 != 2:
            continue
        K = Prime(p)
        rows = []
        for w in range(1, p):
            if K.leg[w] != -1 or w * (w + 27) * (w - 5) % p == 0 or (w - 1) % p == 0:
                continue
            a = K.a[w]
            cyc = K.cycle(w)
            row = {"w": w, "a": a, "order": p + 1 - a, "T": K.cond_T(a),
                   "scalars": scalars_ok(K, w), "on_cycle": cyc is not None,
                   "cycle": cyc, "sibling_sign": K.sibling_sign(w) if cyc else None,
                   "7|#R": (p + 1 - a) % 7 == 0, "7|#R_twist": (p + 1 + a) % 7 == 0}
            row["candidate"] = bool(row["T"] and row["scalars"] and row["on_cycle"]
                                    and row["sibling_sign"] == -1 and row["7|#R"])
            if row["candidate"] or (row["scalars"] and (row["7|#R"] or row["7|#R_twist"])):
                rows.append(row)
        out["primes"][str(p)] = {"p mod 7": p % 7, "p != +-1 mod 7": p % 7 not in (1, 6),
                                 "candidates": [r["w"] for r in rows if r["candidate"]],
                                 "rows": rows}
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
