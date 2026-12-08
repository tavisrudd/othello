#!/usr/bin/env python3
"""C1404: isolated critical points of the order-ten conference energy and the unit test.

Part 1 (sampled census): seeded Newton searches on T^10/S^1 for nondegenerate critical points;
classes by (energy, Morse index).  A census by sampling is not a completeness proof.
Part 2 (unit test of Conjecture U): for one representative of each class with E < 0, refine to
100+ digits, identify the minimal polynomial of c_j = 2 cos(theta_j - theta_0) = z_j/z_0 + z_0/z_j
by PSLQ (mpmath.findpoly), and test irreducibility (SymPy).  z_j/z_0 is an algebraic unit iff c_j
is an algebraic integer, i.e. iff its primitive irreducible polynomial is monic.
The identifications are numerical (residuals recorded); they are not symbolic proofs.

Usage: python3 c1404_crit10.py [--starts N] [--out FILE]
"""
from __future__ import annotations
import argparse, json, sys
from collections import Counter
import numpy as np, mpmath as mp, sympy as sp
from scipy.optimize import fsolve
from c1404_lib import paley

N = 10


def census(C, starts, seed):
    Cf = C.astype(float)
    grad = lambda th: -np.imag(np.conj(np.exp(1j * th)) * (Cf @ np.exp(1j * th)))
    def hess(th):
        D = np.cos(th[:, None] - th[None, :]) * Cf
        return np.diag(D.sum(1)) - D
    E = lambda th: -0.5 * float(np.real(np.vdot(np.exp(1j * th), Cf @ np.exp(1j * th))))
    rng = np.random.default_rng(seed); found = {}
    for _ in range(starts):
        x, info, ier, msg = fsolve(lambda x: grad(np.concatenate([[0], x]))[1:], rng.uniform(0, 2 * np.pi, N - 1),
                                   fprime=lambda x: hess(np.concatenate([[0], x]))[1:, 1:], full_output=True, xtol=1e-13)
        th = np.concatenate([[0], x])
        if ier != 1 or np.abs(grad(th)).max() > 1e-10:
            continue
        ev = np.linalg.eigvalsh(hess(th))
        if int((np.abs(ev) < 1e-7).sum()) > 1:
            continue
        z = np.exp(1j * th)
        found[tuple(np.round(np.concatenate([z.real, z.imag]), 6) + 0.0)] = th
    cls = Counter(); reps = {}
    for th in found.values():
        ev = np.linalg.eigvalsh(hess(th)); key = (round(E(th), 5), int((ev < -1e-7).sum()))
        cls[key] += 1; reps.setdefault(key, th)
    return cls, reps


def unit_test(C, th):
    mp.mp.dps = 110
    def f(*x):
        t = [mp.mpf(0)] + list(x)
        return [sum(int(C[j, k]) * mp.sin(t[j] - t[k]) for k in range(N)) for j in range(1, N)]
    sol = mp.findroot(f, [mp.mpf(float(v)) for v in th[1:] - th[0]], tol=mp.mpf(10) ** -100, maxsteps=80)
    t = [mp.mpf(0)] + list(sol)
    X = sp.symbols("X"); polys = {}
    for j in range(1, N):
        v = 2 * mp.cos(t[j])
        if abs(v) < mp.mpf(10) ** -60:
            polys["X"] = {"residual_log10": None, "monic": True}; continue
        pol = None
        for deg in range(1, 9):
            pol = mp.findpoly(v, deg, maxcoeff=10 ** 4, tol=mp.mpf(10) ** -60)
            if pol: break
        if pol is None:
            polys[f"unidentified_{j}"] = {"monic": None}; continue
        if pol[0] < 0: pol = [-c for c in pol]
        P = sp.Poly(pol, X); fac = sp.factor_list(P.as_expr())[1]
        irreducible = len(fac) == 1 and fac[0][1] == 1
        polys[str(P.as_expr())] = {"irreducible": bool(irreducible), "monic": bool(pol[0] == 1),
                                   "residual_log10": int(mp.floor(mp.log10(abs(mp.polyval(pol, v)) + mp.mpf(10) ** -200)))}
    return polys


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--starts", type=int, default=20000); ap.add_argument("--out")
    a = ap.parse_args()
    C = paley(3, 2)
    cls, reps = census(C, a.starts, 20261208)
    res = {"bundle": "c1404_crit10", "schema_version": 1, "order": N, "starts": a.starts, "seed": 20261208,
           "census_energy_index_count": [[e, i, v] for (e, i), v in sorted(cls.items())],
           "local_minima_found_off_ground_locus": sum(v for (e, i), v in cls.items() if i == 0),
           "unit_test": {}}
    done = set()
    for (e, i), th in sorted(reps.items()):
        if e < 0 and e not in done:
            done.add(e)
            polys = unit_test(C, th)
            res["unit_test"][f"{e:.5f}"] = {"min_polys_of_2cos": polys,
                                           "all_units": (None if any(v["monic"] is None for v in polys.values())
                                                         else all(v["monic"] for v in polys.values()))}
    if a.out:
        open(a.out, "w").write(json.dumps(res, indent=1, sort_keys=True) + "\n")
    print("classes", res["census_energy_index_count"][:8], "minima off ground:", res["local_minima_found_off_ground_locus"])
    for e, v in res["unit_test"].items(): print(e, "all units:", v["all_units"], [k for k, w in v["min_polys_of_2cos"].items() if not w["monic"]])
    return 0


if __name__ == "__main__":
    sys.exit(main())
