"""Checks for the zero-diagonal balance flow X' = offdiag(X^2).
Morse data at equal-norm tight frames, conference states, random-start flow."""
import itertools, math, sys
from collections import Counter
import numpy as np
rng = np.random.default_rng(1848)

def off(M): return M - np.diag(np.diag(M))

def basis(n):
    B = []
    for i in range(n):
        for j in range(i):
            E = np.zeros((n, n)); E[i, j] = E[j, i] = 2**-.5; B.append(E)
    return B

def morse(X):
    """Signature of the projected field's derivative at a unit critical X."""
    n = len(X); X = X/np.linalg.norm(X); lam = np.trace(X@X@X)
    res = np.linalg.norm(off(X@X) - lam*X)
    B = basis(n)
    L = np.array([[np.sum(E*(X@F+F@X)) for F in B] for E in B]) - lam*np.eye(len(B))
    x = np.array([np.sum(E*X) for E in B])
    P = np.eye(len(B)) - np.outer(x, x)
    U = np.linalg.svd(P)[0][:, :-1]
    w = np.linalg.eigvalsh(U.T@L@U)
    t = 1e-6
    return res, lam, (int((w > t).sum()), int((abs(w) <= t).sum()), int((w < -t).sum())), w

def tight_frame(n, k):
    """Projection of rank k with constant diagonal, by alternating projection."""
    V = rng.normal(size=(n, k))
    for _ in range(200000):
        V /= np.linalg.norm(V, axis=1)[:, None]; V *= math.sqrt(k/n)
        u, s, vt = np.linalg.svd(V, full_matrices=False)
        if np.max(abs(s-1)) < 1e-12: break
        V = u@vt
    return V@V.T

def paley_conf(q_squares, q):
    n = q+1; C = np.ones((n, n)); C[0, 0] = 0
    for i in range(q):
        for j in range(q):
            C[i+1, j+1] = 0 if i == j else (1 if (i-j) % q in q_squares else -1)
    return C

print("n k | residual, value, formula | (index, nullity, coindex) vs formula")
for n in range(3, 10):
    for k in range(1, n):
        Pk = tight_frame(n, k); X = off(Pk)
        r, lam, sig, w = morse(X)
        f = (n-2*k)/math.sqrt(n*k*(n-k))
        g = (k*(k+1)//2-1, k*(n-k)-(n-1), (n-k)*(n-k+1)//2-1)
        ok = sig == g and r < 1e-8 and abs(lam-f) < 1e-8
        print(n, k, f"{r:.1e} {lam:.6f} {f:.6f}", sig, g, "OK" if ok else "CHECK")

C6 = paley_conf({1, 4}, 5)
assert np.allclose(C6@C6, 5*np.eye(6))
r, lam, sig, w = morse(C6)
print("conference n=6:", lam, sig, Counter(np.round(w*math.sqrt(30), 6)))
C14 = paley_conf({1, 3, 4, 9, 10, 12}, 13)
print("conference n=14:", morse(C14)[1:3], "formula", (27, 36, 27))

# conference cubic = triad potential after rescaling nodes
y = rng.normal(size=6)
X = C6*np.outer(y, y)
Q = sum(C6[i, j]*C6[j, k]*C6[i, k]*y[i]**2*y[j]**2*y[k]**2 for i, j, k in itertools.combinations(range(6), 3))
print("node rescaling identity:", np.trace(X@X@X)/6 - Q)

# reducible critical points: single balanced block plus isolated nodes
for n, m in [(4, 3), (5, 3), (6, 4), (6, 5)]:
    X = np.zeros((n, n)); X[:m, :m] = 1-np.eye(m)
    print("balanced block", m, "in", n, morse(X)[1:3])
X = np.zeros((6, 6)); X[:3, :3] = X[3:, 3:] = 1-np.eye(3)
print("two triangles:", morse(X)[1:3])

def flow(X, T=4000., cap=400000):
    """Batched adaptive Euler ascent with renormalisation; returns limit."""
    n = X.shape[-1]; X = X/np.linalg.norm(X, axis=(1, 2))[:, None, None]
    I = np.eye(n)[None]
    for it in range(cap):
        Y = X@X; Y = Y*(1-I); lam = np.sum(Y*X, axis=(1, 2))[:, None, None]
        G = Y - lam*X
        # RK2 midpoint
        h = .25*math.sqrt(n)/ (1+0*lam)
        h = np.minimum(h, .5)
        M = X+.5*h*G; M /= np.linalg.norm(M, axis=(1, 2))[:, None, None]
        Y2 = (M@M)*(1-I); G2 = Y2-np.sum(Y2*M, axis=(1, 2))[:, None, None]*M
        X = X+h*G2; X /= np.linalg.norm(X, axis=(1, 2))[:, None, None]
        if it % 50 == 0 and np.max(np.linalg.norm(G, axis=(1, 2))) < 1e-9: break
    return X, it

def sym(N, n):
    A = rng.normal(size=(N, n, n)); A = np.triu(A, 1); return A+np.swapaxes(A, 1, 2)

print("random starts: fraction balanced, minority sizes vs binomial")
for n, N in [(3, 20000), (4, 20000), (5, 20000), (6, 20000), (8, 5000), (12, 1500)]:
    Z, it = flow(sym(N, n))
    s = np.sign(Z[:, 0, :]); s[:, 0] = 1
    tgt = s[:, :, None]*s[:, None, :]*(1-np.eye(n))/math.sqrt(n*(n-1))
    good = np.max(abs(Z-tgt), axis=(1, 2)) < 1e-6
    neg = (s < 0).sum(1); mn = np.minimum(neg, n-neg)
    obs = [float(np.mean(mn == j)) for j in range(n//2+1)]
    th = [math.comb(n, j)/2**(n-1)/(2 if 2*j == n else 1) for j in range(n//2+1)]
    # same pattern as the rank-one limit of X' = X^2?
    print(n, N, "balanced", good.mean(), "steps", it, np.round(obs, 4), np.round(th, 4))

print("agreement of faction pattern with top eigenvector of the start")
for n in [3, 4, 6, 10]:
    A = sym(4000, n); Z, _ = flow(A)
    s = np.sign(Z[:, 0, :]); s[:, 0] = 1
    v = np.linalg.eigh(A)[1][:, :, -1]; v = np.sign(v*np.sign(v[:, :1]))
    print(n, "exact agreement", np.mean(np.all(s == v, axis=1)))

print("escape from the conference state n=6, small symmetric noise")
N = 20000; E = sym(N, 6)
Z, it = flow(C6[None]+1e-3*E)
s = np.sign(Z[:, 0, :]); s[:, 0] = 1
q = np.einsum('ai,ij,aj->a', s, C6, s)
print("balanced pattern s by s^T C s:", {int(k): v/N for k, v in sorted(Counter(np.round(q)).items())})
allq = Counter(round(float(np.array((1,)+t)@C6@np.array((1,)+t))) for t in itertools.product((1, -1), repeat=5))
print("number of patterns:", dict(allq))

print("certified sublevel set: P(value > highest non-balanced critical value)")
for n in range(3, 9):
    A = sym(400000, n); A /= np.linalg.norm(A, axis=(1, 2))[:, None, None]
    v = np.einsum('aij,ajk,aki->a', A, A, A)
    c = 0 if n == 3 else (n-3)/math.sqrt((n-1)*(n-2))
    print(n, round(c, 5), float(np.mean(v > c)))
