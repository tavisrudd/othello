"""Numerical checks that do not use the differential equation or the critical constants.

Run:  uv run --no-project --with mpmath --with scipy python -I numeric.py
n = 5: quadrature from McKay's density at n = 4 and Geary's recursion (2.8), (2.14)-(2.15).
n = 7: simulation, plus the values d, a, b printed by notes/C1847/checks/referee_odd.py 7.
"""
import math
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
V = {5: (D, A, 17*A/22 - 9*D/154),
     7: (mpf('0.667004083849069593'), mpf('0.485609835558516925'), mpf('0.368568846248262666'))}
d7, a7, b7 = V[7]
r = (5*(9289*a7-10010*b7)-5442*d7)**2 - 1575*d7*(100*a7-39*d7) - 2016000/pi**2
print('n=7  sign of square-root argument', 5*(9289*a7-10010*b7)-5442*d7 > 0, ' residual', nstr(r, 3))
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
    print('   sd|G|', nstr(sqrt(m2-V[n][1]**2), 8))
    rng = np.random.default_rng(1851+n); s = []
    for _ in range(40):
        x = rng.normal(size=(500000, n)); x -= x.mean(1, keepdims=True)
        s.append(np.abs((x**3).mean(1)/(x**2).mean(1)**1.5))
    s = np.concatenate(s)
    print('   simulation E|G| %.6f +- %.6f  E|G|^3 %.6f +- %.6f' % (s.mean(), s.std()/len(s)**.5, (s**3).mean(), (s**3).std()/len(s)**.5))
