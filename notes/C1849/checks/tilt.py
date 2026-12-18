"""Entropic tilt check: N=153 m oscillators, unsplit corners (40,40,40,33)m, all-to-all
block couplings (1 inside, (1+q)/2 on AB,BC, 1 on CW,WA), started at the square.
Gaussian prediction d<x>/dt = T(1-q)/4 for x=(A-C)/2 after internal relaxation.
  uv run --no-project --with numpy --with numba python tilt.py
"""
import numpy as np
from numba import njit, prange, set_num_threads
set_num_threads(10)


@njit(parallel=True, fastmath=True)
def run(paths, T, dt, steps, every, w, seed, n0, nw):
    nrec = steps//every
    X = np.zeros((paths, nrec))
    st = np.array([0, n0, 2*n0, 3*n0, 3*n0 + nw])
    N = 3*n0 + nw
    q = np.sqrt(2*T*dt)
    for p in prange(paths):
        np.random.seed(seed + p)
        th = np.zeros(N)
        for c in range(4):
            th[st[c]:st[c+1]] = c*np.pi/2
        S, C = np.zeros(4), np.zeros(4)
        for n in range(steps):
            sn, cs = np.sin(th), np.cos(th)
            for c in range(4):
                S[c] = sn[st[c]:st[c+1]].sum()/N
                C[c] = cs[st[c]:st[c+1]].sum()/N
            for c in range(4):
                a = b = 0.
                for d in range(4):
                    a += w[c, d]*S[d]
                    b += w[c, d]*C[d]
                for i in range(st[c], st[c+1]):
                    th[i] += (a*cs[i] - b*sn[i])*dt + q*np.random.standard_normal()
            if (n + 1) % every == 0:
                X[p, (n+1)//every - 1] = (th[0:n0].mean() - th[2*n0:3*n0].mean())/2 + np.pi/2
    return X



def case(name, n0, nw, T, paths):
    r = 2*nw/n0                          # rho, so that AB and AW pulls balance
    w = np.eye(4)
    for i, j, v in ((0, 1, r/2), (1, 2, r/2), (2, 3, 1.), (3, 0, 1.)):
        w[i, j] = w[j, i] = v
    X = run(paths, T, .1, 400, 40, w, 7, n0, nw)
    print(f'{name} T={T}: predicted slope {T*(2 - r)/4:.4g};  <x(t)> at t=4,8,..,40:',
          np.round(X.mean(0), 5), 'se', np.round(X[:, [2, -1]].std(0)/paths**.5, 5), flush=True)


case('symmetric control rho=2, N=160', 40, 40, .02, 10000)
for m, p in ((1, 20000), (4, 6000), (16, 1500)):
    for T in (.005, .02):
        case(f'rho=1.65, N={153*m}', 40*m, 33*m, T, p)
