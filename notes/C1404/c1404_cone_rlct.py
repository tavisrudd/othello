#!/usr/bin/env python3
"""C1404: thermodynamic estimate of the real log canonical threshold of the vertex quartic.

At a binary vertex s of the Paley conference matrix of order p^2+1 the effective energy on the
soft space K = im(P_+) cap 1^perp (switched frame, dim d = (p^2+1)/2 - 1) is the homogeneous
quartic q(x) = (l/4) |P_-(x o x)|^2.  The vertex Laplace integral converges iff
rho_min := RLCT of q restricted to the unit sphere S^{d-1} exceeds d/4.

Estimator: replica-exchange random-walk Metropolis for pi_beta ∝ exp(-beta*g) on S^{d-1},
g = |P_-(x o x)|^2, and the identity  E_beta[beta*g] -> rho_min  (beta -> infinity;
corrections -(m-1)/log(beta) for multiplicity m).  Labelled computation, not a proof.

Usage: python3 c1404_cone_rlct.py P NR [--sweeps N] [--out FILE]
"""
from __future__ import annotations
import argparse, json, sys
import numpy as np
from c1404_lib import paley, binary_states_bruteforce


def soft_frame(p, nr, state_index=0):
    Ci = paley(p, nr)
    n = len(Ci)
    if p == 3:
        F = binary_states_bruteforce(Ci, p)
        s = F[state_index].astype(float)
    else:  # line-union state: two parallel lines b in {0,1} negative (checked below)
        s = np.ones(n)
        for i in range(p * p):
            if (i % p) < (p - 1) // 2:
                s[i + 1] = -1
        assert (Ci @ s == p * s).all()
    C = Ci.astype(float)
    Ch = s[:, None] * C * s[None, :]
    Pm = (np.eye(n) - Ch / p) / 2
    w, V = np.linalg.eigh(np.eye(n) - Pm - np.ones((n, n)) / n)
    Bk = V[:, w > 0.5]
    Um = np.linalg.svd(Pm)[0][:, : n // 2]
    assert Bk.shape[1] == n // 2 - 1
    return Bk, Um


def run(p, nr, sweeps, chains, seed, beta_max):
    Bk, Um = soft_frame(p, nr)
    d = Bk.shape[1]
    betas = np.exp(np.arange(0.0, np.log(beta_max) + 1e-9, np.log(1.6)))
    R = len(betas)
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(chains, R, d))
    X /= np.linalg.norm(X, axis=2, keepdims=True)
    def g(X):
        x = X @ Bk.T
        y = (x * x) @ Um
        return np.einsum("crk,crk->cr", y, y)
    E = g(X)
    sig = np.tile(0.5 / np.sqrt(betas * d), (chains, 1))
    burn = sweeps // 4
    acc = np.zeros((chains, R)); tot = 0
    sumE = np.zeros((chains, R)); cnt = 0
    swap_acc = np.zeros(R - 1); swap_tot = 0
    ar = np.arange(chains)
    for t in range(sweeps):
        Y = X + sig[:, :, None] * rng.normal(size=X.shape)
        Y /= np.linalg.norm(Y, axis=2, keepdims=True)
        EY = g(Y)
        ok = np.log(rng.random(size=E.shape)) < -betas[None, :] * (EY - E)
        X[ok] = Y[ok]; E[ok] = EY[ok]
        acc += ok; tot += 1
        if t < burn and t % 500 == 499:
            rate = acc / tot
            sig *= np.exp(0.5 * (rate - 0.25)); acc[:] = 0; tot = 0
        if t % 2 == 0:
            for par in (0, 1):
                i = np.arange(par, R - 1, 2)
                dlt = (betas[i + 1] - betas[i])[None, :] * (E[:, i + 1] - E[:, i])
                sw = np.log(rng.random(size=dlt.shape)) < dlt
                c_idx, k_idx = np.nonzero(sw)
                a, b = i[k_idx], i[k_idx] + 1
                X[c_idx, a], X[c_idx, b] = X[c_idx, b].copy(), X[c_idx, a].copy()
                E[c_idx, a], E[c_idx, b] = E[c_idx, b].copy(), E[c_idx, a].copy()
                if t >= burn:
                    np.add.at(swap_acc, i, sw.mean(0)); 
            if t >= burn:
                swap_tot += 1
        if t >= burn:
            sumE += E; cnt += 1
    est = betas[None, :] * sumE / cnt          # per chain
    # kernel-dimension census of the coldest replicas
    def kerdim(xi):
        x = Bk @ xi
        sv = np.linalg.svd(2 * Um.T @ (x[:, None] * Bk), compute_uv=False)
        return int((sv < 0.05).sum()) + (d - len(sv) if len(sv) < d else 0)
    census = {}
    for c in range(chains):
        for r in range(R - 3, R):
            k = kerdim(X[c, r]); census[k] = census.get(k, 0) + 1
    rows = []
    for r in range(R):
        rows.append({"beta": float(f"{betas[r]:.6g}"),
                     "rho_est_mean": round(float(est[:, r].mean()), 4),
                     "rho_est_sd_over_chains": round(float(est[:, r].std(ddof=1)), 4)})
    return {"bundle": "c1404_cone_rlct", "p": p, "nr": nr, "order": p * p + 1, "soft_dim_d": d,
            "integrability_threshold_d_over_4": d / 4, "sweeps": sweeps, "chains": chains, "seed": seed,
            "min_swap_acceptance": round(float((swap_acc / max(swap_tot, 1)).min()), 3),
            "coldest_replica_kernel_dim_census": {str(k): v for k, v in sorted(census.items())},
            "ladder": rows, "role": "labelled Monte Carlo computation; not a proof"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("p", type=int); ap.add_argument("nr", type=int)
    ap.add_argument("--sweeps", type=int, default=400000)
    ap.add_argument("--chains", type=int, default=8)
    ap.add_argument("--seed", type=int, default=20261208)
    ap.add_argument("--beta-max", type=float, default=1e7)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    res = run(a.p, a.nr, a.sweeps, a.chains, a.seed, a.beta_max)
    txt = json.dumps(res, indent=1, sort_keys=True) + "\n"
    if a.out:
        open(a.out, "w").write(txt)
    for row in res["ladder"][::4] + res["ladder"][-1:]:
        print(row)
    print("census", res["coldest_replica_kernel_dim_census"], "min swap acc", res["min_swap_acceptance"])


if __name__ == "__main__":
    sys.exit(main())
