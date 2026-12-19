"""Data for Figure 1: the density at n = 5 on [-3/2, 3/2].

Run:  uv run --no-project --with mpmath python -I density5.py > ../draft/density5.dat
Inner interval: even Taylor series at 0 from d and f''(0) = d/3 - 80/(81 pi^2 d).
Outer interval: series K_1 sqrt(s)(1+...) at t_1 = 3/2, s = t_1-g.  The operator is that of
Proposition 2.2.  Checks: the two series meet at t_2, and the total mass is one.
"""
from mpmath import mp, mpf, sqrt, pi, gamma, ff
mp.dps = 40
# coefficients (in powers of g) of f, f', f'', f'''
C = [[0, mpf(40)/3], [-64, 0, mpf(472)/3], [0, -174, 0, 144], [9, 0, -58, 0, 24]]
t2 = 1/sqrt(mpf(6)); t1 = mpf(3)/2
d = gamma(mpf(1)/8)*gamma(mpf(3)/8)/(6*pi*gamma(mpf(5)/8)*gamma(mpf(7)/8))


def series(c, lam, init, NT, low):
    """Coefficients of s^lam(co_0 + co_1 s + ...); co_N is found at order s^(lam+N-low)."""
    co = list(init)
    for N in range(len(co), NT):
        acc = lead = mpf(0)
        for i in range(4):
            for j, x in enumerate(c[i]):
                m = N - low + i - j
                if m == N: lead += x*ff(lam+N, i)
                elif 0 <= m < N: acc += x*ff(lam+m, i)*co[m]
        co.append(-acc/lead)
    return co


def recentre(p):
    """p(t1 - s) in powers of s."""
    out = [mpf(0)]*len(p)
    for k, x in enumerate(p):
        for j in range(k+1): out[j] += x*mp.binomial(k, j)*t1**(k-j)*(-1)**j
    return out


inner = series(C, mpf(0), [d, mpf(0), (d/3 - 80/(81*pi**2*d))/2], 300, 3)
outc = [[(-1)**i*x for x in recentre(p)] for i, p in enumerate(C)]
outc[3][0] = mpf(0)
outer = series(outc, mpf(1)/2, [8/sqrt(135*pi**2)], 3000, 2)
fin = lambda g: mp.polyval(inner[::-1], g)
fout = lambda g: sqrt(t1-g)*mp.polyval(outer[::-1], t1-g)
h = mpf(1)/100                      # near t_2 the outer density is p - K_2 sqrt(h) + O(h)
K2 = sqrt(64*sqrt(mpf(6))/(45*pi**2))
gap = fout(t2+h) - (fin(t2+h) - K2*sqrt(h))
assert abs(gap) < mpf(5)/10**3, gap
mass = 2*(sum(x*t2**(m+1)/(m+1) for m, x in enumerate(inner))
          + sum(x*(t1-t2)**(m+mpf(3)/2)/(m+mpf(3)/2) for m, x in enumerate(outer)))
assert abs(mass-1) < mpf(1)/10**5, mass
w = t1-t2
pts = ([t2*i/40 for i in range(41)] + [t2+w*(mpf(i)/60)**2/2 for i in range(2, 61)]
       + [t1-w*(mpf(i)/60)**2/2 for i in range(59, -1, -1)])
val = [fin(x) if x < t2 + mpf(10)**-20 else fout(x) for x in pts]   # t_2 itself is inner
print('g f')
for x, v in list(zip(pts, val))[:0:-1]: print('%.6f %.6f' % (-x, v))
for x, v in zip(pts, val): print('%.6f %.6f' % (x, v))
