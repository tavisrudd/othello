"""Shared helpers for the C1850 connection checks (floating point only)."""
import math
import numpy as np

def off(M):
    return M - np.diag(np.diag(M))

def sym_start(n, rng, dist="gauss"):
    A = rng.normal(size=(n, n)) if dist == "gauss" else rng.uniform(-1, 1, size=(n, n))
    X = np.triu(A, 1)
    return X + X.T

def unit(X):
    return X / np.linalg.norm(X)

def field(Z):
    F = off(Z @ Z)
    lam = np.sum(Z * F)
    return F - lam * Z, lam

def rk4(Z, h, f=field):
    k1, lam = f(Z)
    k2, _ = f(Z + 0.5 * h * k1)
    k3, _ = f(Z + 0.5 * h * k2)
    k4, _ = f(Z + h * k3)
    Z = Z + (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4)
    return Z / np.linalg.norm(Z), lam

def pass_level(n):
    return (n - 3) / math.sqrt((n - 1) * (n - 2))

def top_level(n):
    return (n - 2) / math.sqrt(n * (n - 1))

def signs_of(Z):
    """Sign vector s with s[0]=+1 if sign(Z) = s s^T off the diagonal, else None."""
    n = len(Z)
    s = np.sign(Z[0]).copy(); s[0] = 1
    if np.any(s == 0):
        return None
    S = np.outer(s, s)
    ok = np.all((np.sign(Z) == S) | np.eye(n, dtype=bool))
    return s if ok else None

def run_to_balance(Z, h=0.1, tmax=1e5, f=field, certify=True):
    """Integrate the sphere flow until lambda exceeds the highest unbalanced
    critical value (then the limit is the balanced state in that component).
    Returns (s or None, tau, Z)."""
    n = len(Z); Z = unit(Z); tau = 0.0
    lvl = pass_level(n) + 0.25 * (top_level(n) - pass_level(n))
    while tau < tmax:
        Z, lam = rk4(Z, h, f)
        tau += h
        if lam > lvl:
            return signs_of(Z), tau, Z
    return None, tau, Z

def basis(n):
    B = []
    for i in range(n):
        for j in range(i):
            E = np.zeros((n, n)); E[i, j] = E[j, i] = 2 ** -.5; B.append(E)
    return B

def hessian_spectrum(Z, dphi=None):
    """Eigenvalues of the linearised sphere flow at a unit equilibrium Z."""
    n = len(Z); Z = unit(Z); lam = np.trace(Z @ Z @ Z)
    B = basis(n)
    L = np.array([[np.sum(E * (Z @ F + F @ Z)) for F in B] for E in B]) - lam * np.eye(len(B))
    x = np.array([np.sum(E * Z) for E in B])
    U = np.linalg.svd(np.eye(len(B)) - np.outer(x, x))[0][:, :-1]
    return np.linalg.eigvalsh(U.T @ L @ U), np.linalg.norm(off(Z @ Z) - lam * Z)

def signature(w, t=1e-7):
    return int((w > t).sum()), int((abs(w) <= t).sum()), int((w < -t).sum())

def tight_frame(n, k, rng, iters=200000):
    V = rng.normal(size=(n, k))
    for _ in range(iters):
        V /= np.linalg.norm(V, axis=1)[:, None]; V *= math.sqrt(k / n)
        u, s, vt = np.linalg.svd(V, full_matrices=False)
        if np.max(abs(s - 1)) < 1e-13:
            break
        V = u @ vt
    return V @ V.T
