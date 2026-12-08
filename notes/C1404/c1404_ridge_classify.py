"""C1404: ridge-function classification of binary +l eigenvectors of Paley conference matrices.

For q = p^2, a binary +l eigenvector s = (1; 1 - 2*1_N) of the Paley conference matrix of order q+1
is the same as a set N in AG(2,p), |N| = p(p-1)/2, whose indicator is a constant plus a sum of
functions constant on the lines of each of the r = (p+1)/2 square directions.  This script checks
that decomposition on every state, and splits the states into three families:
  lines : unions of (p-1)/2 parallel lines of one square direction   (count r*C(p,(p-1)/2))
  carry : line counts affine mod p (0..p-1) on exactly 3 square directions and constant (p-1)/2
          on the rest                                                   (count C(r,3)*(p-1)*p^2)
  other : everything else (at p = 7: within Hamming distance 8 or 12 of the first two families)
p = 3, 5: states enumerated here over all subsets of size (q-l)/2.  p = 7: states read from
c1404_binary_p7.json (meet-in-the-middle certificate, same field convention).

Replay (from notes/C1404/):
  nix shell --impure --expr 'with import <nixpkgs> {}; python3.withPackages (p: [p.numpy])' \
    --command python3 -B c1404_ridge_classify.py
"""
import itertools
import json
import math
from collections import Counter

import numpy as np

FIELD = {3: 2, 5: 2, 7: 3}  # nonresidue for F_p[t]/(t^2 - nr), as in c1404_lib.py


def setup(p):
    nr = FIELD[p]
    els = [(a, b) for a in range(p) for b in range(p)]

    def mul(x, y):
        return ((x[0] * y[0] + nr * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)

    sq = {mul(x, x) for x in els if x != (0, 0)}
    q = p * p
    C = np.zeros((q + 1, q + 1), int)
    C[0, 1:] = C[1:, 0] = 1
    for i, x in enumerate(els):
        for j, y in enumerate(els):
            if i != j:
                C[i + 1, j + 1] = 1 if ((x[0] - y[0]) % p, (x[1] - y[1]) % p) in sq else -1
    dirs = [(1, b) for b in range(p)] + [(0, 1)]
    sqd = [d for d in dirs if d in sq]
    return els, C, sqd


def states(p, els, C):
    q = p * p
    if p == 7:
        d = json.load(open("c1404_binary_p7.json"))
        return [set(N) for N in d["negative_sets"]]
    out = []
    for c in itertools.combinations(range(q), (q - p) // 2):
        v = np.ones(q + 1, int)
        v[[x + 1 for x in c]] = -1
        if ((C @ v) == p * v).all():
            out.append(set(c))
    return out


def classify(p):
    els, C, sqd = setup(p)
    q, r = p * p, (p + 1) // 2
    S = states(p, els, C)
    for N in S:  # every state really is a +p eigenvector
        v = np.ones(q + 1, int)
        v[[x + 1 for x in N]] = -1
        assert ((C @ v) == p * v).all()
    fam = Counter()
    resid = 0.0
    for N in S:
        f = np.zeros(q)
        f[list(N)] = 1
        mean = f.mean()
        recon = np.full(q, mean)
        kinds = []
        for d in sqd:
            phi = [(d[1] * e[0] - d[0] * e[1]) % p for e in els]
            cnt = Counter(phi[i] for i in N)
            vals = [cnt.get(u, 0) for u in range(p)]
            recon += np.array([vals[phi[i]] / p - mean for i in range(q)])
            if sorted(vals) == list(range(p)):
                a = (vals[1] - vals[0]) % p
                kinds.append("aff" if all(vals[u] == (vals[0] + a * u) % p for u in range(p)) else "perm")
            elif len(set(vals)) == 1:
                kinds.append("const")
            elif sorted(set(vals)) == [0, p]:
                kinds.append("lines")
            else:
                kinds.append("other")
        resid = max(resid, float(abs(recon - f).max()))
        k = Counter(kinds)
        if k["lines"] == 1 and k["const"] == r - 1:
            fam["lines"] += 1
        elif k["aff"] == 3 and k["const"] == r - 3:
            fam["carry"] += 1
        else:
            fam["other"] += 1
    pred_lines = r * math.comb(p, (p - 1) // 2)
    pred_carry = math.comb(r, 3) * (p - 1) * p * p
    return {
        "p": p, "order": q + 1, "states": len(S), "ridge_residual_max": resid,
        "lines": fam["lines"], "lines_formula": pred_lines,
        "carry": fam["carry"], "carry_formula": pred_carry, "other": fam["other"],
    }


if __name__ == "__main__":
    for p in (3, 5, 7):
        print(json.dumps(classify(p), sort_keys=True))
