"""Same twisted Frobenius traces as frob_isotypic.py for n = 9, 10, 12 (exploratory).
Replay: uv run --with numpy --with sympy python frob_higher.py
"""
from sympy import primerange, factorint
from frob_isotypic import Sc_all, trace

for n, pmax in ((9, 48), (10, 62), (12, 32)):
    row = []
    for p in primerange(n + 1, pmax):
        w, S = Sc_all(p, n)
        t = trace(n, p, S, w)
        k = 0
        while t and t % p == 0:
            t //= p
            k += 1
        row.append((p, "p^%d*%d" % (k, t) if t else 0))
    print("n=%d" % n, row, flush=True)
