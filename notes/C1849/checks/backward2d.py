"""Mean exit time of the limiting two-dimensional diffusion, by finite volumes.

Potential V(u,v)=u^2+v^2-u^2 v^2, temperature k = eps/D, mobilities (1/R, R)
in the time unit 1/sqrt(g_u g_v), R=sqrt(g_v/g_u).  Solves
   k/R u_uu - V_u/R u_u + k R u_vv - R V_v u_v = -1
on the quarter box [0,L]^2, reflecting on the axes (V is even in each variable),
zero on u=L or v=L.  Scharfetter-Gummel (exponentially fitted) edge rates, so
the steep outer potential is harmless.  Two grids and Richardson extrapolation.
  uv run --no-project --with numpy --with scipy python backward2d.py
"""
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla


def bern(x):
    out = np.ones_like(x)
    b = np.abs(x) > 1e-8
    xb = np.clip(x[b], -700, 700)
    out[b] = xb/np.expm1(xb)
    out[~b] = 1 - x[~b]/2
    return out


def solve(k, R, L, n, well=False):
    h = L/n                                  # cell centres (i+1/2)h
    c = (np.arange(n) + .5)*h
    U, W = np.meshgrid(c, c, indexing='ij')
    V = U*U + W*W - U*U*W*W
    N = n*n
    idx = np.arange(N).reshape(n, n)
    diag = np.zeros(N)
    I, J, A = [], [], []
    for ax, g in ((0, 1/R), (1, R)):
        a = idx[:-1, :] if ax == 0 else idx[:, :-1]
        b = idx[1:, :] if ax == 0 else idx[:, 1:]
        a, b = a.ravel(), b.ravel()
        dV = (V.ravel()[b] - V.ravel()[a])/k
        rab, rba = g*k/h**2*bern(dV), g*k/h**2*bern(-dV)
        I += [a, b]
        J += [b, a]
        A += [-rab, -rba]
        np.add.at(diag, a, rab)
        np.add.at(diag, b, rba)
        e = idx[-1, :] if ax == 0 else idx[:, -1]   # absorbing face at distance h/2
        x, y = (np.full(n, L), c) if ax == 0 else (c, np.full(n, L))
        Vf = x*x + y*y - x*x*y*y
        diag[e] += 2*g*k/h**2*bern((Vf - V.ravel()[e])/k)
    M = sp.csc_matrix((np.concatenate(A + [diag]),
                       (np.concatenate(I + [np.arange(N)]), np.concatenate(J + [np.arange(N)]))), shape=(N, N))
    sol = sla.spsolve(M, np.ones(N), permc_spec='MMD_AT_PLUS_A').reshape(n, n)
    # value at origin: even function, extrapolate quadratically from first two cells
    t0 = sol[0, 0] - (sol[1, 0] - sol[0, 0])/8 - (sol[0, 1] - sol[0, 0])/8
    if well:
        w = np.exp(-V/k)*(U < 1)*(W < 1)
        return t0, (sol*w).sum()/w.sum()
    return t0


def rich(k, R, L, n=300, **kw):
    a, b = np.array(solve(k, R, L, n, **kw)), np.array(solve(k, R, L, 2*n, **kw))
    return (4*b - a)/3, abs(b - a)


if __name__ == '__main__':
    R0 = float(np.sqrt(1.145502))           # t=0 branch, from model.py constants
    ek = lambda k: np.pi/4*np.exp(1/k)
    print('R at t=0:', R0)
    print('   k     T(origin)   [grid diff]   T/EK     (T/EK-1)/k   T*sqrt(k)')
    for k in (.06, .08, .1, .125, .15, .2, .25, .3, .4, .5, .7, 1, 2, 5, 20, 100, 1000, 1e4):
        L = max(3., 5*k**.25)
        t, e = rich(k, R0, L)
        print(f'{k:8g} {t:12.6g} {e:9.1e} {t/ek(k):9.5f} {(t/ek(k)-1)/k:9.4f} {t*np.sqrt(k):9.5f}', flush=True)
    print('box dependence k=1:', [float(rich(1, R0, L)[0]) for L in (3, 5, 7)],
          ' k=0.2:', [float(rich(.2, R0, L)[0]) for L in (2, 3, 5)])
    print('anisotropy at k=0.2, 1, 100 for R^2 = 1, 1.2075, 4:',
          [[round(float(rich(k, r**.5, max(3, 5*k**.25))[0]), 5) for k in (.2, 1, 100)] for r in (1, 1.2075, 4)])
