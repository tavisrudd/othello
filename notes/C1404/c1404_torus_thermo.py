#!/usr/bin/env python3
"""C1404: global thermodynamic estimate of the Laplace exponent lambda_min on the phase torus.

U(theta) = l |P_- z|^2, z = exp(i theta), for the Paley conference matrix of order p^2+1.
Identity: d log Z / d log eps = E_eps[U/eps] -> lambda_min as eps -> 0, where
Z(eps) = int exp(-U/eps) ~ C eps^lambda_min (log 1/eps)^(m-1) on the quotient torus.
(The free rotation contributes nothing: U is rotation invariant.)

Replica-exchange random-walk Metropolis over a geometric eps-ladder. Also reports, for the
coldest replicas, the overlap max_s |<s,z>|/n with the binary +l states (1 = at a vertex).
Labelled computation, not a proof.

Usage: python3 c1404_torus_thermo.py P NR [--sweeps N] [--eps-min E] [--out FILE]
"""
from __future__ import annotations
import argparse, json, sys
import numpy as np
from c1404_lib import paley, binary_states_bruteforce


def run(p, nr, sweeps, chains, seed, eps_min):
    Ci = paley(p, nr); n = len(Ci)
    Pm = (np.eye(n) - Ci / p) / 2
    eps = np.exp(np.arange(np.log(2.0), np.log(eps_min) - 1e-9, -np.log(1.35)))
    R = len(eps)
    rng = np.random.default_rng(seed)
    TH = rng.uniform(0, 2 * np.pi, size=(chains, R, n))
    def U(TH):
        z = np.exp(1j * TH)
        y = z @ Pm
        return p * np.einsum("crk,crk->cr", y, y.conj()).real
    E = U(TH)
    sig = np.tile(0.4 * np.sqrt(eps / n), (chains, 1))
    burn = sweeps // 4
    acc = np.zeros((chains, R)); tot = 0
    sumE = np.zeros((chains, R)); cnt = 0
    for t in range(sweeps):
        Y = TH + sig[:, :, None] * rng.normal(size=TH.shape)
        EY = U(Y)
        ok = np.log(rng.random(size=E.shape)) < -(EY - E) / eps[None, :]
        TH[ok] = Y[ok]; E[ok] = EY[ok]
        acc += ok; tot += 1
        if t < burn and t % 500 == 499:
            sig *= np.exp(0.5 * (acc / tot - 0.25)); acc[:] = 0; tot = 0
        if t % 2 == 0:
            for par in (0, 1):
                i = np.arange(par, R - 1, 2)
                dlt = (1 / eps[i + 1] - 1 / eps[i])[None, :] * (E[:, i + 1] - E[:, i])
                sw = np.log(rng.random(size=dlt.shape)) < dlt
                c_idx, k_idx = np.nonzero(sw)
                a, b = i[k_idx], i[k_idx] + 1
                TH[c_idx, a], TH[c_idx, b] = TH[c_idx, b].copy(), TH[c_idx, a].copy()
                E[c_idx, a], E[c_idx, b] = E[c_idx, b].copy(), E[c_idx, a].copy()
        if t >= burn:
            sumE += E; cnt += 1
    est = sumE / cnt / eps[None, :]
    F = binary_states_bruteforce(Ci, p).astype(float)
    ov = []
    for c in range(chains):
        for r in range(R - 3, R):
            z = np.exp(1j * TH[c, r])
            ov.append(round(float(np.abs(F @ z.conj()).max() / n), 4))
    rows = [{"eps": float(f"{eps[r]:.6g}"), "lambda_est_mean": round(float(est[:, r].mean()), 3),
             "lambda_est_sd_over_chains": round(float(est[:, r].std(ddof=1)), 3)} for r in range(R)]
    N = n - 1; d = n // 2 - 1; f = N - d
    return {"bundle": "c1404_torus_thermo", "p": p, "nr": nr, "order": n, "sweeps": sweeps, "chains": chains,
            "seed": seed, "vertex_exponent_f_over_2_plus_d_over_4": f / 2 + d / 4,
            "coldest_replica_vertex_overlaps": sorted(ov), "ladder": rows,
            "role": "labelled Monte Carlo computation; not a proof"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("p", type=int); ap.add_argument("nr", type=int)
    ap.add_argument("--sweeps", type=int, default=400000)
    ap.add_argument("--chains", type=int, default=6)
    ap.add_argument("--seed", type=int, default=20261208)
    ap.add_argument("--eps-min", type=float, default=1e-6)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    res = run(a.p, a.nr, a.sweeps, a.chains, a.seed, a.eps_min)
    if a.out:
        open(a.out, "w").write(json.dumps(res, indent=1, sort_keys=True) + "\n")
    for row in res["ladder"][::5] + res["ladder"][-1:]:
        print(row)
    print("vertex exponent", res["vertex_exponent_f_over_2_plus_d_over_4"], "overlaps", res["coldest_replica_vertex_overlaps"])


if __name__ == "__main__":
    sys.exit(main())
