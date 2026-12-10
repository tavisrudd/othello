"""C1417: test points (model coordinates, apex gauge z_0 = 1) for Y-membership: the vertex sigma and
one mid-arc point (tau = 1.0) from sigma to a partner state of each ray type.
Writes testpoints.txt: label, then 25 complex values Re,Im of z on the points (PTS order of
c1404_exact26). States by exhaustive search over 2^25 sign vectors (c1404_lib.binary_states_bruteforce).
Replay: python3 -B c1417_testpoints.py  (numpy, sympy)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "C1404"))
import numpy as np
import c1404_exact26 as E
from c1404_lib import binary_states_bruteforce

C = np.array(E.model_C(), dtype=np.int64)
S = binary_states_bruteforce(C, 5)
assert len(S) == 130
sig = np.array([1] + E.SIG)
assert any((s == sig).all() for s in S)
picked = {}
for s in S:
    g = int(abs(s @ sig))
    if g == 26:
        continue
    T = s != sig
    k = int(np.linalg.matrix_rank(C[np.ix_(~T, T)].astype(float)))
    picked.setdefault((g, k), s)
with open("testpoints.txt", "w") as io:
    io.write("vertex " + " ".join(f"{float(v)},0" for v in sig[1:]) + "\n")
    for (g, k), s in sorted(picked.items()):
        T = s != sig
        z = sig * np.where(T, np.exp(1j * 1.0), 1.0)
        assert abs(z[0] - 1) < 1e-12
        io.write(f"arc_k{k}_g{g} " + " ".join(f"{float(v.real)!r},{float(v.imag)!r}" for v in z[1:]) + "\n")
        print("arc", g, k)
