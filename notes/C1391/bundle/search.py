#!/usr/bin/env python3
"""Step 1 of C1391: candidate (p, residue) pairs for a nonzero local class modulo l.

For each coefficient prime l in LS (l = 3 mod 4, l >= 23) and each prime p in
[5, PMAX], p != l, p != 1 mod l, list the residues w in F_p with
  w (w + 27) (w - 5) (w + 3) != 0, w != 1, w a nonzero square (rational markings),
  theta = 6/(s - 1) and mu = theta^2 + 3 theta + 9 nonzero at both roots s of X^2 - w,
  s^2 + 3 != 0, R_w nonsingular,
and l | #R_w(F_p), R_w the root model y^2 = x^3 + A x + B of the family.  These are the
necessary conditions of the appendix setting that are cheap to test; smoothness of the
cubic, separability of Phi_s and the incidence open are checked later by the certificate
program.  Cost proxy: p^5 (point-and-tangent-direction line search).  Output: canonical JSON.
"""
import json
import sys

LS = (23, 31, 43, 47)
PMAX = 60


def primes(n):
    return [q for q in range(2, n + 1) if all(q % d for d in range(2, int(q**0.5) + 1))]


def root_curve(t, p):
    d = (t - 5) % p
    A = (-27 * d * d * (t + 3) * (t + 27)) % p
    B = (54 * d**3 * (t + 27) * (t * t + 18 * t - 27)) % p
    return A, B


def count(A, B, p):
    sq = [0] * p
    for y in range(p):
        sq[y * y % p] += 1
    return 1 + sum(sq[(x**3 + A * x + B) % p] for x in range(p))


def cheap_ok(w, p):
    if w * (w + 27) * (w - 5) * (w + 3) % p == 0 or w % p == 1:
        return False
    roots = [s for s in range(p) if s * s % p == w]
    if len(roots) != 2:
        return False
    for s in roots:
        if (s - 1) % p == 0:
            return False
        th = 6 * pow(s - 1, -1, p) % p
        if th == 0 or (th * th + 3 * th + 9) % p == 0 or (s * s + 3) % p == 0:
            return False
    A, B = root_curve(w, p)
    return (4 * A**3 + 27 * B * B) % p != 0


def main():
    out = []
    for p in primes(PMAX):
        if p < 5:
            continue
        for w in range(1, p):
            if not cheap_ok(w, p):
                continue
            n = count(*root_curve(w, p), p)
            for l in LS:
                if p != l and p % l != 1 and n % l == 0:
                    out.append({"ell": l, "p": p, "w": w, "order": n, "trace": p + 1 - n,
                                "s": sorted(s for s in range(p) if s * s % p == w),
                                "cost_p5": p**5})
    out.sort(key=lambda r: (r["cost_p5"], r["ell"], r["w"]))
    json.dump({"ells": LS, "pmax": PMAX, "candidates": out}, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
