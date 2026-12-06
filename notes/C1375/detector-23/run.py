#!/usr/bin/env python3
"""C1375 detector-23: independent evaluation of Lambda_23(cl B) (and Lambda_23(cl A)) from the
manuscript formulas.  Writes canonical JSON to stdout (sorted keys, no timestamps/paths).

Pipeline per marking s (theta = 6/(s-1) mod 23, t = s^2):
  1. for each class representative h in {1, h2, h5, h5', h3}: enumerate all hF-fixed lines on the
     reduced Fano surface (F_23-lines on the twist), compare the count with the Lefschetz number;
  2. sigma_{h,i} = sum over those lines of f_{i5}(L) in R_t(F_23), and its log in F_7;
  3. extend sigma to all 60 elements by conjugation, sigma_{khk^-1,i} = sigma_{h,k^-1 i} - sigma_{h,k^-1 5};
  4. evaluate companion Theorem 3.2(3) from scratch (kappa route and l_S route), and also
     8 (5,5,2,0,1) . r from the raw rows;
  5. half trace over +-s, transport by kappa = kappa_0 kappa_w to E (source w).
Controls are listed in README.md.
"""
import json
import sys

from a5 import A5, IDENT, compose, from_oneline, inverse, nfix, order
from detector_la import ELL, DetectorSystem, solve_mod
from geometry import (P, Curve, Degenerate, EdgeEvaluator, GF, Marking, enumerate_lines,
                      fp_points, lift_line, act, sym_tensor, twisted_cubic, cubic_K)

H2, H5, H5P, H3 = (from_oneline(s) for s in ("013254", "024153", "045231", "120534"))
REPS = {"1": IDENT, "h2": H2, "h5": H5, "h5p": H5P, "h3": H3}
HVEC = (5, 5, 2, 0, 1)
RELATION = (1, 3, 3, 3, 0)
FP = GF(P, 1)


def conj(k, h):
    return compose(compose(k, h), inverse(k))


def chi_W(g):
    return nfix(g) - 1


def lefschetz(h, a_p, p=P):
    c1, c2 = chi_W(h), chi_W(compose(h, h))
    a2 = a_p * a_p - 2 * p
    return 1 - a_p * c1 + (a_p * a_p * c1 * c1 - c2 * a2) // 2 - p * a_p * c1 + p * p


class CurveData:
    def __init__(self, A, B):
        self.A, self.B = A, B
        self.pts = fp_points(A, B)
        self.n = len(self.pts)
        self.E = Curve(FP, A, B)
        aff = sorted(pt for pt in self.pts if pt is not None)
        self.GR = None
        for (x, y) in aff:
            Pt = ((x,), (y,))
            if all(self.E.mul(self.n // q, Pt) is not None for q in _primes(self.n)):
                self.GR = Pt
                break
        e = next(e for e in range(self.n) if e % 7 == 1 and e % (self.n // 7) == 0)
        self.e = e
        self.T1 = self.E.mul(e, self.GR)

    def log(self, Pt):
        Q = self.E.mul(self.e, Pt)
        for c in range(7):
            if self.E.mul(c, self.T1) == Q:
                return c
        raise ValueError("log failed")


def _primes(n):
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


def pt_json(Pt):
    return None if Pt is None else [Pt[0][0], Pt[1][0]]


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
    # sanity: each lifted line lies on V and is hF-fixed
    for V1, V2 in lines:
        for (c1, c2) in ((1, 0), (0, 1), (1, 1), (1, 2)):
            pt = [K.add(K.smul(c1, a), K.smul(c2, b)) for a, b in zip(V1, V2)]
            assert cubic_K(K, mk.theta, pt) == K.zero
        for V in (V1, V2):
            hv = act(h, [K.frob(c) for c in V])
            assert hv == V, "lifted vector not fixed by hF"
    return K, keys, lines, npts


def sigma_for(mk, h, cd, sign=1, kscale=1, cache=None):
    if cache is not None and h in cache:
        K, keys, lines, npts = cache[h]
    else:
        K, keys, lines, npts = fixed_lines(mk, h)
        if cache is not None:
            cache[h] = (K, keys, lines, npts)
    mk2 = mk
    if kscale != 1:
        mk2 = Marking(mk.s)
        mk2.k = (mk.k * kscale) % P
        mk2.A = (mk.A * kscale**4) % P
        mk2.B = (mk.B * kscale**6) % P
    ev = EdgeEvaluator(K, mk2, sign=sign)
    sig = []
    for i in range(5):
        tot = None
        for L in lines:
            val = ev.fi5(i, L)
            tot = ev.R.add(tot, val)
        sig.append(to_fp(K, tot))
    return {"lines": len(lines), "fp_points": npts, "sigma": sig, "stats": dict(ev.stats)}


def logsig_all(rep_logs):
    """Extend {rep: 5-vector} to all 60 elements; check every conjugating k agrees."""
    out, conflicts = {}, 0
    for name, h in REPS.items():
        for k in A5:
            g = conj(k, h)
            ki = inverse(k)
            vec = [0] * 6
            src = list(rep_logs[name]) + [0]
            vec = [(src[ki[i]] - src[ki[5]]) % ELL for i in range(5)]
            if g in out and out[g] != vec:
                conflicts += 1
            out.setdefault(g, vec)
    assert len(out) == 60
    return out, conflicts


def raw_rows(rep_logs):
    s2, s5, s5p, s3 = rep_logs["h2"], rep_logs["h5"], rep_logs["h5p"], rep_logs["h3"]
    shapes_ok = (s2[0] == s2[1] and s2[2] == s2[3] and s2[4] == 0 and s5[1:] == [0, 0, 0, 0]
                 and s5p[1:] == [0, 0, 0, 0] and s3[0] == s3[1] == s3[2] and s3[3:] == [0, 0]
                 and rep_logs["1"] == [0, 0, 0, 0, 0])
    r = [s2[0], s2[2], s5[0], s5p[0], s3[0]]
    return r, shapes_ok


def shape_logs(r):
    return {"1": [0] * 5, "h2": [r[0], r[0], r[1], r[1], 0], "h5": [r[2], 0, 0, 0, 0],
            "h5p": [r[3], 0, 0, 0, 0], "h3": [r[4], r[4], r[4], 0, 0]}


def run_marking(mk, cd, ds, cache):
    res = {"admissibility": mk.admissibility(), "reps": {}}
    rep_logs = {}
    a_p = P + 1 - cd.n
    for name, h in REPS.items():
        out = sigma_for(mk, h, cd, cache=cache)
        logs = [cd.log(Pt) for Pt in out["sigma"]]
        rep_logs[name] = logs
        res["reps"][name] = {
            "perm": "".join(map(str, h)), "order": order(h),
            "fixed_lines": out["lines"], "lefschetz": lefschetz(h, a_p),
            "sigma": [pt_json(Pt) for Pt in out["sigma"]], "log_sigma": logs,
            "edge_eval_stats": out["stats"],
        }
    r, shapes_ok = raw_rows(rep_logs)
    allg, conflicts = logsig_all(rep_logs)
    ev = ds.evaluate(allg)
    res.update({
        "raw_row": r, "shapes_ok": shapes_ok, "conjugation_conflicts": conflicts,
        "value_raw_row": (8 * sum(a * b for a, b in zip(HVEC, r))) % ELL,
        "relation_r1+3r2+3r3+3r4": sum(a * b for a, b in zip(RELATION, r)) % ELL,
        "value_theorem_kappa": ev["value_kappa"], "value_theorem_lS": ev["value_lS"],
        "lS_consistent": ev["lS_system_consistent"],
        "lS": ev["lS"],
    })
    return res, rep_logs, allg


def derived_hvector(ds):
    """The linear functional r -> 8 sum kappa b (with sigma extended by conjugation from the
    shape vectors), evaluated on unit vectors: our own detector vector 8 h_p."""
    vals = []
    for k in range(5):
        r = [1 if j == k else 0 for j in range(5)]
        allg, _ = logsig_all(shape_logs(r))
        vals.append(ds.evaluate(allg)["value_kappa"])
    return vals


def main():
    ds = DetectorSystem(P)
    keys, kap, rk = ds.kappa_solution()
    out = {"p": P, "ell": ELL,
           "detector_system": {"dim_L": ds.dimL, "rank_m": ds.m_rank(),
                               "D_in_span": kap is not None, "D_on_L_basis": [int(v) for v in ds.Dvec]}}
    eightH = derived_hvector(ds)
    inv8 = pow(8, -1, ELL)
    ours = [(v * inv8) % ELL for v in eightH]
    diff = [(a - b) % ELL for a, b in zip(ours, HVEC)]
    # is diff a multiple of the relation vector?
    mult = next((c for c in range(ELL) if all((c * rv - d) % ELL == 0 for rv, d in zip(RELATION, diff))), None)
    out["detector_vector"] = {"derived_h": ours, "manuscript_h": list(HVEC),
                              "difference": diff, "difference_is_multiple_of_relation": mult is not None,
                              "multiple": mult}

    sources = {"w": (3, -3), "z": (9, -9)}
    results, store = {}, {}
    for src, marks in sources.items():
        for s in marks:
            mk = Marking(s)
            cd = CurveData(mk.A, mk.B)
            cache = {}
            res, rep_logs, allg = run_marking(mk, cd, ds, cache)
            res["curve"] = {"A": cd.A, "B": cd.B, "order": cd.n, "G_R": pt_json(cd.GR),
                            "T1": pt_json(cd.T1), "e": cd.e}
            results["%s:s=%d" % (src, s % P)] = res
            store[(src, s)] = (mk, cd, cache, rep_logs, allg)
    out["markings"] = results

    # ---- transport for B (source w): kappa = kappa_0 o kappa_w on E(F_23)
    mk, cd, _, _, _ = store[("w", 3)]
    c = (-21 * pow(11, -1, P)) % P
    ci2, ci3 = pow(c * c, -1, P), pow(c**3, -1, P)
    i576, i13824 = pow(576, -1, P), pow(13824, -1, P)

    def kappa(Pt):
        x, y = Pt[0][0], Pt[1][0]
        x1, y1 = (x * ci2) % P, (y * ci3) % P
        return (((x1 + 192) * i576) % P,), ((y1 * i13824) % P,)

    # E: y^2 = x^3 - x^2 - 77x + 289 (long form); check kappa(T1) lies on it
    kT1 = kappa(cd.T1)
    xk, yk = kT1[0][0], kT1[1][0]
    on_E = (yk * yk - (xk**3 - xk * xk - 77 * xk + 289)) % P == 0
    # E(F_23) arithmetic: move to short form x = X + 1/3 to reuse Curve
    third = pow(3, -1, P)
    # y^2 = (X+1/3)^3 - (X+1/3)^2 - 77(X+1/3) + 289
    a2, a4, a6 = -1, -77, 289
    As = (a4 - a2 * a2 * third) % P
    Bs = (a6 - a2 * a4 * third + 2 * a2**3 * pow(27, -1, P)) % P
    Es = Curve(FP, As, Bs)

    def to_s(Pt):
        return ((Pt[0][0] - (-a2 * third)) % P,), Pt[1]

    def from_s(Pt):
        return None if Pt is None else (((Pt[0][0] + (-a2 * third)) % P,), Pt[1])

    vw = [results["w:s=%d" % (s % P)]["value_theorem_kappa"] for s in (3, -3)]
    half = pow(2, -1, ELL)
    root_log = ((vw[0] + vw[1]) * half) % ELL
    # Theorem 3.2(2) with deg kappa = 1: lambda(B) = kappa(root_log * T1)
    lamB_s = Es.mul(root_log, to_s(kT1))
    lamB = from_s(lamB_s)
    nE = len([1 for x in range(P) for y in range(P) if (y * y - (x**3 - x * x - 77 * x + 289)) % P == 0]) + 1
    # G_p for E: lexicographically first affine point of order 7
    G7 = None
    for x in range(P):
        for y in range(P):
            if (y * y - (x**3 - x * x - 77 * x + 289)) % P == 0:
                Q = to_s(((x,), (y,)))
                if Q is not None and Es.mul(7, Q) is None and G7 is None:
                    G7 = ((x,), (y,))
    out["transport_B"] = {"c_mod_23": c, "kappa_T1": [xk, yk], "kappa_T1_on_E": on_E,
                          "root_log_half_trace": root_log, "Lambda23_B": None if lamB is None else [lamB[0][0], lamB[1][0]],
                          "E_order": nE, "G_23": [G7[0][0], G7[1][0]],
                          "Lambda23_B_order7_nonzero": lamB is not None and Es.mul(7, lamB_s) is None}
    vz = [results["z:s=%d" % (s % P)]["value_theorem_kappa"] for s in (9, -9)]
    out["Lambda23_A_root_log"] = ((vz[0] + vz[1]) * half) % ELL

    # ---- controls
    ctrl = {}
    mk, cd, cache, rep_logs, allg = store[("w", 3)]
    # C1: repeated-label star and permuted star via the l_S route
    ctrl["C1_repeated_star_f05f05f25f35f45"] = ds.star_value(allg, [(0, 5), (0, 5), (2, 5), (3, 5), (4, 5)])
    ctrl["C1b_swapped_star_f15f05f25f35f45"] = ds.star_value(allg, [(1, 5), (0, 5), (2, 5), (3, 5), (4, 5)])
    ctrl["C1c_standard_star"] = ds.star_value(allg, [(k, 5) for k in range(5)])
    # C2: [-1] o f, i.e. rho with the opposite sign, full recomputation of the edge maps
    neg = {}
    for s in (3, -3):
        mkx, cdx, cachex, _, _ = store[("w", s)]
        logs = {name: [cdx.log(Pt) for Pt in sigma_for(mkx, h, cdx, sign=-1, cache=cachex)["sigma"]]
                for name, h in REPS.items()}
        ag, _ = logsig_all(logs)
        v = ds.evaluate(ag)["value_kappa"]
        vpos = results["w:s=%d" % (s % P)]["value_theorem_kappa"]
        neg["s=%d" % (s % P)] = {"value_sign_flipped": v, "value": vpos,
                                 "negates": (v + vpos) % ELL == 0, "symmetric_sum": (v + vpos) % ELL}
    ctrl["C2_minus_one_sign_flip"] = neg
    ctrl["C2b_plus_minus_s_agree"] = {"w": vw, "z": vz, "agree": vw[0] == vw[1] and vz[0] == vz[1]}
    # C3a: change of class representative: direct enumeration for a conjugate of each rep
    rep_change = {}
    for name, h in REPS.items():
        if name == "1":
            continue
        # first k (in sorted order) whose conjugate differs from h and from its own index-7 choice
        k0 = next(k for k in sorted(A5)[7:] if conj(k, h) != h)
        g = conj(k0, h)
        direct = [cd.log(Pt) for Pt in sigma_for(mk, g, cd)["sigma"]]
        predicted = allg[g]
        rep_change[name] = {"conjugate": "".join(map(str, g)), "conjugator": "".join(map(str, k0)), "direct": direct,
                            "predicted": predicted, "match": direct == predicted}
    ctrl["C3a_class_representative_change"] = rep_change
    # C3b: change of spanning vectors of each line (random invertible F_p change of basis)
    import random
    rng = random.Random(1375)
    mism, tested = 0, 0
    for name, h in REPS.items():
        K, keys, lines, _ = cache[h]
        ev = EdgeEvaluator(K, mk)
        for L in rng.sample(lines, 8):
            while True:
                a, b, c_, d = (rng.randrange(P) for _ in range(4))
                if (a * d - b * c_) % P:
                    break
            L2 = [[K.add(K.smul(a, x), K.smul(b, y)) for x, y in zip(*L)],
                  [K.add(K.smul(c_, x), K.smul(d, y)) for x, y in zip(*L)]]
            for i in range(5):
                tested += 1
                if ev.fi5(i, L) != ev.fi5(i, L2):
                    mism += 1
    ctrl["C3b_line_basis_change"] = {"evaluations": tested, "mismatches": mism}
    # C3c: Weierstrass rescaling of R by u = 5: (x,y) -> (u^2 x, u^3 y); logs w.r.t. image of T1
    u = 5
    cd_u = CurveData((cd.A * u**4) % P, (cd.B * u**6) % P)
    T1u = ((cd.T1[0][0] * u * u % P,), (cd.T1[1][0] * u**3 % P,))
    logs_u = {}
    for name, h in REPS.items():
        sig = sigma_for(mk, h, cd, kscale=u, cache=cache)["sigma"]
        row = []
        for Pt in sig:
            Q = cd_u.E.mul(cd.e, Pt)
            row.append(next(cc for cc in range(7) if cd_u.E.mul(cc, T1u) == Q))
        logs_u[name] = row
    ag_u, _ = logsig_all(logs_u)
    ctrl["C3c_weierstrass_rescaling_u5"] = {"logs_match": logs_u == rep_logs,
                                            "value": ds.evaluate(ag_u)["value_kappa"]}
    # C3d: generator change G -> 2G multiplies all logs by 1/2: value scales by 4 (still nonzero)
    ctrl["C3d_generator_change_2T1"] = {"value": (results["w:s=3"]["value_theorem_kappa"] * pow(2, -1, ELL)) % ELL,
                                        "note": "logs w.r.t. 2*T1 are half the logs w.r.t. T1; value is linear in logs"}
    # C4: model change of the edge evaluation: every f_{i5} by the triangle route f_ij + f_j5
    tri_logs, tri_fallback, tri_unavailable = {}, 0, 0
    route_j = lambda i: (i + 1) % 5
    for name, h in REPS.items():
        K, keys, lines, _ = cache[h]
        ev = EdgeEvaluator(K, mk)
        evs_tri = ev
        row = []
        for i in range(5):
            tot = None
            for L in lines:
                try:
                    val = ev.fi5(i, L, route=("tri", route_j(i)))
                except Degenerate:
                    val = ev.fi5(i, L)  # no triangle route on this line: direct route, counted
                    tri_unavailable += 1
                tot = ev.R.add(tot, val)
            row.append(cd.log(to_fp(K, tot)))
        tri_logs[name] = row
        tri_fallback += evs_tri.stats.get("tri_fallback", 0)
    ag_t, _ = logsig_all(tri_logs)
    ctrl["C4_triangle_route_model_change"] = {"logs_match": tri_logs == rep_logs, "tri_fallbacks": tri_fallback, "tri_unavailable_direct_used": tri_unavailable,
                                              "value": ds.evaluate(ag_t)["value_kappa"]}
    # C4b: triangle relation f_ij + f_jk + f_ki = O pointwise on sample lines (all triples)
    bad, tested = 0, 0
    for name, h in REPS.items():
        K, keys, lines, _ = cache[h]
        ev = EdgeEvaluator(K, mk)
        for L in rng.sample(lines, 4):
            for (i, j, k) in ((0, 1, 2), (1, 3, 5), (2, 4, 5), (0, 3, 4)):
                try:
                    tot = ev.R.add(ev.R.add(ev.fij(i, j, L), ev.fij(j, k, L)), ev.fij(k, i, L))
                except Degenerate:
                    continue
                tested += 1
                bad += tot is not None
    ctrl["C4b_triangle_relation_pointwise"] = {"tests": tested, "failures": bad}
    out["controls"] = ctrl
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
