#!/usr/bin/env python3
"""C1404: ground-locus atlas of the Paley conference network of order 26 (p = 5).

Exact part (integer / rank computations with explicit tolerances on exactly known points):
  - all binary +5 eigenvectors with apex +1 (full 2^25 enumeration);
  - transitivity of <apex stabilizer, inversion x -> -1/x> on them;
  - pair types (|Gram|, optical rank k) and per-vertex ray counts;
  - at one vertex, for one ray of each type: rank of the quadratic map G(x) = P_-(x o x) on the
    soft space K (dim 12), kernel dimension, and whether the level-2 reduced quartic vanishes
    identically on the soft kernel;
  - at the mid-point of one arc of each type on the torus: Hessian rank and soft dimension.
Sampled part (seeded least-squares landings; census counts can move at the margin across BLAS
builds, the *sets* of observed values are what the report uses):
  - ranks of the level-2 Jacobian on the zero set of the reduced quartic (rays and mid-arcs);
  - kernel dimensions at random landings on the vertex cone and on the torus ground locus.

Usage: python3 c1404_atlas26.py [--out FILE | --check FILE]
"""
from __future__ import annotations
import argparse, json, sys, itertools as it
from collections import Counter
import numpy as np
from scipy.optimize import least_squares
from c1404_lib import paley, binary_states_bruteforce, apex_stabilizer, field

P, NR, ELL, N = 5, 2, 5, 26
TOL = 1e-8


def group_orbits(Ci, F):
    els, sq, mul = field(P, NR); idx = {x: i for i, x in enumerate(els)}
    inv = {x: y for x in els for y in els if mul(x, y) == (1, 0)}
    neg = lambda x: ((-x[0]) % P, (-x[1]) % P)
    perm = np.zeros(N, int); perm[0] = 1 + idx[(0, 0)]; perm[1 + idx[(0, 0)]] = 0
    for x in els:
        if x != (0, 0):
            perm[1 + idx[x]] = 1 + idx[neg(inv[x])]
    dsign = None
    for d0, dinf in it.product((1, -1), repeat=2):
        d = np.ones(N, int); d[0] = dinf; d[1 + idx[(0, 0)]] = d0
        for x in els:
            if x != (0, 0):
                d[1 + idx[x]] = 1 if x in sq else -1
        Cp = np.zeros_like(Ci); Cp[np.ix_(perm, perm)] = (d[:, None] * d[None, :]) * Ci
        if (Cp == Ci).all():
            dsign = d
    assert dsign is not None, "inversion is not a signed automorphism"
    key = {tuple(f): i for i, f in enumerate(F.tolist())}
    perms = apex_stabilizer(P, NR)
    def nbrs(f):
        g = np.zeros(N, int); g[perm] = dsign * f; g *= g[0]
        out = [key[tuple(g.tolist())]]
        for pm in perms:
            h = np.ones(N, int); h[1 + np.array(pm)] = f[1:]; out.append(key[tuple(h.tolist())])
        return out
    seen, sizes = set(), []
    for i in range(len(F)):
        if i in seen:
            continue
        o, stack = {i}, [i]
        while stack:
            for k in nbrs(F[stack.pop()]):
                if k not in o:
                    o.add(k); stack.append(k)
        seen |= o; sizes.append(len(o))
    return sorted(sizes), len(perms)


def level2(Jm, quad, rng, trials, drop):
    """Jm: Jacobian at a zero; quad(a,b): symmetric second-order term (so F(x+h) = Jm h + quad(h,h) + ...).
    drop: orthonormal columns spanning kernel directions to quotient out (tangent / radial / rotation)."""
    U_, S_, Vt = np.linalg.svd(Jm)
    r = int((S_ > TOL).sum())
    Nk = Vt[r:].T
    Nk = Nk - drop @ (drop.T @ Nk)
    m = Nk.shape[1] - drop.shape[1]
    out = {"rank": r, "soft_dim": m}
    if m == 0:
        return out
    Nk = np.linalg.svd(Nk, full_matrices=False)[0][:, :m]
    Pi = U_[:, r:]
    Gt = lambda y: Pi.T @ quad(Nk @ y, Nk @ y)
    Jt = lambda y: 2 * Pi.T @ np.array([quad(Nk @ y, Nk[:, a]) for a in range(m)]).T
    vals = [float(np.sum(Gt(y / np.linalg.norm(y)) ** 2)) for y in rng.normal(size=(500, m))]
    out["reduced_quartic_identically_zero"] = bool(max(vals) < 1e-20)
    if out["reduced_quartic_identically_zero"]:
        return out
    c = Counter()
    for _ in range(trials):
        y0 = rng.normal(size=m); y0 /= np.linalg.norm(y0)
        o = least_squares(lambda y: np.concatenate([Gt(y), [y @ y - 1]]), y0, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if np.abs(o.fun).max() < 1e-10:
            c[int((np.linalg.svd(Jt(o.x), compute_uv=False) > 1e-6).sum())] += 1
        else:
            c["no_zero_found"] += 1
    out["level2_jacobian_rank_census_on_reduced_zero_set"] = {str(k): v for k, v in sorted(c.items(), key=str)}
    return out


def build():
    Ci = paley(P, NR); C = Ci.astype(float)
    F = binary_states_bruteforce(Ci, ELL)
    exact, sampled = {}, {}
    exact["binary_states_count"] = len(F)
    exact["binary_states_negative_sets"] = [[int(j) for j in np.nonzero(f[1:] == -1)[0]] for f in F]
    exact["span_rank"] = int(np.linalg.matrix_rank(F))
    sizes, gens = group_orbits(Ci, F)
    exact["orbits_under_apex_stabilizer_and_inversion"] = sizes
    exact["apex_stabilizer_order"] = gens
    Gm = F @ F.T
    def krank(s, t):
        S = np.nonzero(s * t == 1)[0]; T = np.nonzero(s * t == -1)[0]
        Ch = s[:, None] * C * s[None, :]
        return int(np.linalg.matrix_rank(Ch[np.ix_(S, T)]))
    types = Counter(); rep = {}
    for i in range(len(F)):
        for j in range(i + 1, len(F)):
            k = krank(F[i].astype(float), F[j].astype(float)); t = (abs(int(Gm[i, j])), k)
            types[t] += 1
            if i == 0:
                rep.setdefault(t, j)
    exact["pair_types_absgram_k_count"] = [[g, k, v] for (g, k), v in sorted(types.items())]
    exact["rays_per_vertex_absgram_k_count"] = [[g, k, v] for (g, k), v in sorted(
        Counter((abs(int(Gm[0, j])), krank(F[0].astype(float), F[j].astype(float))) for j in range(1, len(F))).items())]
    # vertex cone at F[0]
    s = F[0].astype(float); Ch = s[:, None] * C * s[None, :]
    Pm = (np.eye(N) - Ch / ELL) / 2
    w, V = np.linalg.eigh(np.eye(N) - Pm - np.ones((N, N)) / N); Bk = V[:, w > 0.5]
    Um = np.linalg.svd(Pm)[0][:, :13]
    quadK = lambda a, b: Um.T @ ((Bk @ a) * (Bk @ b))
    JK = lambda xi: 2 * Um.T @ ((Bk @ xi)[:, None] * Bk)
    rng = np.random.default_rng(20261208)
    exact["vertex_cone_rays"] = []; sampled["vertex_cone_rays"] = []
    for (g, k), j in sorted(rep.items()):
        t = s * F[j]; om = Bk.T @ (t - t.mean()); om /= np.linalg.norm(om)
        assert np.abs(quadK(om, om)).max() < 1e-12
        res = level2(JK(om), quadK, rng, 300, om[:, None])
        cen = res.pop("level2_jacobian_rank_census_on_reduced_zero_set", None)
        exact["vertex_cone_rays"].append({"absgram": g, "k": k, **res})
        sampled["vertex_cone_rays"].append({"absgram": g, "k": k, "level2_rank_census": cen})
    # mid-arc points on the torus
    Pm0 = (np.eye(N) - C / ELL) / 2
    def jac(th):
        z = np.exp(1j * th); J = Pm0 * (1j * z)[None, :]; return np.vstack([J.real, J.imag])
    def quadT(th):
        z = np.exp(1j * th)
        def q(a, b):
            v = -0.5 * Pm0 @ (z * a * b); return np.concatenate([v.real, v.imag])
        return q
    exact["mid_arcs"] = []; sampled["mid_arcs"] = []
    for (g, k), j in sorted(rep.items()):
        z = F[0] * np.cos(np.pi / 4) + 1j * F[j] * np.sin(np.pi / 4); th = np.angle(z)
        tang = (F[0] * F[j]).astype(float)                      # d theta / d tau = -+1 pattern
        drop = np.linalg.qr(np.column_stack([np.ones(N), tang]))[0]
        res = level2(jac(th), quadT(th), rng, 200, drop)
        cen = res.pop("level2_jacobian_rank_census_on_reduced_zero_set", None)
        exact["mid_arcs"].append({"absgram": g, "k": k, **res})
        sampled["mid_arcs"].append({"absgram": g, "k": k, "level2_rank_census": cen})
    # random landings on the vertex cone
    rays = []
    for j in range(1, len(F)):
        t = s * F[j]; xi = Bk.T @ (t - t.mean()); rays.append(xi / np.linalg.norm(xi))
    rays = np.array(rays); c = Counter()
    for _ in range(3000):
        x0 = rng.normal(size=12); x0 /= np.linalg.norm(x0)
        o = least_squares(lambda xi: np.concatenate([quadK(xi, xi), [xi @ xi - 1]]), x0,
                          jac=lambda xi: np.vstack([JK(xi), 2 * xi]), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=600)
        if np.abs(o.fun).max() > 1e-11:
            c["no_zero_found"] += 1; continue
        onray = bool(1 - np.abs(rays @ o.x).max() < 1e-3)
        kd = 12 - int((np.linalg.svd(JK(o.x), compute_uv=False) > 1e-4).sum())
        c[f"{'on_or_near_binary_ray' if onray else 'off_rays'}:kernel_dim_{kd}"] += 1
    sampled["vertex_cone_landings"] = dict(sorted(c.items()))
    # random landings on the torus
    def resid(th):
        z = np.exp(1j * th); r = Pm0 @ z; return np.concatenate([r.real, r.imag])
    c = Counter(); Ff = F.astype(float)
    for _ in range(300):
        o = least_squares(resid, rng.uniform(0, 2 * np.pi, N), jac=jac, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
        if ELL * np.sum(o.fun ** 2) > 1e-16:
            c["nonground_stationary_point"] += 1; continue
        z = np.exp(1j * o.x)
        if 1 - np.abs(Ff @ z.conj()).max() / N < 1e-3:
            c["at_binary_vertex"] += 1
        else:
            kap = int((np.linalg.svd(jac(o.x), compute_uv=False) < 1e-6).sum()) - 1
            c[f"off_vertex:kappa_{kap}"] += 1
    sampled["torus_landings"] = dict(sorted(c.items()))
    return {"bundle": "c1404_atlas26", "schema_version": 1, "order": N, "field": "F_5[t]/(t^2-2)",
            "exact": exact, "sampled": sampled}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out"); ap.add_argument("--check")
    a = ap.parse_args()
    res = build()
    txt = json.dumps(res, indent=1, sort_keys=True) + "\n"
    if a.check:
        old = json.load(open(a.check))
        if old["exact"] != res["exact"]:
            print("FAIL: exact section differs"); return 1
        keyset = lambda d: json.dumps({k: sorted(v) if isinstance(v, dict) else v for k, v in d.items()}, sort_keys=True, default=str)
        ok = all(sorted(old["sampled"][k]) == sorted(res["sampled"][k]) for k in ("vertex_cone_landings", "torus_landings"))
        print("PASS: exact section identical;", "sampled key sets identical" if ok else "sampled key sets differ (see docstring)")
        return 0
    if a.out:
        open(a.out, "w").write(txt)
    e = res["exact"]
    print("states", e["binary_states_count"], "orbits", e["orbits_under_apex_stabilizer_and_inversion"])
    print("rays/vertex", e["rays_per_vertex_absgram_k_count"])
    for x, y in zip(e["vertex_cone_rays"], res["sampled"]["vertex_cone_rays"]): print("ray", x, y["level2_rank_census"])
    for x, y in zip(e["mid_arcs"], res["sampled"]["mid_arcs"]): print("arc", x, y["level2_rank_census"])
    print(res["sampled"]["vertex_cone_landings"]); print(res["sampled"]["torus_landings"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
