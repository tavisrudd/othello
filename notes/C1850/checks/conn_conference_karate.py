"""The six-node conference saddle and the karate-club test (parts C and D of
conn_random.py, split out so they can run alone).  Replay:
uv run --no-project --with numpy --with scipy --with networkx python conn_conference_karate.py"""
import math
from collections import Counter
import numpy as np
from conn_common import *
rng = np.random.default_rng(18506)

print("== C. the six-node conference saddle and the icosidodecahedron ==")
q = 5; n = 6; C = np.ones((n, n)); C[0, 0] = 0
for i in range(q):
    for j in range(q):
        C[i+1, j+1] = 0 if i == j else (1 if (i-j) % q in (1, 4) else -1)
assert np.allclose(C @ C, 5*np.eye(6))
w, U = np.linalg.eigh(C); F = U[:, w > 0]                 # 6x3, P = F F^T
P = F @ F.T
vals = Counter()
for _ in range(200000):
    a = rng.normal(size=3); s = np.sign(F @ a); s *= s[0]; vals[int(s @ C @ s)] += 1
tot = sum(vals.values())
print("sign(F a), a uniform on the sphere: value of s^T S s -> frequency", {k: round(v/tot, 4) for k, v in sorted(vals.items())})
th = math.acos(1/math.sqrt(5))
print("spherical areas: 12 pentagons", round(12*(2*math.pi-5*th)/(4*math.pi), 4), "20 triangles", round(20*(3*th-math.pi)/(4*math.pi), 4))
res = Counter(); match = 0; runs = 3000; Z0 = unit(C)
for _ in range(runs):
    H = sym_start(n, rng); Z = unit(Z0 + 1e-3*unit(H))
    A = F.T @ H @ F; A -= np.trace(A)/3*np.eye(3)
    wa, Ua = np.linalg.eigh(A); pred = np.sign(F @ Ua[:, -1]); pred *= pred[0]
    s, tau, _ = run_to_balance(Z, h=0.1)
    res[int(s @ C @ s)] += 1; match += np.array_equal(s, pred)
print(f"flow from the conference state + noise: s^T S s -> count {dict(sorted(res.items()))};"
      f" rule 'sign(F a), a = top eigenvector of the PP part of the noise' right in {match}/{runs}")

print("== D. karate club ==")
try:
    import networkx as nx
    G = nx.karate_club_graph(); n = 34
    Cap = nx.to_numpy_array(G, weight="weight"); truth = np.array([1 if G.nodes[i]["club"] == "Mr. Hi" else -1 for i in range(n)])
    def flow_split(X):
        s, tau, Z = run_to_balance(unit(X), h=0.1, tmax=3e4); return s
    def eig_split(X):
        w, U = np.linalg.eigh(X); v = np.sign(U[:, -1]); return v*v[0], w[-1]
    for label, X in (("capacity - 0.58 on every pair", Cap - 0.58*(1-np.eye(n))),
                     ("capacity - 0.58 on ties only", Cap - 0.58*(Cap > 0)),
                     ("capacity, leaders' entry set to -11", None)):
        if X is None:
            X = Cap.copy(); X[0, 33] = X[33, 0] = -11
        s = flow_split(X); v, l1 = eig_split(X)
        mis = lambda s: None if s is None else int(min(np.sum(s != truth*truth[0]), np.sum(s != -truth*truth[0])))
        print(f"{label}: misclassified by off(X^2) flow: {mis(s)} (smaller faction {None if s is None else int(min((s>0).sum(), (s<0).sum()))});"
              f" by X'=X^2 (top eigenvector): {mis(v)} (smaller faction {int(min((v>0).sum(), (v<0).sum()))}); same split: {s is not None and np.array_equal(s, v)}")
except Exception as e:
    print("karate test skipped:", repr(e))
