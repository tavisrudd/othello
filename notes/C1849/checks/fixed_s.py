"""(1) Nondegenerate Eyring-Kramers time at fixed s from exact saddles and Hessians
    of the seven-cluster model, against the limiting formula.
(2) The O(sqrt(tau)) saddle splitting: coefficient e_s from the block sums.
  uv run --no-project --with mpmath python fixed_s.py
"""
from mpmath import mp, mpf, matrix, sqrt, exp, pi, det, eig, nstr, cosh
from model import Model, constants, QS, OM, kap

c = constants()
q, w = QS, OM
al, be, rho, U0 = w - 1 - q*(1 + w), 1 - w - q*(1 + w), c['rho'], c['U0']
U, W0 = -w*(w*w - 1) + w*U0/2 - 2*kap, w - 2*kap
es = 2*((al - rho)*(U - W0) + (al + rho)*(U + W0))
et = -4*(rho*w*w - q - 3)
print('e_s, e_t:', nstr(es, 10), nstr(et, 10), ' sign change at s/t =', nstr(-et/es, 8))
print('chi/sqrt(s) at t=0:', nstr(-es/sqrt(c['C0']*c['Bs']), 8),
      '; chi/sqrt(t) at s<<t:', nstr(-et/sqrt(c['C0']*c['Bt']), 8))
for s, t in (('1e-8', '0'), ('1e-10', '1e-8'), ('1e-8', '1e-8')):
    M = Model(s, t)
    sc = M.scales()
    X, _ = M.saddle(1, 1)
    Y, _ = M.saddle(-1, 1)
    chi = -(es*M.s + et*M.t)/sqrt(c['C0']*sc['ay'])
    print('  s,t', s, t, 'measured half-splitting/chi', nstr((M.dE(X) - M.dE(Y))/2/sc['D']/chi, 8))

print('\nfull Eyring-Kramers time T_EK(6 dims) over limiting formulas')
print('  L0 = (pi/4) unit exp(1/k);  L1 = L0/cosh(chi/k)')
for s in ('1e-1', '3e-2', '1.5e-2', '1e-3', '1e-4'):
    M = Model(s, 0)
    sc = M.scales()
    G = M.mobility()
    g0, H0 = M.grad_hess(matrix(6, 1))
    d0 = det(H0)
    unit = 1/(c['a']*M.s**2*sqrt(c['sx']*c['sy']*sc['ax']*sc['ay']))
    chi = -es*M.s/sqrt(c['C0']*sc['ay'])
    data = []
    for su in (1, -1):
        for sv in (1, -1):
            X, _ = M.saddle(su, sv)
            _, H = M.grad_hess(X)
            ev = eig(G*H, left=False, right=False)
            lam = min(mp.re(e) for e in ev)
            data.append((-lam*sqrt(d0/abs(det(H)))/(2*pi), M.dE(X)/sc['D']))
    for k in (mpf('.1'), mpf('.3'), mpf('.5'), mpf(1)):
        T = 1/sum(r*exp(-h/k) for r, h in data)/unit
        L0 = pi/4*exp(1/k)
        print(f'  s={s} k={nstr(k, 3)} T_EK/unit={nstr(T, 7)} /L0={nstr(T/L0, 6)} /L1={nstr(T/L0*cosh(chi/k), 6)}')
