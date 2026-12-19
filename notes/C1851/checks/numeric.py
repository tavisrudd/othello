"""Numerical checks that do not use the differential equation or the critical constants.

Run:  uv run --no-project --with mpmath --with scipy python -I numeric.py
n = 5: quadrature from McKay's density at n = 4 and Geary's recursion (2.8), (2.14)-(2.15).
n = 7: values from the series solution in cold_numeric.py, tested by simulation.
The last lines compare every entry of Table 1 with ../draft/main.tex.
"""
import contextlib, io, math, os, sys
import numpy as np
from scipy import integrate, optimize, special
from mpmath import mp, mpf, sqrt, pi, gamma, nstr
mp.dps = 25
G = gamma
D = G(mpf(1)/8)*G(mpf(3)/8)/(6*pi*G(mpf(5)/8)*G(mpf(7)/8)); A = 9*D/20 + 4/(3*pi**2*D)

# McKay (1933), (36), in the form of Lawford (2026), (12); Geary (1947), (2.14)-(2.15).
e4 = 2/3**.5
# near zero use f_4(t) = log(6/|t|)/(2 pi) + O(t^2 log t), the logarithmic case of 2F1 at 1
f4 = lambda t: (special.hyp2f1(1/3, 2/3, 1, 1-.75*t*t)/(2*3**.5) if abs(t) > 1e-5
                else math.log(6/max(abs(t), 1e-300))/(2*math.pi))
assert abs(special.hyp2f1(1/3, 2/3, 1, 1-.75e-10)/(2*3**.5) - math.log(6e5)/(2*math.pi)) < 1e-8
S = lambda F, pts: sum(integrate.quad(F, u, v, epsabs=1e-9, epsrel=1e-9, limit=200)[0] for u, v in zip(pts, pts[1:]))
g0 = lambda x: (6*x**3-3*x)/(5**.5*(1-x*x)**1.5)       # value of G_4 at which G_5 = 0
end = optimize.brentq(lambda x: g0(x)-e4, .72, .9, xtol=1e-15)
cut = [0, 6**-.5, 2**-.5, end]
con = float(sqrt(mpf(4)/(5*pi))*G(2)/G(1.5))
print('n=4  mass', 2*S(f4, [0, e4]))
print('n=5  d quadrature', 2*con*S(lambda x: f4(min(abs(g0(x)), e4))/(1-x*x), cut), ' Gamma value', nstr(D, 16))
H = lambda c: abs(c) if abs(c) >= e4 else S(lambda t: f4(t)*abs(t-c), sorted([-e4, 0, c, e4]))
E1 = 2*S(lambda x: (2/float(pi))*(1-x*x)**.5 * (5**.5*(1-x*x)**1.5/2) * H(g0(x)), cut+[1])
print('     E|G| quadrature', E1, ' formula', nstr(A, 16))
V = {5: (D, A, 17*A/22 - 9*D/154)}
# n = 7 (and n = 5 again): sixty-digit reconstruction of the density by cold_numeric.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import cold_numeric as C
    solved = {n: C.run(n) for n in (5, 7)}
mp.dps = 25
V[7] = solved[7]
print('n=5  formulas minus reconstruction', *[nstr(x-y, 2) for x, y in zip(V[5], solved[5])])
d7, a7, b7 = V[7]
bra = 5*(9289*a7-10010*b7)-5442*d7
print('n=7  bracket', nstr(bra, 12), " f''(0) = -2/675 bracket =", nstr(-2*bra/675, 12))
print('     relative residual below 1e-18:', abs(bra**2 - 1575*d7*(100*a7-39*d7) - 2016000/pi**2)/bra**2 < 1e-18)
rows = {'Exact law': [], 'Pearson curve': [], 'Normal curve': []}
for n in (5, 7):
    m2 = mpf(6*(n-2))/((n+1)*(n+3)); m4 = mpf(108*(n-2)*(n*n+27*n-70))/((n+1)*(n+3)*(n+5)*(n+7)*(n+9))
    k = m4/m2**2
    dn = 1/sqrt(2*pi*m2); an = sqrt(2*m2/pi); bn = 2*m2*an
    if n == 7:
        assert abs(k-3) < 1e-20          # the four-moment Pearson curve is the normal curve
        dp, ap, bp, p = dn, an, bn, mp.inf
    else:
        p = (5*k-9)/(6-2*k); R = sqrt(m2*(2*p+3))     # density c (1-x^2/R^2)^p
        dp = gamma(p+1.5)/(R*sqrt(pi)*gamma(p+1)); ap = R*gamma(p+1.5)/(sqrt(pi)*gamma(p+2))
        assert abs(3*(2*p+3)/(2*p+5)-k) < 1e-20
        bp = ap*R**2/(p+2)
    print('n', n, 'var', nstr(m2, 8), 'kurt', nstr(k, 8), 'p', nstr(p, 8))
    for nm, v in (('exact', V[n]), ('PearsonII', (dp, ap, bp)), ('normal', (dn, an, bn))):
        print('  ', nm, *[nstr(z, 10) for z in v], ' rel% ', *[nstr(100*(z/q-1), 3) for z, q in zip(v, V[n])])
    for r_, v in zip(rows, (V[n], (dp, ap, bp), (dn, an, bn))): rows[r_] += list(v)
    print('   sd|G|', nstr(sqrt(m2-V[n][1]**2), 8))
    rng = np.random.default_rng(1851+n); s = []
    for _ in range(40):
        x = rng.normal(size=(500000, n)); x -= x.mean(1, keepdims=True)
        s.append(np.abs((x**3).mean(1)/(x**2).mean(1)**1.5))
    s = np.concatenate(s)
    print('   simulation E|G| %.6f +- %.6f  E|G|^3 %.6f +- %.6f' % (s.mean(), s.std()/len(s)**.5, (s**3).mean(), (s**3).std()/len(s)**.5))
here = os.path.dirname(os.path.abspath(__file__))
tex = open(os.path.join(here, '..', 'draft', 'main.tex')).read()
for r_, v in rows.items():
    line = r_ + ' & ' + ' & '.join('%.6f' % float(x) for x in v) + '\\\\'
    assert line in tex, line
    print(line, ' matches main.tex')
