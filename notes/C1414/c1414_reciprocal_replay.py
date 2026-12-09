#!/usr/bin/env python3
"""C1414 independent replay of the reciprocal-strata counts (n = 10 and n = 26).

Written independently of c1414_reciprocal.py and the packet's code; shares no code
with either.  Differences of method:

  * field model F_{p^2} = F_p[t]/(t^2 - t - c) with c = 1 (p = 3) and c = 3 (p = 5),
    points ordered b-major, apex placed LAST (index n-1);
  * binary census by direct enumeration of all 2^(n-1) sign vectors (apex +1),
    not meet in the middle;
  * maximal block partitions via an "atomic block" test (a block is atomic iff it
    is not a disjoint union of >= 2 admissible blocks), not via partition counts;
  * tangent dimensions by EXACT rank over Q (fraction-free Bareiss on Python
    integers) at block values (1, -2, 7, 11), not modular rank at (1, 2, 3, 5);
  * hexagon subspaces by direct enumeration of all weight-6 +-1 vectors in E and an
    exact-cover search over 5-sets with one common coordinate, not by a group orbit;
    tangent at u = (1, 2, -2, 5, -5);
  * 2-torus containment by linear-span membership of the block vectors, not by
    canonical-key matching.

Usage (working directory notes/C1414/):
  <python> -I c1414_reciprocal_replay.py --out c1414_reciprocal_replay.json
  <python> -I c1414_reciprocal_replay.py --check c1414_reciprocal_replay.json
<python>: nix shell --impure --expr 'with import <nixpkgs> {}; python3.withPackages
(p: [p.numpy])' --command python3
"""
from __future__ import annotations

import argparse
import hashlib
import itertools as it
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

SCHEMA = "c1414-reciprocal-replay-v1"


def paley(p, c):
    # t^2 = t + c must be irreducible: discriminant 1 + 4c a nonresidue mod p
    disc = (1 + 4 * c) % p
    assert disc and pow(disc, (p - 1) // 2, p) == p - 1
    pts = [(a, b) for b in range(p) for a in range(p)]

    def mul(x, y):
        a, b = x
        u, v = y
        return ((a * u + b * v * c) % p, (a * v + b * u + b * v) % p)

    sq = {mul(x, x) for x in pts if x != (0, 0)}
    q = p * p
    n = q + 1
    C = np.zeros((n, n), dtype=np.int64)
    for i, x in enumerate(pts):
        for j, y in enumerate(pts):
            if i != j:
                d = ((x[0] - y[0]) % p, (x[1] - y[1]) % p)
                C[i, j] = 1 if d in sq else -1
    C[:q, q] = C[q, :q] = 1
    assert np.array_equal(C, C.T) and np.array_equal(C @ C, q * np.eye(n, dtype=np.int64))
    return C, pts


def census_direct(C, s):
    n = len(C)
    M = C - s * np.eye(n, dtype=np.int64)
    k = n - 1  # free coordinates 0..n-2, apex n-1 fixed +1
    lo = min(k, 20)
    hi = k - lo
    bits_lo = ((np.arange(1 << lo)[:, None] >> np.arange(lo)) & 1).astype(np.int8)
    S_lo = (1 - 2 * bits_lo).astype(np.int16)  # 0 -> +1, 1 -> -1
    part = S_lo @ M[:lo, :].astype(np.int16)  # contributions of the low coordinates (M symmetric)
    out = []
    for h in range(1 << hi):
        sh = np.array([1 - 2 * ((h >> j) & 1) for j in range(hi)], dtype=np.int16)
        tail = sh @ M[lo:k, :].astype(np.int16) + M[k, :].astype(np.int16)
        idx = np.flatnonzero(~np.any(part + tail, axis=1))
        for i in idx:
            out.append(tuple(int(v) for v in S_lo[i]) + tuple(int(v) for v in sh) + (1,))
    X = np.array(sorted(out), dtype=np.int64)
    assert not np.any(X @ M)
    return X


def rank_exact(rows):
    """Rank over Q by fraction-free Gaussian elimination (Bareiss)."""
    A = [[int(v) for v in r] for r in rows]
    m, n = len(A), len(A[0])
    r, prev = 0, 1
    for j in range(n):
        piv = next((i for i in range(r, m) if A[i][j]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pr = A[r]
        for i in range(r + 1, m):
            ai = A[i]
            f = ai[j]
            A[i] = [(pr[j] * ai[t] - f * pr[t]) // prev for t in range(n)]
        prev = pr[j]
        r += 1
        if r == m:
            break
    return r


def tangent_dim(M, z):
    n = len(M)
    stacked = np.concatenate([M, M * (z[None, :] ** 2)])
    return n - rank_exact(stacked) - 1


def tori_through_binary(C, X, s):
    n = len(C)
    full = (1 << n) - 1
    M = C - s * np.eye(n, dtype=np.int64)
    tori = {}
    per_vertex = Counter()
    maxhist = None
    for x in X:
        allowed = set()
        for y in np.concatenate([X, -X]):
            b = sum(1 << i for i in range(n) if y[i] != x[i])
            if b:
                v = x * np.array([(b >> i) & 1 for i in range(n)])
                assert not np.any(M @ v)
                allowed.add(b)
        allowed = sorted(allowed)
        memo = {0: True}

        def coverable(mask):
            if mask not in memo:
                top = mask.bit_length() - 1
                memo[mask] = any(b >> top & 1 and b & mask == b and coverable(mask ^ b) for b in allowed)
            return memo[mask]

        atomic = [b for b in allowed if not any(a != b and a & b == a and coverable(b ^ a) for a in allowed)]

        def atomic_partitions(mask):
            if not mask:
                yield ()
                return
            top = mask.bit_length() - 1
            for b in atomic:
                if b >> top & 1 and b & mask == b:
                    for rest in atomic_partitions(mask ^ b):
                        yield (b,) + rest

        parts = [q for q in atomic_partitions(full) if len(q) >= 2]
        h = Counter(tuple(sorted(bin(b).count("1") for b in q)) for q in parts)
        if maxhist is None:
            maxhist = h
        assert h == maxhist
        for q in parts:
            key = []
            for b in sorted(q):
                sig = [int(x[i]) for i in range(n) if b >> i & 1]
                sig = tuple(v * sig[0] for v in sig)
                key.append((b, sig))
            key = tuple(key)
            tori.setdefault(key, None)
            per_vertex[len(q) - 1] += 1
    by_dim = Counter(len(k) - 1 for k in tori)
    vals = [1, -2, 7, 11]
    tdims = Counter()
    vecs = {}
    for key in tori:
        z = np.zeros(n, dtype=np.int64)
        blocks = []
        for t, (b, sig) in enumerate(key):
            idx = [i for i in range(n) if b >> i & 1]
            v = np.zeros(n, dtype=np.int64)
            v[idx] = sig
            blocks.append(v)
            z = z + vals[t] * v
        assert np.all(z != 0) and not np.any(M @ z)
        td = tangent_dim(M, z)
        tdims[(len(key) - 1, tuple(sorted(bin(b).count("1") for b, _ in key)), td)] += 1
        vecs[key] = blocks
    return tori, by_dim, tdims, per_vertex, maxhist, vecs


def hexagons(C, X, s, tori_vecs):
    n = len(C)
    M = C - s * np.eye(n, dtype=np.int64)
    w6 = []
    for S in it.combinations(range(n), 6):
        sg = [1] + [int(C[S[0], S[j]]) for j in range(1, 6)]
        if all(sg[i] * sg[j] * C[S[i], S[j]] == 1 for i in range(6) for j in range(i + 1, 6)):
            v = np.zeros(n, dtype=np.int64)
            v[list(S)] = sg
            if not np.any(M @ v):
                w6.append(v)
    # sanity: no weight-6 +-1 vector of E outside switched cliques (Rayleigh); count them
    supports = [frozenset(np.flatnonzero(v)) for v in w6]
    by_coord = {a: [i for i, S in enumerate(supports) if a in S] for a in range(n)}
    polys = set()
    for a in range(n):
        cand = by_coord[a]
        rest = frozenset(range(n)) - {a}

        def search(chosen, covered):
            if covered == rest:
                polys.add((a, tuple(sorted(chosen))))
                return
            first = min(rest - covered)
            for i in cand:
                if i in chosen:
                    continue
                Sm = supports[i] - {a}
                if first in Sm and not (Sm & covered):
                    search(chosen + [i], covered | Sm)

        search([], frozenset())
    polys = sorted(polys)
    u = np.array([1, 2, -2, 5, -5])
    binset = {tuple(int(v) for v in x) for x in X}
    tdim = Counter()
    nbin = Counter()
    spans = []
    for a, ids in polys:
        W = np.array([w6[i] * w6[i][a] for i in ids])
        assert np.all(W[:, a] == 1)
        tdim[tangent_dim(M, u @ W)] += 1
        cnt = 0
        for sg in it.product((1, -1), repeat=5):
            if sum(sg) == 1:
                z = np.array(sg) @ W
                z = z * z[-1]
                assert tuple(int(v) for v in z) in binset
                cnt += 1
        nbin[cnt] += 1
        spans.append(W)
    # containment of maximal tori in polygon spans (linear-span membership)
    contain = {}
    for key, blocks in tori_vecs.items():
        k = len(key) - 1
        hits = 0
        for W in spans:
            r0 = rank_exact(W)
            if rank_exact(np.concatenate([W, np.array(blocks)])) == r0:
                hits += 1
        contain.setdefault(k, Counter())[hits] += 1
    return len(w6), len(polys), dict(tdim), dict(nbin), contain


def run(p, c):
    C, _ = paley(p, c)
    n, s = len(C), p
    X = census_direct(C, s)
    tori, by_dim, tdims, per_vertex, maxhist, vecs = tori_through_binary(C, X, s)
    out = {
        "n": n,
        "field": f"F_{p}[t]/(t^2-t-{c})",
        "binary_points": len(X),
        "maximal_partitions_per_binary": {",".join(map(str, k)): v for k, v in sorted(maxhist.items())},
        "maximal_tori_by_dim": {str(k): v for k, v in sorted(by_dim.items())},
        "exact_tangent_dims": {f"dim{k}|{','.join(map(str, w))}|tangent={t}": v for (k, w, t), v in sorted(tdims.items())},
        "per_vertex": {str(k): v // len(X) for k, v in sorted(per_vertex.items())},
        "matrix_sha256": hashlib.sha256(C.astype(np.int8).tobytes()).hexdigest(),
    }
    if p == 5:
        nw6, npoly, tdim, nbin, contain = hexagons(C, X, s, vecs)
        out.update({
            "weight6_vectors_in_E_up_to_sign": nw6,
            "hexagon_subspaces": npoly,
            "hexagon_exact_tangent_dims": {str(k): v for k, v in tdim.items()},
            "hexagon_binary_points": {str(k): v for k, v in nbin.items()},
            "tori_contained_in_k_hexagon_spans": {str(k): {str(h): v for h, v in sorted(cn.items())}
                                                  for k, cn in sorted(contain.items())},
        })
        out["component_lower_bound"] = by_dim[1] + by_dim[3] + npoly
    return out


def build():
    return {"schema": SCHEMA, "n10": run(3, 1), "n26": run(5, 3)}


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--out")
    g.add_argument("--check")
    a = ap.parse_args()
    text = json.dumps(build(), indent=1, sort_keys=True) + "\n"
    if a.out:
        Path(a.out).write_text(text)
        print("wrote", a.out, hashlib.sha256(text.encode()).hexdigest())
    else:
        if Path(a.check).read_text() != text:
            print("CHECK FAILED")
            sys.exit(1)
        print("CHECK OK", hashlib.sha256(text.encode()).hexdigest())


if __name__ == "__main__":
    main()
