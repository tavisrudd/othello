"""Split state with n noisy oscillators (clusters 20m x6, 33m; block-constant links of
the exact path-corrected network).  Tests the thermal tilt at the split state.
Leading prediction: tilt h = 2T/T_c, mean u = x/L_x = h/2, state lost at T=T_c.
  uv run --no-project --with mpmath --with numpy --with numba python split_n.py
"""
import numpy as np
from numba import njit, prange, set_num_threads
from model import Model, constants
set_num_threads(10)


@njit(parallel=True, fastmath=True)
def run(paths, T, dt, steps, every, ph, mP, nc, seed):
    st = np.zeros(8, np.int64)
    for c in range(7):
        st[c + 1] = st[c] + nc[c]
    N = st[7]
    X = np.zeros((paths, steps//every))
    q = np.sqrt(2*T*dt)
    S0, C0 = np.sin(ph), np.cos(ph)
    for p in prange(paths):
        np.random.seed(seed + p)
        e = np.zeros(N)                       # displacement from the cluster phase
        for n in range(steps):
            sn, cs = np.sin(e), np.cos(e)
            S, C = np.zeros(7), np.zeros(7)
            for c in range(7):
                a = sn[st[c]:st[c+1]].mean()
                b = cs[st[c]:st[c+1]].mean()
                S[c], C[c] = S0[c]*b + C0[c]*a, C0[c]*b - S0[c]*a
            for c in range(7):
                a = b = 0.
                for d in range(7):
                    a += mP[c, d]*S[d]
                    b += mP[c, d]*C[d]
                fa, fb = a*C0[c] - b*S0[c], a*S0[c] + b*C0[c]
                for i in range(st[c], st[c+1]):
                    e[i] += (fa*cs[i] - fb*sn[i])*dt + q*np.random.standard_normal()
            if (n + 1) % every == 0:
                A = e[st[0]:st[2]].mean()
                Cc = e[st[4]:st[6]].mean()
                X[p, (n + 1)//every - 1] = (A - Cc)/2
    return X


K = {k: float(v) for k, v in constants().items()}
s, m = .1, 40
M = Model(s, 0)
sc = {k: float(v) for k, v in M.scales().items()}
mass = np.array([float(v) for v in M.m])
ph = np.array([float(v) for v in M.ph])
P = np.array([[float(M.P[i, j]) for j in range(7)] for i in range(7)])
np.fill_diagonal(P, 1.)
nc = np.array([20*m]*6 + [33*m])
q = K['rho'] - 1
Tc = 2*K['a']*s**4*sc['ax']*np.sqrt(sc['ay'])/((1 - q)*np.sqrt(K['K']))
print('T_c', Tc, 'coefficient at t=0', Tc/s**5.5, 'n', nc.sum())
for f in (0., .15, .3, 1.5, 3.):
    X = run(40, f*Tc, .25, 16000, 1600, ph, mass[None, :]*P, nc, 3)/sc['Lx']
    print(f'T/T_c={f}: predicted u={f if f < 1 else "lost"}; median u at t=400..4000:',
          np.round(np.median(X, 0), 2), 'se(last)', round(float(X[:, -1].std()/40**.5), 3),
          'share u>2:', np.mean(X[:, -1] > 2), 'share u<-2:', np.mean(X[:, -1] < -2), flush=True)
