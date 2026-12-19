"""Generalisations: convex spectral functions, the asymmetric linearisation at a
balanced state, the hollow power iteration, incomplete graphs, 3-body ties.
Replay: uv run --no-project --with numpy --with scipy python conn_general.py"""
import itertools, math
from collections import Counter
import numpy as np
from conn_common import *
rng = np.random.default_rng(18501)

def spec_field(phi, rho=1.0):
    def f(Z):
        w, U = np.linalg.eigh(Z)
        F = off((U * phi(w)) @ U.T)
        lam = np.sum(Z * F) / rho**2
        return F - lam * Z, lam
    return f

def num_signature(f, Z, eps=1e-6, tol=1e-5):
    n = len(Z); B = basis(n); x = np.array([np.sum(E * Z) for E in B])
    J = np.zeros((len(B), len(B)))
    for b, E in enumerate(B):
        d = (f(Z + eps * E)[0] - f(Z - eps * E)[0]) / (2 * eps)
        J[:, b] = [np.sum(G * d) for G in B]
    U = np.linalg.svd(np.eye(len(B)) - np.outer(x, x) / (x @ x))[0][:, :-1]
    w = np.linalg.eigvals(U.T @ J @ U)
    return signature(w.real, tol), np.abs(w.imag).max(), np.linalg.norm(f(Z)[0])

print("== A. convex spectral functions: same equilibria, same signature ==")
phis = {"t^4": (lambda t: t**4, 1.0), "exp": (np.exp, 1.0), "1/(1-t) rho=0.8": (lambda t: 1/(1-t), 0.8),
        "t^2": (lambda t: t*t, 1.0)}
for name, (phi, rho) in phis.items():
    f = spec_field(phi, rho); bad = 0; cnt = 0
    for n in (4, 5, 6, 7):
        for k in range(1, n):
            Z = rho * unit(off(tight_frame(n, k, rng)))
            sig, im, res = num_signature(f, Z)
            want = (k*(k+1)//2-1, (k-1)*(n-k-1), (n-k)*(n-k+1)//2-1)
            cnt += 1; bad += (sig != want) or res > 1e-8
    okc = 0; runs = 60
    for _ in range(runs):
        n = int(rng.integers(4, 9)); Z = rho * unit(sym_start(n, rng))
        for step in range(40000):
            k1, lam = f(Z); Z = Z + 0.05 * k1; Z *= rho / np.linalg.norm(Z)
            if np.linalg.norm(k1) < 1e-9: break
        s = signs_of(Z)
        okc += s is not None and np.abs(np.abs(off(Z))[~np.eye(n, dtype=bool)] - rho/math.sqrt(n*(n-1))).max() < 1e-6
    print(f"phi={name}: signature mismatches {bad}/{cnt}; random starts ending at a balanced state {okc}/{runs}")

print("-- edge of the hypothesis: phi=t^3 (tr X^4), not convex --")
f = spec_field(lambda t: t**3); cnt = Counter()
for _ in range(200):
    n = 6; Z = unit(sym_start(n, rng))
    for step in range(40000):
        k1, lam = f(Z); Z = Z + 0.05 * k1; Z /= np.linalg.norm(Z)
        if np.linalg.norm(k1) < 1e-10: break
    if signs_of(Z) is not None: cnt["balanced"] += 1
    elif signs_of(-Z) is not None: cnt["anti-balanced"] += 1
    else: cnt["other"] += 1
print("n=6, 200 starts:", dict(cnt))

print("== B. asymmetric linearisation at a symmetric balanced state ==")
def afield(Z):
    F = off(Z @ Z); lam = np.sum(Z * F) / np.sum(Z * Z); return F - lam * Z
for n in (4, 5, 7):
    Z = (np.ones((n, n)) - np.eye(n)) / math.sqrt(n*(n-1))
    idx = [(i, j) for i in range(n) for j in range(n) if i != j]; m = len(idx)
    J = np.zeros((m, m)); eps = 1e-6
    for b, (i, j) in enumerate(idx):
        E = np.zeros((n, n)); E[i, j] = 1
        d = (afield(Z + eps*E) - afield(Z - eps*E)) / (2*eps)
        J[:, b] = [d[p] for p in idx]
    w = np.linalg.eigvals(J); c = 1/math.sqrt(n*(n-1))
    cnt = Counter(np.round(w.real / c, 4))
    print(f"n={n}: eigenvalues/c with multiplicity {dict(sorted(cnt.items()))}; max |imag| {np.abs(w.imag).max():.1e}")
    print(f"      predicted: -n x [n(n-3)/2 + (n-1)(n-2)/2] = {n*(n-3)//2+(n-1)*(n-2)//2}, -2 x {n-1}, 0 x {n-1} (+ radial -(n-2))")
# small asymmetry keeps balance: start symmetric + eps * antisymmetric
for epsa in (0.05, 0.2, 0.5, 1.0):
    ok = 0; runs = 200; n = 6
    for _ in range(runs):
        S = sym_start(n, rng); A = rng.normal(size=(n, n)); K = np.triu(A, 1); K = K - K.T
        Z = S + epsa * K; Z /= np.linalg.norm(Z)
        for step in range(20000):
            k1 = afield(Z); k2 = afield(Z + 0.05*k1); Z = Z + 0.1*k2; Z /= np.linalg.norm(Z)
            if np.linalg.norm(k1) < 1e-10: break
        ok += signs_of(Z) is not None
    print(f"n=6, antisymmetric part of relative size {epsa}: sign-balanced limit in {ok}/{runs}")

print("== C. hollow power iteration Z <- off(Z^2)/|off(Z^2)| ==")
for n in (3, 4, 5, 6, 8, 12, 20):
    ok = 0; runs = 200
    for _ in range(runs):
        Z = unit(sym_start(n, rng))
        for it in range(3000):
            Zn = unit(off(Z @ Z))
            if np.linalg.norm(Zn - Z) < 1e-12: break
            Z = Zn
        ok += signs_of(Z) is not None and np.linalg.norm(Zn - Z) < 1e-9
    print(f"n={n}: converged to a balanced state in {ok}/{runs}; predicted multipliers (n-4)/(n-2)={(n-4)/(n-2):.3f}, -2/(n-2)={-2/(n-2):.3f}")

print("== D. incomplete graphs ==")
def graph_run(mask, tris, rng, tmax=4000, h=0.1):
    n = len(mask); X = sym_start(n, rng) * mask; Z = unit(X)
    def f(Z):
        F = mask * (Z @ Z); lam = np.sum(Z * F); return F - lam * Z, lam
    tau = 0
    while tau < tmax:
        Z, lam = rk4(Z, h, f); tau += h
        if np.linalg.norm(f(Z)[0]) < 1e-9: break
    return Z, np.linalg.norm(f(Z)[0])
def classify(Z, mask, tris):
    thr = 1e-4 * np.abs(Z).max()
    alive = (np.abs(Z) > thr)
    full = bool(np.all(alive[mask > 0]))
    neg = sum(1 for (i, j, k) in tris if alive[i, j] and alive[j, k] and alive[i, k] and Z[i, j]*Z[j, k]*Z[i, k] < 0)
    return full, neg
def triangles(mask):
    n = len(mask)
    return [(i, j, k) for i, j, k in itertools.combinations(range(n), 3) if mask[i, j] and mask[j, k] and mask[i, k]]
def mk(n, edges):
    M = np.zeros((n, n))
    for i, j in edges: M[i, j] = M[j, i] = 1
    return M
graphs = {}
graphs["bowtie"] = mk(5, [(0,1),(0,2),(1,2),(0,3),(0,4),(3,4)])
graphs["diamond"] = mk(4, [(0,1),(0,2),(1,2),(0,3),(1,3)])
graphs["K6 minus edge"] = mk(6, [e for e in itertools.combinations(range(6), 2) if e != (0, 1)])
graphs["K6 minus matching"] = mk(6, [e for e in itertools.combinations(range(6), 2) if e not in [(0,1),(2,3),(4,5)]])
graphs["K8 minus matching"] = mk(8, [e for e in itertools.combinations(range(8), 2) if e not in [(0,1),(2,3),(4,5),(6,7)]])
graphs["wheel W6"] = mk(7, [(0,i) for i in range(1,7)] + [(i, i % 6 + 1) for i in range(1,7)])
m = 4; tor = []
for a in range(m):
    for b in range(m):
        v = a*m+b
        for da, db in ((1,0),(0,1),(1,1)): tor.append((v, ((a+da) % m)*m + (b+db) % m))
graphs["flag torus 4x4"] = mk(16, tor)
for p in (0.5, 0.8):
    A = np.triu(rng.random((10, 10)) < p, 1); graphs[f"G(10,{p}) sample"] = (A + A.T).astype(float)
for name, M in graphs.items():
    tris = triangles(M); c = Counter(); runs = 100; resmax = 0
    for _ in range(runs):
        Z, res = graph_run(M, tris, rng); resmax = max(resmax, res)
        full, neg = classify(Z, M, tris)
        key = ("full" if full else "partial") + (" all-live-triads+" if neg == 0 else " has-neg-triad")
        if name.startswith("flag torus") and full and neg == 0:
            sg = np.sign(Z)
            hol = (int(np.prod([sg[a*m, ((a+1) % m)*m] for a in range(m)])), int(np.prod([sg[b, (b+1) % m] for b in range(m)])))
            key += f" holonomy{hol}"
        c[key] += 1
    print(f"{name}: edges {int(M.sum()//2)}, triangles {len(tris)}; outcomes {dict(c)}; max residual {resmax:.1e}")

print("-- bowtie in the unnormalised flow: is a triad still unbalanced at blow-up? --")
from scipy.integrate import quad
def triad_T(p):
    o = np.argsort(-np.abs(p)); p1, p2, p3 = p[o]; A, B = p1*p1-p3*p3, p2*p2-p3*p3; sg = np.sign(p1*p2)
    return quad(lambda w: 1/math.sqrt((w*w+A)*(w*w+B)), sg*p3, np.inf)[0]
def triad_Tbal(p):
    """time at which the product becomes positive (0 if already)"""
    if np.prod(p) > 0: return 0.0
    o = np.argsort(-np.abs(p)); p1, p2, p3 = p[o]; A, B = p1*p1-p3*p3, p2*p2-p3*p3; sg = np.sign(p1*p2)
    return quad(lambda w: 1/math.sqrt((w*w+A)*(w*w+B)), sg*p3, 0)[0]
unb = 0; N = 20000
for _ in range(N):
    p, q = rng.normal(size=3), rng.normal(size=3)
    Tp, Tq = triad_T(p), triad_T(q)
    unb += (Tp < Tq and triad_Tbal(q) > Tp) or (Tq < Tp and triad_Tbal(p) > Tq)
print(f"Gaussian starts on the bowtie: a triad is still negative at blow-up in {unb}/{N}")

print("== E. three-body ties: x_ijk, potential = sum over 4-sets of the product of 4 faces ==")
for n in (5, 6, 7):
    T3 = list(itertools.combinations(range(n), 3)); ix = {t: a for a, t in enumerate(T3)}
    tets = [[ix[t] for t in itertools.combinations(q, 3)] for q in itertools.combinations(range(n), 4)]
    tets = np.array(tets)
    def f3(x):
        g = np.zeros_like(x); v = x[tets]
        for a in range(4):
            np.add.at(g, tets[:, a], np.prod(np.delete(v, a, axis=1), axis=1))
        lam = x @ g; return g - lam * x, lam
    c = Counter(); runs = 200
    for _ in range(runs):
        x = rng.normal(size=len(T3)); x /= np.linalg.norm(x)
        for step in range(200000):
            k1, lam = f3(x); k2, _ = f3(x + 0.1*k1); x = x + 0.2*k2; x /= np.linalg.norm(x)
            if np.linalg.norm(k1) < 1e-10: break
        pos = np.all(np.prod(x[tets], axis=1) > 0); eq = np.ptp(np.abs(x)) < 1e-6
        c["balanced equal" if pos and eq else ("all tetrads + unequal" if pos else "other")] += 1
    print(f"n={n}: variables {len(T3)}, tetrads {len(tets)}; outcomes {dict(c)}")
