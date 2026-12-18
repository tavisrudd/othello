"""Monte Carlo checks (Euler-Maruyama, numba).

  full     seven weighted clusters, exact path-corrected network, box exit
  rot3     three rotations: energy C0 Z^2 + J XYZ at temperature th
  square   degenerate square, energy XYZ: constant of the eps^(-1/3) law
  tss      the 8-oscillator graph of Townsend-Stillman-Strogatz with noise
Usage: uv run --no-project --with mpmath --with numpy --with numba python mc.py MODE
       (mode full takes an optional s in {0.1, 0.03, 0.015})
"""
import sys
import numpy as np
from numba import njit, prange, set_num_threads

set_num_threads(10)


@njit(parallel=True, fastmath=True)
def full_run(paths, m, ph, P, eps, dt, bx, by, tmax, seed):
    out = np.zeros(paths)
    side = np.zeros(paths)
    W = np.zeros((7, 7))
    for i in range(7):
        for k in range(7):
            W[i, k] = m[k]*P[i, k] if i != k else 0.
    S, C = np.sin(ph), np.cos(ph)
    sg = np.sqrt(2*eps*dt/m)
    for p in prange(paths):
        np.random.seed(seed + p)
        e = np.zeros(7)
        t = 0.
        while t < tmax:
            # sin and cos of small displacements, keeps full relative accuracy
            f = np.zeros(7)
            for i in range(7):
                for k in range(i):
                    if P[i, k] != 0:
                        dl = e[i] - e[k]
                        sd = np.sin(dl)
                        cm = -2*np.sin(dl/2)**2
                        s0 = S[i]*C[k] - C[i]*S[k]
                        c0 = C[i]*C[k] + S[i]*S[k]
                        # sin(a+dl)-sin(a); the equilibrium part sums to zero exactly
                        q = P[i, k]*(s0*cm + c0*sd)
                        f[i] -= m[k]*q
                        f[k] += m[i]*q
            for i in range(7):
                e[i] += f[i]*dt + sg[i]*np.random.standard_normal()
            t += dt
            A = .5*(e[0] + e[1])
            B = .5*(e[2] + e[3])
            Cc = .5*(e[4] + e[5])
            x, y = (A - Cc)/2, (e[6] - B)/2
            if abs(x) > bx or abs(y) > by:
                side[p] = np.sign(x)
                break
        out[p] = t
    return out, side


@njit(parallel=True, fastmath=True)
def rot_run(paths, c0, J, g, gyz, th, h0, rmax, seed):
    """dX=-G grad(c0 Z^2+J XYZ)+sqrt(2 th G) dB; adaptive step in the outer region."""
    out = np.zeros(paths)
    a = np.sqrt(g[1])
    b = gyz/a
    c = np.sqrt(g[2] - b*b)
    for p in prange(paths):
        np.random.seed(seed + p)
        x = y = z = t = 0.
        while True:
            r2 = x*x + y*y + z*z
            if r2 > rmax*rmax:
                break
            dt = h0/(1 + np.sqrt(r2)*J + 2*c0)
            fx, fy, fz = -J*y*z, -J*x*z, -J*x*y - 2*c0*z
            q = np.sqrt(2*th*dt)
            n1, n2, n3 = np.random.standard_normal(), np.random.standard_normal(), np.random.standard_normal()
            x += g[0]*fx*dt + q*np.sqrt(g[0])*n1
            y += (g[1]*fy + gyz*fz)*dt + q*a*n2
            z += (g[2]*fz + gyz*fy)*dt + q*(b*n2 + c*n3)
            t += dt
        out[p] = t
    return out


@njit(parallel=True, fastmath=True)
def tss_run(paths, D, dt, seed, delta):
    out = np.zeros(paths)
    q = np.sqrt(2*D*dt)
    for p in prange(paths):
        np.random.seed(seed + p)
        th = np.zeros(8)
        for i in range(8):
            th[i] = i*np.pi/2
        if delta > 0:
            v = np.random.standard_normal(8)
            v = v/np.sqrt((v*v).sum())*delta*np.random.random()**(1/8)
            th += v
        t = 0.
        while True:
            f = np.zeros(8)
            for i in range(8):
                for k in range(i):
                    if (i - k) % 4 != 2:
                        w = np.sin(th[k] - th[i])
                        f[i] += w
                        f[k] -= w
            for i in range(8):
                th[i] += f[i]*dt + q*np.random.standard_normal()
            t += dt
            if abs(np.exp(1j*th).sum())/8 > .9:
                break
        out[p] = t
    return out


def ms(a):
    return f'{a.mean():.5g} +- {a.std()/len(a)**.5:.2g}'


mode = sys.argv[1]
if mode == 'full':
    from model import Model, constants
    from backward2d import rich
    c = constants()
    K = {k: float(v) for k, v in c.items()}
    chi_s = 2.606824/np.sqrt(K['C0']*K['Bs'])
    R0 = np.sqrt(K['Bs']*K['sy']/(K['As']*K['sx']))
    for s, kk, paths in ((.1, (.3, .5, 1), 4000), (.03, (.35, .5, 1), 2000), (.015, (.5, 1), 1000)):
        if len(sys.argv) > 2 and float(sys.argv[2]) != s:
            continue
        M = Model(s, 0)
        sc = {k: float(v) for k, v in M.scales().items()}
        m = np.array([float(v) for v in M.m])
        ph = np.array([float(v) for v in M.ph])
        P = np.array([[float(M.P[i, j]) for j in range(7)] for i in range(7)])
        unit = 1/(K['a']*s*s*np.sqrt(K['sx']*K['sy']*sc['ax']*sc['ay']))
        for k in kk:
            # dt=0.5 (breathing rate is 2a=0.26); slower runs use 1
            dt = .5 if s > .02 else 1.
            t, sd = full_run(paths, m, ph, P, k*sc['D'], dt, 3*sc['Lx'], 3*sc['Ly'], 1e12, 11)
            t = t/unit
            lim = float(rich(k, R0, 3.)[0])
            dl = chi_s*np.sqrt(s)/k
            print(f's={s} k={k}: full {ms(t)}  2D limit {lim:.5g}  ratio {t.mean()/lim:.4f}  '
                  f'EK {np.pi/4*np.exp(1/k):.5g}  share x<0 {np.mean(sd<0):.3f} (pred {1/(1+np.exp(-2*dl)):.3f})', flush=True)
elif mode == 'rot3':
    from model import constants
    K = {k: float(v) for k, v in constants().items()}
    g = np.array([.25, .2764629, .5264629])
    print('time unit 1/(a s^2); th = eps/(a^2 s^6)')
    for th in (.003, .01, .03, .1, .3, 1, 10, 100, 1e4, 1e6):
        l = max((th/K['J'])**(1/3), (th*K['C0']/K['J']**2)**.25)
        h = .02 if th <= 100 else .02/ (th/100)**(1/3)
        t = rot_run(20000, K['C0'], K['J'], g, -.026462904, th, .02, 40*l + 2, 5)
        print(f'th={th:g} T={ms(t)}  T*th^(1/2)={t.mean()*th**.5:.4f}  T*th^(1/3)={t.mean()*th**(1/3):.4f}', flush=True)
elif mode == 'square':
    # X = (eps/J)^(1/3) scale: dX=-G grad(XYZ)dt+sqrt(2G)dB.
    for name, g, b, Jc in (('split masses q*, unit 1/a', np.array([.25, .2764629, .5264629]), -.026462904, None),
                           ('equal quarters', np.array([2., 2., 4.]), 0., .25)):
        for h0, rm in ((.02, 20.), (.01, 20.), (.01, 40.)):
            sc = g.max()
            t = rot_run(100000, 0., 1., g/sc, b/sc, 1., h0, rm, 9)/sc
            print(name, 'h0', h0, 'rmax', rm, 'mean', ms(t), 'sd/mean', round(t.std()/t.mean(), 3),
                  '' if Jc is None else f'c_sq = mean*J^(-2/3) = {t.mean()*Jc**(-2/3):.4f}', flush=True)
elif mode == 'tss':
    print('noise only (start exactly at the square)')
    for D in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7):
        t = tss_run(4000, D, .02, 3, 0.)
        print(f'D={D:g} T={ms(t)} T*(8D)^(1/3)={t.mean()*(8*D)**(1/3):.4f}', flush=True)
    print('random start in ball radius delta, D=0 and D=1e-6; median and mean')
    for d in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3):
        for D in (0., 1e-6):
            t = tss_run(1000, D, .05, 3, d)
            print(f'delta={d:g} D={D:g} median={np.median(t):.5g} mean={ms(t)} median*delta={np.median(t)*d:.3f}', flush=True)
