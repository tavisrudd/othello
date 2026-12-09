"""C1404 H3a: targeted search for order-26 ground states with large kernel (sampled, seeded).

H3a asks: is every ground state z of the order-26 Paley network with kappa(z) >= K (K = 6)
a binary vertex or a point of a fully degenerate quadrature arc?  Random Gauss-Newton on F
alone lands on generic (kappa = 3) sheet points, so it cannot find a counterexample.  This
script instead solves F(z) = 0 *and* rank T(z) <= 12 - K simultaneously, where
T(z) = P_- D_{conj(z^2)} restricted to W and kappa + 1 = 13 - rank T, by Levenberg-Marquardt on
the residual [Re F, Im F, w * (K+1 smallest singular values of T)] from seeded random phases.

Every converged landing is classified by the number of distinct values of z^2 (global phase
gauged by z_0 = 1): one value = binary vertex, two values = quadrature arc between binary states
(optical rank k = rank C[S,T] recorded), more = a candidate counterexample to H3a when K = 6.
Sampled evidence only: a search that finds nothing is not a proof.

Replay (from notes/C1404/):
  nix shell --impure --expr 'with import <nixpkgs> {}; python3.withPackages (p: [p.numpy p.scipy])' \
    --command python3 -B c1404_h3a_search.py --kappa 6 --starts 4000 --out c1404_h3a_search_k6.json
"""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")   # one BLAS thread per pool worker
import argparse
import json
import multiprocessing as mp
import numpy as np
from scipy.optimize import least_squares
from c1404_lib import paley

P, NR, ELL = 5, 2, 5
C = paley(P, NR).astype(float)
N = len(C)
w_, V = np.linalg.eigh(C)
BP = V[:, w_ > 0]          # orthonormal basis of W = im P_+ (13 columns)
BM = V[:, w_ < 0]          # orthonormal basis of V_- (13 columns)
assert BP.shape[1] == BM.shape[1] == 13


def zof(t):
    return np.exp(1j * np.concatenate([[0.0], t]))


def T_of(z):
    return BM.T @ (np.conj(z * z)[:, None] * BP)


def residual(t, m, wt):
    z = zof(t)
    f = BM.T @ z
    s = np.linalg.svd(T_of(z), compute_uv=False)
    return np.concatenate([f.real, f.imag, wt * s[-m:]])


def polish(t, m):
    """Smooth second stage: unknowns (t, Y), Y a 13 x m complex frame, residual
    [F, T(z) Y, Y^H Y - I].  The frame removes the nonsmoothness of repeated zero singular values."""
    _, _, vh = np.linalg.svd(T_of(zof(t)))
    Y0 = vh.conj().T[:, -m:]
    nt = len(t)

    def unpack(x):
        Y = (x[nt:nt + 13 * m] + 1j * x[nt + 13 * m:]).reshape(13, m)
        return x[:nt], Y

    iu = np.triu_indices(m)

    def res(x):
        tt, Y = unpack(x)
        z = zof(tt)
        f = BM.T @ z
        TY = T_of(z) @ Y
        G = (Y.conj().T @ Y - np.eye(m))[iu]
        return np.concatenate([f.real, f.imag, TY.real.ravel(), TY.imag.ravel(), G.real, G.imag])

    x0 = np.concatenate([t, Y0.real.ravel(), Y0.imag.ravel()])
    sol = least_squares(res, x0, method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
    return unpack(sol.x)[0]


def kappa(z, tol=1e-7):
    s = np.linalg.svd(T_of(z), compute_uv=False)
    return int(13 - np.sum(s > tol) - 1), s


def classify(z, tol=1e-6):
    w = z * z
    vals = []
    for x in w:
        if not any(abs(x - v) < tol for v in vals):
            vals.append(x)
    info = {"distinct_z2": len(vals)}
    if len(vals) == 2:
        S = np.abs(w - vals[0]) < tol
        k = int(np.linalg.matrix_rank(C[np.ix_(S, ~S)], tol=1e-8))
        info["optical_rank_k"] = k
        info["block_sizes"] = sorted([int(S.sum()), int((~S).sum())])
    return info


def run(args):
    seed, K, wt = args
    rng = np.random.default_rng(seed)
    t0 = rng.uniform(-np.pi, np.pi, N - 1)
    m = K + 1
    sol = least_squares(residual, t0, args=(m, wt), method="lm", xtol=1e-15, ftol=1e-15,
                        gtol=1e-15, max_nfev=20000)
    t = polish(sol.x, m)
    z = zof(t)
    fres = float(np.linalg.norm(BM.T @ z))
    kap, s = kappa(z)
    out = {"seed": seed, "F_residual": fres, "kappa": kap,
           "sigma_tail": [float(x) for x in s[-m - 1:]]}
    out.update(classify(z))
    out["converged"] = bool(fres < 1e-10 and s[-m] < 1e-8)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kappa", type=int, default=6)
    ap.add_argument("--starts", type=int, default=2000)
    ap.add_argument("--weight", type=float, default=1.0)
    ap.add_argument("--seed0", type=int, default=140400)
    ap.add_argument("--procs", type=int, default=16)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    jobs = [(a.seed0 + i, a.kappa, a.weight) for i in range(a.starts)]
    with mp.Pool(a.procs) as pool:
        res = pool.map(run, jobs, chunksize=8)
    conv = [r for r in res if r["converged"]]
    summary = {}
    for r in conv:
        key = f"distinct_z2={r['distinct_z2']}"
        if r["distinct_z2"] == 2:
            key += f",k={r['optical_rank_k']}"
        key += f",kappa={r['kappa']}"
        summary[key] = summary.get(key, 0) + 1
    others = [r for r in conv if r["distinct_z2"] > 2]
    doc = {"schema_version": 1, "bundle": "c1404_h3a_search", "order": N, "kappa_target": a.kappa,
           "weight": a.weight, "seeds": [a.seed0, a.seed0 + a.starts - 1], "starts": a.starts,
           "converged": len(conv), "summary": dict(sorted(summary.items())),
           "candidates_more_than_two_values": others[:50], "all": res,
           "note": "sampled evidence only; classification tolerance 1e-6 on z^2 values"}
    with open(a.out, "w") as fh:
        json.dump(doc, fh, indent=1)
    print(json.dumps({k: doc[k] for k in ("starts", "converged", "summary")}, indent=1))
    print("candidates:", len(others))


if __name__ == "__main__":
    main()
