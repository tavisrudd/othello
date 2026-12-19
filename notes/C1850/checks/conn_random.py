"""Random starts: which state is chosen at large n, time-to-balance tails, the
six-node conference saddle, and the karate-club test.  Replay:
uv run --no-project --with numpy --with scipy --with networkx python conn_random.py"""
import itertools, math, sys
from collections import Counter
import numpy as np
from conn_common import *
rng = np.random.default_rng(18502)

def local_search(X, s):
    s = s.copy(); 
    while True:
        g = s * (X @ s)            # flipping i changes s^T X s by -4 g_i
        i = np.argmin(g)
        if g[i] >= 0: return s
        s[i] = -s[i]

print("== A. Gaussian starts: chosen state vs the leading eigenvector, and its cut value ==")
print("n runs | exact match with sign(v1) | mean overlap | e_flow  e_spectral  e_spectral+1flip  e_flow+1flip | T*lambda1 | mean tau")
for n, runs in ((8, 300), (16, 300), (32, 200), (64, 100), (128, 40)):
    ex = 0; ov = []; ef = []; es = []; el = []; efl = []; TL = []; taus = []
    for _ in range(runs):
        X = sym_start(n, rng); w, U = np.linalg.eigh(X); v = np.sign(U[:, -1]); v *= v[0]
        Z = unit(X); r = np.linalg.norm(X); t = 0.0; tau = 0.0; h = 0.1
        lvl = pass_level(n) + 0.25*(top_level(n)-pass_level(n))
        while True:
            Z, lam = rk4(Z, h); t += h/r; r *= math.exp(lam*h); tau += h
            r = min(r, 1e280)
            if lam > lvl: break
        t += 1/(top_level(n)*r)           # remaining time on the balanced ray
        s = signs_of(Z)
        ex += np.array_equal(s, v); ov.append(abs(s @ v)/n)
        c = n**1.5
        ef.append(s @ X @ s / c); es.append(v @ X @ v / c)
        l1 = local_search(X, v); el.append(l1 @ X @ l1 / c)
        l2 = local_search(X, s); efl.append(l2 @ X @ l2 / c)
        TL.append(t*w[-1]); taus.append(tau)
    print(f"{n:4d} {runs:4d} | {ex/runs:.3f} | {np.mean(ov):.4f} | {np.mean(ef):.4f} {np.mean(es):.4f} {np.mean(el):.4f} {np.mean(efl):.4f}"
          f" | {np.mean(TL):.4f} +- {np.std(TL):.4f} | {np.mean(taus):.1f}", flush=True)
print("reference values of s^T X s / n^1.5 as n grows: spectral rounding 4/pi = 1.2732, Parisi optimum 1.5264")

print("== B. tail of the time to balance (batched) ==")
def batch_tail(n, B, tmax, h=0.05):
    A = rng.normal(size=(B, n, n)); X = np.triu(A, 1); X = X + X.transpose(0, 2, 1)
    Z = X/np.linalg.norm(X, axis=(1, 2))[:, None, None]
    eye = np.eye(n, dtype=bool)
    def f(Z):
        F = Z @ Z; F[:, eye] = 0; lam = np.sum(Z*F, axis=(1, 2)); return F - lam[:, None, None]*Z, lam
    lvl = pass_level(n) + 0.25*(top_level(n)-pass_level(n)); hit = np.full(B, np.inf)
    for step in range(int(tmax/h)):
        k1, lam = f(Z); k2, _ = f(Z+0.5*h*k1); k3, _ = f(Z+0.5*h*k2); k4, _ = f(Z+h*k3)
        Z = Z + (h/6)*(k1+2*k2+2*k3+k4); Z /= np.linalg.norm(Z, axis=(1, 2))[:, None, None]
        new = (lam > lvl) & np.isinf(hit); hit[new] = step*h
    return hit
for n, B, tmax in ((4, 400000, 60), (5, 400000, 80), (6, 300000, 100), (8, 200000, 140)):
    hit = batch_tail(n, B, tmax); hs = np.sort(hit[np.isfinite(hit)])
    surv = lambda t: np.mean(hit > t)
    t1 = np.quantile(hit, 1-3e-3); t2 = np.quantile(hit, 1-1e-4)
    rate = math.log(surv(t1)/surv(t2))/(t2-t1)
    print(f"n={n}: {B} starts, unfinished at tmax: {int(np.isinf(hit).sum())}; median tau {np.median(hit):.2f};"
          f" tail rate between survival 3e-3 and 1e-4: {rate:.4f}; 1/sqrt((n-1)(n-2)) = {1/math.sqrt((n-1)*(n-2)):.4f}", flush=True)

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
