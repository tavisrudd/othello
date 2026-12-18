"""Cold referee numerics, independent of exact.py / numeric.py and of the first integral Q.

Run:  uv run --no-project --with mpmath --with numpy python -I cold_numeric.py [--mc]

Method.  The density is rebuilt from the differential equation alone, by Frobenius
series at the critical values glued by matching jets at interior points:
  * start at t_1 with the single input  f ~ K_1 (t_1-g)^nu  (Lemma 3.1, k = 1);
  * at each later t_k the split into analytic part + half-integer part is COMPUTED
    by solving a linear system for the jets; the coefficient of the half-integer part
    is then compared with +-K_k of Lemma 3.1 (so K_k/K_1 is tested, not assumed);
  * one-sidedness is tested (the half-integer coefficient on the smooth side should be 0);
  * for n = 7 the inner coefficient at t_3 is fixed by f'(0) = 0 and tested by f'''(0) = 0.
Moments are then obtained by termwise integration of the series, so total mass 1,
E G^2 and E G^4 test K_1 and the operator; d, E|G|, E|G|^3 test the two theorems.
The operators are typed from the manuscript displays (2.4) and (5.1).
"""
import sys
from mpmath import mp, mpf, sqrt, pi, gamma, binomial, matrix, lu_solve, nstr, ff

mp.dps = 60
NT = 700


def polymul(a, b):
    out = [mpf(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i+j] += x*y
    return out


def polyadd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0) for i in range(n)]


def polyder(a): return [i*a[i] for i in range(1, len(a))] or [mpf(0)]


def shift(p, t, sg):
    """coefficients in s of p(t + sg*s)."""
    out = [mpf(0)]*len(p)
    for k, c in enumerate(p):
        for j in range(k+1): out[j] += c*binomial(k, j)*t**(k-j)*sg**j
    return out


class Local:
    """Series solutions of L y = 0 in s = sg*(g - t)."""
    def __init__(self, L, t, sg):
        self.t, self.sg, self.r = t, sg, len(L)-1
        self.c = [shift(p, t, sg) for p in L]
        assert abs(self.c[self.r][0]) < mpf(10)**(-mp.dps+8)

    def series(self, lam, init):
        r, c, sg = self.r, self.c, self.sg
        co = list(init)
        start = len(co)
        for N in range(start, NT):
            # equation at power s^{lam+N-r+1}
            lead = sg**r*c[r][1]*ff(lam+N, r) + sg**(r-1)*c[r-1][0]*ff(lam+N, r-1)
            acc = mpf(0)
            for i in range(r+1):
                ci = c[i]
                for j in range(len(ci)):
                    m = N-r+1+i-j
                    if 0 <= m < N and ci[j] != 0:
                        acc += ci[j]*sg**i*ff(lam+m, i)*co[m]
            co.append(-acc/lead)
        return co

    def basis(self, nu):
        r = self.r
        an = []
        for k in range(r-1):
            init = [mpf(1) if i == k else mpf(0) for i in range(r-1)]
            an.append((mpf(0), self.series(mpf(0), init)))
        return an, (nu, self.series(nu, [mpf(1)]))


def jet(t, sg, lam, co, gpt, order):
    """derivatives 0..order-1 in g at gpt of s^lam sum co_m s^m (s>0), or of
    |s|^lam sum co_m s^m when s<0 and lam is not an integer."""
    s = sg*(gpt-t)
    if s < 0 and lam != int(lam):
        co = [x*(-1)**m for m, x in enumerate(co)]; sg = -sg; s = -s
    out = []
    for i in range(order):
        tot = mpf(0)
        for m, x in enumerate(co):
            if x == 0: continue
            e = lam+m
            w = ff(e, i)
            if w == 0: continue
            tot += x*w*s**(e-i)
        out.append(sg**i*tot)
    return out


def integral(t, sg, lam, co, ga, gb, p):
    """int_{ga}^{gb} g^p * (|s|^lam sum co_m s^m) dg, termwise."""
    sa, sb = sg*(ga-t), sg*(gb-t)
    if min(sa, sb) < -mpf(10)**(-40) and lam != int(lam):
        co = [x*(-1)**m for m, x in enumerate(co)]; sg = -sg; sa, sb = -sa, -sb
    sa, sb = (max(sa, 0), max(sb, 0)) if lam != int(lam) else (sa, sb)
    tot = mpf(0)
    for m, x in enumerate(co):
        if x == 0: continue
        for i in range(p+1):
            e = lam+m+i+1
            tot += x*binomial(p, i)*t**(p-i)*sg**i*(sb**e-sa**e)/e
    return sg*tot


def Kc(n, k):
    vol = 2*pi**(mpf(n-1)/2)/gamma(mpf(n-1)/2)
    ck = mpf(3*n)/(2*sqrt(k*(n-k)))
    return binomial(n, k)*pi**(mpf(n-2)/2)/(vol*gamma(mpf(n-2)/2)*ck**(mpf(n-2)/2))


def run(n):
    q = lambda a, b=1: mpf(a)/b
    if n == 5:
        A = polymul([-9, 0, 4], [-1, 0, 6]); K = [-6, 0, q(40, 3)]
        A1, A2 = polyder(A), polyder(polyder(A))
        L = [[x/2 for x in polyder(K)], polyadd([x/2 for x in A2], K), [q(3, 2)*x for x in A1], A]
    else:
        A = polymul(polymul([-25, 0, 6], [-9, 0, 10]), [-1, 0, 12])
        L = [[0, -q(2800, 9)], [q(400, 9)*x for x in [-96, 0, 263]], [0, -60*961, 0, 60*920],
             [20*632, 0, -20*4669, 0, 20*2260], [q(5, 2)*x for x in polyder(A)], A]
    L = [[mpf(x) for x in p] for p in L]
    r = n-2; nu = mpf(n-4)/2; w = (n-1)//2
    tk = [mpf(n-2*k)/sqrt(k*(n-k)) for k in range(1, w+1)]
    pieces = []     # (t, sg, lam, coeffs, g_lo, g_hi)
    print('n = %d' % n)
    # --- outermost interval: f = K_1 (t_1-g)^nu (1+...)
    loc = Local(L, tk[0], -1)
    _, (lam, co) = loc.basis(nu)
    cur = [(tk[0], -1, lam, [Kc(n, 1)*x for x in co])]
    hi = tk[0]
    for k in range(2, w+1):
        t = tk[k-1]; nxt = tk[k] if k < w else -t
        # matching point on the right of t_k, well inside both discs
        gm = t + mpf('0.3')*min(tk[k-2]-t, t-nxt)/mpf('0.66') if n == 7 and k == 2 else t + (tk[k-2]-t)*mpf('0.32')
        J = [sum(x) for x in zip(*[jet(*pc, gm, r) for pc in cur])]
        loc = Local(L, t, 1)
        an, sing = loc.basis(nu)
        cols = [jet(t, 1, l, c, gm, r) for l, c in an] + [jet(t, 1, sing[0], sing[1], gm, r)]
        M = matrix(r, r)
        for i in range(r):
            for j in range(r): M[i, j] = cols[j][i]
        x = lu_solve(M, matrix(J))
        y = x[r-1]
        for pc in cur: pieces.append(pc + (gm, hi))
        right_sing = (k % 2 == 0)            # manuscript: singular term at s=(-1)^k (g-t_k) > 0
        print('  t_%d: half-integer coefficient on the right = %s ;  on the right Lemma 3.1 predicts %s'
              % (k, nstr(y, 25), nstr((-1)**((n-2-(k-1 if (k-1) % 2 else n-k-1))//2)*Kc(n, k), 25) if right_sing else '0'))
        anal = [(t, 1, l, [x[i]*v for v in c]) for i, (l, c) in enumerate(an)]
        # sum analytic basis into one series
        tot = [sum(a[3][m] for a in anal) for m in range(NT)]
        cur = [(t, 1, mpf(0), tot)]
        pieces.append((t, 1, sing[0], [y*v for v in sing[1]], t, gm))
        pieces.append((t, 1, mpf(0), tot, t, gm))
        hi = t
        if not right_sing:
            # singular term lives on the left: |s|^nu beta, coefficient from evenness f'(0)=0
            j0 = jet(t, 1, mpf(0), tot, mpf(0), r)
            js = jet(t, 1, sing[0], sing[1], mpf(0), r)
            wcoef = -j0[1]/js[1]
            print('  t_%d: inner coefficient from f\'(0)=0: %s ; Lemma 3.1 predicts +-%s ; check f\'\'\'(0) = %s'
                  % (k, nstr(wcoef, 25), nstr(Kc(n, k), 25), nstr(j0[3]+wcoef*js[3], 5)))
            cur.append((t, 1, sing[0], [wcoef*v for v in sing[1]]))
    for pc in cur: pieces.append(pc + (mpf(0), hi))
    j0 = [sum(x) for x in zip(*[jet(*pc, mpf(0), r) for pc in cur])]
    d = j0[0]; f2 = j0[2]
    print('  f\'(0) = %s   d = %s   f\'\'(0) = %s' % (nstr(j0[1], 5), nstr(d, 22), nstr(f2, 22)))
    mom = lambda p: 2*sum(integral(t, sg, lam, co, ga, gb, p) for (t, sg, lam, co, ga, gb) in pieces)
    m0, m1, m2, m3, m4 = [mom(p) for p in range(5)]
    N = mpf(n)
    print('  mass-1 = %s  EG^2-3/8 = %s  EG^4-classical = %s' % (
        nstr(m0-1, 5), nstr(m2-mpf(3)/8, 5),
        nstr(m4-108*(N-2)*(N*N+27*N-70)/((N+1)*(N+3)*(N+5)*(N+7)*(N+9)), 5)))
    print('  E|G| = %s   E|G|^3 = %s' % (nstr(m1, 22), nstr(m3, 22)))
    print('  sd|G| = %s   adjusted mean = %s' % (nstr(sqrt(m2-m1**2), 8), nstr(sqrt(N*(N-1))/(N-2)*m1, 8)))
    if n == 5:
        dG = gamma(mpf(1)/8)*gamma(mpf(3)/8)/(6*pi*gamma(mpf(5)/8)*gamma(mpf(7)/8))
        print('  d - Gamma value = %s' % nstr(d-dG, 5))
        print('  residual of (1.1): %s' % nstr(d*(20*m1-9*d)-80/(3*pi**2), 5))
        print('  residual of 154E|G|^3=119E|G|-9d: %s' % nstr(154*m3-119*m1+9*d, 5))
        print('  corollary value: %s' % nstr(9*dG/20+4/(3*pi**2*dG), 22))
        print('  residual of (4.2) [18 d f2 - 6 d^2 + 160/(9pi^2)]: %s' % nstr(18*d*f2-6*d*d+160/(9*pi**2), 5))
    else:
        br = 5*(9289*m1-10010*m3)-5442*d
        print('  bracket = %s  (-675/2 f2 = %s)' % (nstr(br, 15), nstr(-mpf(675)/2*f2, 15)))
        print('  residual of (1.4): %s  (relative %s)' % (nstr(br**2-1575*d*(100*m1-39*d)-2016000/pi**2, 5),
              nstr((br**2-1575*d*(100*m1-39*d)-2016000/pi**2)/br**2, 5)))
        print('  normal comparison: E|G| ratio %s  d ratio %s' % (nstr(sqrt(3/(4*pi))/m1, 8), nstr(1/sqrt(2*pi*mpf(3)/8)/d, 8)))
    return d, m1, m3


for n in (5, 7):
    run(n)

if '--mc' in sys.argv:
    import numpy as np
    for n in (5, 7):
        rng = np.random.default_rng(20261218+n); tot = 0; s1 = s2 = s3 = s6 = 0.0; c0 = 0; hw = 0.01
        for _ in range(200):
            x = rng.normal(size=(1000000, n)); x -= x.mean(1, keepdims=True)
            gg = np.abs((x**3).mean(1)/(x**2).mean(1)**1.5)
            tot += len(gg); s1 += gg.sum(); s2 += (gg**2).sum(); s3 += (gg**3).sum(); s6 += (gg**6).sum(); c0 += (gg < hw).sum()
        a = s1/tot; b = s3/tot
        print('MC n=%d N=%d: E|G| %.6f +- %.6f  E|G|^3 %.6f +- %.6f  density near 0 %.5f +- %.5f' % (
            n, tot, a, ((s2/tot-a*a)/tot)**.5, b, ((s6/tot-b*b)/tot)**.5, c0/tot/(2*hw), (c0**.5)/tot/(2*hw)))
