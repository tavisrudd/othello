#!/usr/bin/env python3
"""Nonvanishing of the local class modulo a coefficient prime l at a good residue with
rational markings (C1391).

Usage:  python3 -s cert.py P ELL W  > out.json      (exit status 0 iff every check passes)

This generalizes papers/sym5-griffiths-density/verification/detector-23/certificate.py from
(p, l, w) = (23, 7, 9) to a residue w in F_p with rational markings, a coefficient prime
l >= 7 with p != l, p != 1 mod l and l | #R_w(F_p).  The modules a5.py, gf.py, geometry.py
and detector_la.py are byte copies of detector-23 except that p and l are read from the
environment (CERT_P, CERT_ELL), which this program sets from its arguments.

Printed (canonical JSON, sorted keys):
  setting          p, l, w, #R_w(F_p), the multiplicative order of p mod l, and the checks
                   l | #R, l^2 does not divide #R, p != 1 mod l;
  linear_algebra   rank of I_0 over F_l (45 = nondegenerate), dim L, rank of the forms
                   m_{g,i} on L, whether D lies in their span;
  markings         for each root s of X^2 = w: the scalar conditions of a good residue,
                   smoothness of V_s (Groebner basis of the partials over F_p), the number of
                   F_p-lines in the incidence open, and for each class representative h the
                   number of hF-fixed lines and its Lefschetz number, the routes used for
                   f_{i5}(L), the agreement of all defined direct routes, log sigma_{h,i};
                   conjugation conflicts of the extension of sigma to A_5, consistency of the
                   300 equations m_{g,i}(l) = b_{g,i}, and N_s = sum v_{g,i} b_{g,i} for one
                   solution v of sum v_{g,i} m_{g,i} = D on L;
  theta            (c N_s + c' N_{-s}) / 10 mod l for c, c' in the set {4^k : k = -1..3} of
                   possible values of gamma_s^2 (c_s = +-2^j, j <= 4, gamma_s = c_s/2), and the
                   value at c = c' (Lemma cert-c-constant(3) of sym5-griffiths-density).
"""
import json
import os
import sys


def setup():
    p, ell, w = (int(a) for a in sys.argv[1:4])
    os.environ["CERT_P"], os.environ["CERT_ELL"] = str(p), str(ell)
    return p, ell, w


P_, ELL_, W_ = setup()

import sympy as sp  # noqa: E402

from a5 import A5, IDENT, ORBIT_O, compose, from_oneline, inverse, nfix, order  # noqa: E402
from detector_la import ELL, DetectorSystem, I0_matrix, nullspace_mod, solve_mod  # noqa: E402
from geometry import (EDGE_G, P, Curve, Degenerate, EdgeEvaluator, GF, Marking, act,  # noqa: E402
                      cubic_K, enumerate_lines, fp_points, lift_line, sym_tensor, twisted_cubic)

assert (P, ELL) == (P_, ELL_)

H2, H5, H5P, H3 = (from_oneline(s) for s in ("013254", "024153", "045231", "120534"))
REPS = {"1": IDENT, "h2": H2, "h5": H5, "h5p": H5P, "h3": H3}
FP = GF(P, 1)
REASONS = {"meets l0": "meets_l0", "tangent to Q0": "tangent_to_Q0",
           "Q0 point with L_w = 0 (D at infinity)": "Lw_zero"}


def conj(k, h):
    return compose(compose(k, h), inverse(k))


def lefschetz(h, a_p, p=P):
    """#Fix(hF) on the Fano surface from H^1 = W (x) H^1(R), H^2 = wedge^2 H^1, H^3 = H^1(-1)."""
    c1, c2 = nfix(h) - 1, nfix(compose(h, h)) - 1
    a2 = a_p * a_p - 2 * p
    return 1 - a_p * c1 + (a_p * a_p * c1 * c1 - c2 * a2) // 2 - p * a_p * c1 + p * p


def prime_factors(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


class CurveData:
    """R(F_p) with a nonzero homomorphism chi: R(F_p) -> F_l.  With n = #R(F_p) = l m,
    gcd(l, m) = 1, e the integer in [0, n) with e = 1 mod l and e = 0 mod m (so that
    Q -> e Q projects onto the l-part), G the lexicographically first affine point with
    e G != O, and T = e G, of order l: chi(Q) = c when e Q = c T."""

    def __init__(self, A, B):
        self.pts = fp_points(A, B)
        self.n = len(self.pts)
        assert self.n % ELL == 0 and (self.n // ELL) % ELL != 0
        self.E = Curve(FP, A, B)
        m = self.n // ELL
        self.e = next(e for e in range(self.n) if e % ELL == 1 and e % m == 0)
        self.T = None
        for (x, y) in sorted(pt for pt in self.pts if pt is not None):
            Q = self.E.mul(self.e, ((x,), (y,)))
            if Q is not None:
                self.G, self.T = ((x,), (y,)), Q
                break
        assert self.T is not None and self.E.mul(ELL, self.T) is None
        self.table = {}
        cur = None
        for c in range(ELL):
            self.table[cur] = c
            cur = self.E.add(cur, self.T)
        assert cur is None and len(self.table) == ELL

    def log(self, Pt):
        return self.table[self.E.mul(self.e, Pt)]


def to_fp(K, Pt):
    if Pt is None:
        return None
    assert K.is_prime_field(Pt[0]) and K.is_prime_field(Pt[1]), "sigma not F_p-rational"
    return ((Pt[0][0],), (Pt[1][0],))


def fixed_lines(mk, h):
    K = GF(P, 2 * order(h))
    Bp, coeffs = twisted_cubic(K, mk.theta, h)
    keys, npts = enumerate_lines(sym_tensor(coeffs))
    lines = [lift_line(K, Bp, key) for key in keys]
    for V1, V2 in lines:
        for (c1, c2) in ((1, 0), (0, 1), (1, 1), (1, 2)):
            pt = [K.add(K.smul(c1, a), K.smul(c2, b)) for a, b in zip(V1, V2)]
            assert cubic_K(K, mk.theta, pt) == K.zero
        for V in (V1, V2):
            assert act(h, [K.frob(c) for c in V]) == V, "lifted vector not fixed by hF"
    return K, lines


class Routes:
    """Same route order and bookkeeping as detector-23/certificate.py."""

    def __init__(self, K, mk):
        self.ev = EdgeEvaluator(K, mk)
        self.R = self.ev.R
        self.used = {k: 0 for k in ("direct_1", "direct_2", "reversed_1", "reversed_2", "triangle")}
        self.reasons = {v: 0 for v in REASONS.values()}
        self.comparisons = self.mismatches = 0

    def candidates(self, i, j, L):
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


def smooth(theta):
    """V_theta smooth over the algebraic closure of F_p: the reduced grevlex Groebner basis
    of the five partials on P(H) contains a pure power of every variable (as smoothness.py)."""
    Xs = sp.symbols("X0:5")
    X = list(Xs) + [-sum(Xs)]
    G = sum(c**3 for c in X) + theta * sum(X[i] * X[j] * X[k] for (i, j, k) in ORBIT_O)
    parts = [sp.Poly(sp.diff(G, v), *Xs, modulus=P) for v in Xs]
    gb = sp.groebner([q.as_expr() for q in parts], *Xs, modulus=P, order="grevlex")
    pure = set()
    for g in gb.exprs:
        lm = sp.Poly(g, *Xs, modulus=P).monoms(order="grevlex")[0]
        nz = [i for i, e in enumerate(lm) if e]
        if len(nz) == 1:
            pure.add(nz[0])
    return len(pure) == 5


def logsig_all(rep_logs):
    out, conflicts = {}, 0
    for name, h in REPS.items():
        for k in A5:
            g = conj(k, h)
            ki = inverse(k)
            src = list(rep_logs[name]) + [0]
            vec = [(src[ki[i]] - src[ki[5]]) % ELL for i in range(5)]
            if g in out and out[g] != vec:
                conflicts += 1
            out.setdefault(g, vec)
    assert len(out) == 60
    return out, conflicts


def main():
    w = W_ % P
    roots = sorted(s for s in range(P) if s * s % P == w)
    assert len(roots) == 2, "markings must be rational"
    A0, B0 = Marking(roots[0]).A, Marking(roots[0]).B
    npts = len(fp_points(A0, B0))
    ordp = next(k for k in range(1, ELL) if pow(P, k, ELL) == 1)
    setting = {"p": P, "ell": ELL, "w": w, "order_R": npts, "trace": P + 1 - npts,
               "ord_p_mod_ell": ordp,
               "ok": bool(ELL >= 7 and P >= 5 and P != ELL and P % ELL != 1
                          and npts % ELL == 0 and (npts // ELL) % ELL != 0)}

    ds = DetectorSystem(P)
    keys = sorted(ds.m.keys())
    A = [[int(ds.m[k][r]) for k in keys] for r in range(ds.dimL)]
    kap, _ = solve_mod(A, [int(v) for v in ds.Dvec])
    la = {"I0_rank": 45 - len(nullspace_mod(I0_matrix().tolist(), 45)), "dim_L": ds.dimL,
          "rank_m": ds.m_rank(), "D_in_span": kap is not None}
    out = {"setting": setting, "linear_algebra": la, "markings": {}}
    N = {}
    for s in roots:
        mk = Marking(s)
        assert (mk.A, mk.B) == (A0, B0)
        cd = CurveData(mk.A, mk.B)
        res = {"conditions": mk.admissibility(), "smooth": smooth(mk.theta), "classes": {}}
        logs = {}
        for name, h in REPS.items():
            K, lines = fixed_lines(mk, h)
            rt = Routes(K, mk)
            row = []
            for i in range(5):
                tot = None
                for L in lines:
                    tot = rt.R.add(tot, rt.fi5(i, L))
                row.append(cd.log(to_fp(K, tot)))
            logs[name] = row
            res["classes"][name] = {
                "fixed_lines": len(lines), "lefschetz": lefschetz(h, setting["trace"]),
                "log_sigma": row, "routes": rt.used, "undefined": rt.reasons,
                "direct_route_agreement": {"comparisons": rt.comparisons,
                                           "mismatches": rt.mismatches}}
            if name == "1":
                res["incidence_open_Fp_lines"] = incidence_open_count(K, mk, lines)
        allg, conflicts = logsig_all(logs)
        b = ds.b_vector(allg)
        lS, _ = solve_mod([list(map(int, ds.m[k])) for k in keys], [b[k] for k in keys])
        N[s] = None if kap is None else sum(kk * b[k] for kk, k in zip(kap, keys)) % ELL
        res.update({"conjugation_conflicts": conflicts, "system_consistent": lS is not None,
                    "equations": len(keys), "N": N[s]})
        out["markings"]["s=%d" % s] = res
    s1, s2 = roots
    gam = sorted({pow(4, k, ELL) for k in range(4)} | {pow(4, -1, ELL)})
    inv10 = pow(10, -1, ELL)
    table = {"(%d,%d)" % (c1, c2): (inv10 * (c1 * N[s1] + c2 * N[s2])) % ELL
             for c1 in gam for c2 in gam} if kap is not None else {}
    out["theta"] = {"gamma2_candidates": gam, "values": table,
                    "all_nonzero": bool(table) and all(table.values()),
                    "equal_gamma_value_over_gamma2": None if kap is None
                    else (inv10 * (N[s1] + N[s2])) % ELL}
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")
    ok = (setting["ok"] and la == {"I0_rank": 45, "dim_L": 3, "rank_m": la["rank_m"],
                                   "D_in_span": True}
          and out["theta"]["equal_gamma_value_over_gamma2"]
          and out["theta"]["all_nonzero"]
          and all(m["system_consistent"] and m["conditions"]["ok"] and m["smooth"]
                  and m["incidence_open_Fp_lines"] and m["conjugation_conflicts"] == 0
                  and all(c["fixed_lines"] == c["lefschetz"]
                          and not c["direct_route_agreement"]["mismatches"]
                          for c in m["classes"].values())
                  for m in out["markings"].values()))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
