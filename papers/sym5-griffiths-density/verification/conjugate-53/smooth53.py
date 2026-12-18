"""Second check of the smoothness of V_s at the conjugate markings s, s^2 = 2, over F_53.

python3 smooth53.py > smooth53.json   (SymPy; shares no code with smooth53.sing)
"""
import json
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "detector-23"))
from a5 import ORBIT_O  # noqa: E402

Xs = sp.symbols("X0:5")
th = sp.Symbol("th")
X = list(Xs) + [-sum(Xs)]
G = sum(c**3 for c in X) + th * sum(X[i] * X[j] * X[k] for (i, j, k) in ORBIT_O)
VARS = list(Xs) + [th]


def smooth(p, mu):
    gens = [sp.diff(G, v) for v in Xs] + [mu]
    gb = sp.groebner(gens, *VARS, modulus=p, order="grevlex")
    pure = [False] * 6
    for g in gb.exprs:
        lm = sp.Poly(g, *VARS, modulus=p).monoms(order="grevlex")[0]
        nz = [i for i, e in enumerate(lm) if e]
        if len(nz) == 1:
            pure[nz[0]] = True
    return all(pure), len(gb.exprs)


out = {}
p, t = 53, 2
assert pow(t, (p - 1) // 2, p) == p - 1
ok, n = smooth(p, (t - 1) * th**2 - 12 * th - 36)
out["p=53,t=2"] = {"mu": [(t - 1) % p, -12 % p, -36 % p], "smooth": ok, "groebner_size": n}
for s in (3, -3):
    theta = 6 * pow(s - 1, -1, 23) % 23
    ok, n = smooth(23, th - theta)
    out["control p=23,s=%d" % (s % 23)] = {"theta": theta, "smooth": ok, "groebner_size": n}
for theta in (0, -6):
    ok, n = smooth(23, th - theta)
    out["negative control p=23,theta=%d" % theta] = {"smooth": ok, "groebner_size": n}
print(json.dumps(out, indent=1, sort_keys=True))
