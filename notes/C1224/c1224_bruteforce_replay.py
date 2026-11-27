#!/usr/bin/env python3
"""C1224 independent replay: brute-force additive conductors over F_4.

Imports nothing from Sage and shares no code with c1224_additive_conductor.py.
For every certificate pair with q = 4 and n <= 5 it enumerates all tuples
(alpha_1..alpha_n) in End_{F_2}(F_4)^n (16^n tuples), tests alpha(E) <= F on
every codeword of E, and checks that the number of solutions equals
2^dim_Fp_direct and that every nonzero solution has full support.

Replay (from the repository root):
    python3 notes/C1224/c1224_bruteforce_replay.py notes/C1224/c1224-certificate.json
"""

import itertools
import json
import sys

# F_4 = F_2[a]/(a^2 + a + 1); element c0 + c1*a stored as c0 | (c1 << 1).
PARSE = {"0": 0, "1": 1, "a": 2, "a + 1": 3}


def mul(x, y):
    # (x0 + x1 a)(y0 + y1 a) with a^2 = a + 1
    x0, x1, y0, y1 = x & 1, x >> 1, y & 1, y >> 1
    c0 = (x0 & y0) ^ (x1 & y1)
    c1 = (x0 & y1) ^ (x1 & y0) ^ (x1 & y1)
    return c0 | (c1 << 1)


def span(G):
    out = set()
    for coeffs in itertools.product(range(4), repeat=len(G)):
        w = [0] * len(G[0])
        for c, row in zip(coeffs, G):
            w = [wi ^ mul(c, ri) for wi, ri in zip(w, row)]
        out.add(tuple(w))
    return out


# End_{F_2}(F_4): a map is determined by the images of 1 and a.
ENDS = [(u, v) for u in range(4) for v in range(4)]


def apply(end, x):
    u, v = end
    r = 0
    if x & 1:
        r ^= u
    if x & 2:
        r ^= v
    return r


def main(path):
    cert = json.load(open(path))
    checked = 0
    for rec in cert["pairs"]:
        if rec["q"] != 4 or rec["n"] > 5:
            continue
        assert rec["modulus"] == "x^2 + x + 1", rec["modulus"]
        GE = [[PARSE[x] for x in row] for row in rec["GE"]]
        GF = [[PARSE[x] for x in row] for row in rec["GF"]]
        E, F = span(GE), span(GF)
        n = rec["n"]
        sols = 0
        for tup in itertools.product(ENDS, repeat=n):
            if all(tuple(apply(t, c) for t, c in zip(tup, w)) in F for w in E):
                sols += 1
                if any(t != (0, 0) for t in tup):
                    assert all(t != (0, 0) for t in tup), (rec["name"], tup)
        assert sols == 2 ** rec["dim_Fp_direct"], (rec["name"], sols, rec["dim_Fp_direct"])
        print("ok %-28s solutions=%d" % (rec["name"], sols))
        checked += 1
    assert checked > 0
    print("bruteforce replay OK on", checked, "pairs")


if __name__ == "__main__":
    main(sys.argv[1])
