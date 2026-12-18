# Referee check for notes/C1847/odd.org, independent of the other scripts in this directory.
# Run: uv run --no-project --with sympy --with mpmath python referee_odd.py N      (N = 5, 7 or 9)
#
# Inputs used: only the exact even moments of tau = sum y_i^3 / (sum y_i^2)^(3/2) (y = centred normal sample),
# the existence clause of thm:moments (width w, degree r), and the local exponents at the critical values.
# The jump formula, the constants K_k and the intersection form of skewness-distribution are NOT used to
# build the density; they are compared with what the moments force.
#
# Part A  exact moments, unique recurrence, dual scalar ODE of order r.
# Part B  physical density: on each interval a solution; across c_k the analytic part continues and the
#         coefficient of the |t-c_k|^nu solution is free on the left. The w unknowns are fixed by evenness
#         at zero and total mass one. Checks: further exact moments; one-sidedness; amplitudes against K_k.
# Part C  complex germs at a base point in the upper half-plane along upper paths: V_k from the paper's
#         normalisation; tests sum V_k = 0 and F_k - F_{k-1} = V_k; the invariant symmetric form S solved
#         from "V_k is orthogonal to the solutions analytic at t_k"; Gram matrix against prop:cycle-intersections;
#         B(F_j,F_j) against 2[1-(-1)^j C(n-1,j)].
# Part D  explicit relations of odd.org section 2 at n = 5 and 7 with d, a, b computed here.
import sys
from fractions import Fraction as Fr
from math import comb, factorial
import sympy as sp
import mpmath as mp

n = int(sys.argv[1]); w = (n - 1) // 2; r = -(-n // 3) - (-n // 2) - 2
mp.mp.dps = 55; NT = 190; RHO = mp.mpf('0.4')
nu = mp.mpf(n - 4) / 2

# ---------------- Part A: exact moments ----------------
K = (w + 1) * (r + 1) + w + 6
J2 = 2 * K
def dfact(m):  # (2m-1)!!
    x = 1
    for i in range(1, 2 * m, 2): x *= i
    return x
g = [Fr(dfact(3 * p), factorial(2 * p)) for p in range(K + 1)]     # E X^{6p}/(2p)!  in z^{2p}
ser = [Fr(1)] + [Fr(0)] * K
for _ in range(n):
    ser = [sum(ser[i] * g[q - i] for i in range(q + 1)) for q in range(K + 1)]
ES = [ser[j] * factorial(2 * j) for j in range(K + 1)]              # E (sum X_i^3)^{2j}
def ER(s):                                                           # E R^{2s}, R^2 ~ chi^2_{n-1}
    x = 1
    for i in range(s): x *= n - 1 + 2 * i
    return x
mom = []
for j in range(K + 1):
    tot = Fr(0); m = 2 * j
    for a in range(0, m, 2):
        for b in range(m - a + 1):
            c = m - a - b
            if (b + 3 * c) % 2: continue
            q = (b + 3 * c) // 2
            tot += Fr(factorial(m), factorial(a) * factorial(b) * factorial(c)) * mom[a // 2] * ER((3 * a + 2 * b) // 2) \
                   * 3 ** b * n ** c * Fr(dfact(q), n ** q)
    mom.append((ES[j] - tot) / ER(3 * j))
print('n', n, 'w', w, 'r', r, ' E tau^2 =', mom[1], ' expected', Fr(6 * (n - 2), (n + 1) * (n + 3) * n))

cols = (w + 1) * (r + 1)
rows = [[mom[k + i] * k ** e for i in range(w + 1) for e in range(r + 1)] for k in range(K - w + 1)]
def nullspace(M, nc):
    M = [row[:] for row in M]; piv = []; rr = 0
    for c in range(nc):
        p = next((i for i in range(rr, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[rr], M[p] = M[p], M[rr]; x = M[rr][c]; M[rr] = [y / x for y in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c] != 0:
                f = M[i][c]; M[i] = [y - f * z for y, z in zip(M[i], M[rr])]
        piv.append(c); rr += 1
    free = [c for c in range(nc) if c not in piv]; out = []
    for fc in free:
        v = [Fr(0)] * nc; v[fc] = Fr(1)
        for i, c in enumerate(piv): v[c] = -M[i][fc]
        out.append(v)
    return out
ns = nullspace(rows, cols)
print('recurrence: equations', len(rows), 'unknowns', cols, 'nullity', len(ns))
assert len(ns) == 1
P = [[ns[0][i * (r + 1) + e] for e in range(r + 1)] for i in range(w + 1)]

t = sp.symbols('t')
def Xop(op):          # X = -(theta+1)/2 composed on the left; op = list of polys c_j(t) for D^j
    out = [sp.Integer(0)] * (len(op) + 1)
    for j, c in enumerate(op):
        out[j] += -(t * sp.diff(c, t) + c) / 2
        out[j + 1] += -t * c / 2
    return [sp.expand(x) for x in out]
L = [sp.Integer(0)] * (r + 1)
for i in range(w + 1):
    acc = [sp.Integer(0)]
    for e in range(r, -1, -1):
        acc = Xop(acc); acc[0] += sp.Rational(P[i][e].numerator, P[i][e].denominator) * t ** (2 * i)
    for j, c in enumerate(acc[:r + 1]): L[j] = sp.expand(L[j] + c)
    assert all(sp.expand(c) == 0 for c in acc[r + 1:])
gc = 0
for c in L: gc = sp.gcd(gc, c)
L = [sp.Poly(sp.cancel(c / gc), t) for c in L]
print('ODE order', r, ' leading coefficient', sp.factor(L[r].as_expr()), ' content removed', sp.factor(gc))
Lc = [[mp.mpf(int(c.p)) / int(c.q) for c in p.all_coeffs()[::-1]] for p in L]

# ---------------- series machinery ----------------
cs = [mp.sqrt(mp.mpf((n - 2 * k) ** 2) / (n * k * (n - k))) for k in range(1, w + 1)]      # c_1 > ... > c_w > 0
sing = cs + [-c for c in cs]
def shift(p, x0):
    p = p[:]; out = []
    for i in range(len(p)):
        for j in range(len(p) - 2, i - 1, -1): p[j] += x0 * p[j + 1]
    return p
def series(x0, rho, N=NT):
    l = [shift(p, x0) for p in Lc]
    for j in range(r + 1):
        sc = max(abs(x) for x in l[j]) or 1
        l[j] = [x if abs(x) > mp.mpf(10) ** (-35) * sc else mp.mpf(0) for x in l[j]]
    nz = [(j, i, l[j][i]) for j in range(r + 1) for i in range(len(l[j])) if l[j][i] != 0]
    emax = max(j - i for j, i, _ in nz)
    ff = lambda x, j: mp.ff(x, j) if j else mp.mpf(1)
    sols = []
    for ms in range(N + 1):
        q = ms - emax
        terms = [x * ff(rho + ms, j) for j, i, x in nz if j - i == emax]
        ctop = mp.fsum(terms); mag = mp.fsum(abs(x) for x in terms)
        res = [mp.mpf(0)] * len(sols)
        for j, i, x in nz:
            m = q + j - i
            if 0 <= m < ms:
                f = x * ff(rho + m, j)
                for a, s in enumerate(sols): res[a] += f * s[m]
        if mag == 0 or abs(ctop) < mp.mpf(10) ** (-30) * mag:
            for a, s in enumerate(sols):
                assert abs(res[a]) < mp.mpf(10) ** (-25), ('obstruction', x0, rho, ms, res[a])
                s.append(mp.mpf(0))
            sols.append([mp.mpf(0)] * ms + [mp.mpf(1)])
        else:
            for a, s in enumerate(sols): s.append(-res[a] / ctop)
    return sols
def jet(a, rho, s):
    pw = [mp.mpf(1)]
    for m in range(len(a)): pw.append(pw[-1] * s)
    out = []
    if rho == 0:
        for j in range(r):
            out.append(mp.fsum(a[m] * mp.ff(m, j) * pw[m - j] for m in range(j, len(a))))
    else:
        sr = mp.power(s, rho)
        for j in range(r):
            out.append(sr / s ** j * mp.fsum(a[m] * (mp.ff(rho + m, j) if j else 1) * pw[m] for m in range(len(a))))
    return out
def jetmat(sols, rho, s):
    M = mp.matrix(r, len(sols))
    for a, sol in enumerate(sols):
        for j, x in enumerate(jet(sol, rho, s)): M[j, a] = x
    return M
def radius(x): return min(abs(x - z) for z in sing if abs(x - z) > mp.mpf(10) ** (-30))
def step(x, y, powers=()):
    """Fundamental matrix jets(x) -> jets(y) from the Taylor series at x, and int_x^y t^p f dt rows."""
    sols = series(x, 0); assert len(sols) == r
    J0i = jetmat(sols, 0, mp.mpf(0)) ** -1
    Phi = jetmat(sols, 0, y - x) * J0i
    rows = []
    for p in powers:
        row = mp.matrix(1, r); h = y - x
        for a, sol in enumerate(sols):
            row[0, a] = mp.fsum(comb(p, e) * x ** (p - e) * mp.fsum(sol[m] * h ** (m + e + 1) / (m + e + 1) for m in range(len(sol)))
                                for e in range(p + 1))
        rows.append(row * J0i)
    return Phi, rows
def transport(x, y, powers=()):
    G = mp.eye(r); rows = [mp.matrix(1, r) for _ in powers]; cur = x
    while abs(y - cur) > mp.mpf(10) ** (-40):
        h = RHO * radius(cur); nxt = y if abs(y - cur) <= h else cur + (y - cur) / abs(y - cur) * h
        Phi, rw = step(cur, nxt, powers)
        rows = [R + q * G for R, q in zip(rows, rw)]; G = Phi * G; cur = nxt
    return G, rows

# ---------------- Part B: physical density on the real axis ----------------
PW = list(range(0, 12))
loc = {}
for k in range(1, w + 1):
    c = cs[k - 1]; dl = RHO * radius(c)
    An = series(c, 0); Zs = series(c, nu)
    assert len(An) == r - 1 and len(Zs) == 1, (len(An), len(Zs))
    ph = mp.expjpi(-nu)
    JL = jetmat(An, 0, -dl); zl = jet(Zs[0], nu, mp.mpc(-dl)); JLf = mp.matrix(r, r)
    JR = jetmat(An, 0, dl); zr = jet(Zs[0], nu, dl); JRf = mp.matrix(r, r)
    for j in range(r):
        for a in range(r - 1): JLf[j, a] = JL[j, a]; JRf[j, a] = JR[j, a]
        JLf[j, r - 1] = mp.re(ph * zl[j]); JRf[j, r - 1] = zr[j]
        assert abs(mp.im(ph * zl[j])) < mp.mpf(10) ** (-40)
    IL = []; IR = []
    for p in PW:
        rl = mp.matrix(1, r); rr_ = mp.matrix(1, r)
        for a, sol in enumerate(An + Zs):
            rho = nu if a == r - 1 else mp.mpf(0)
            rr_[0, a] = mp.fsum(comb(p, e) * c ** (p - e) * mp.fsum(sol[m] * dl ** (rho + m + e + 1) / (rho + m + e + 1) for m in range(len(sol)))
                                for e in range(p + 1))
            if a == r - 1:
                rl[0, a] = mp.fsum(comb(p, e) * c ** (p - e) * mp.fsum(sol[m] * (-1) ** (m + e) * dl ** (rho + m + e + 1) / (rho + m + e + 1)
                                   for m in range(len(sol))) for e in range(p + 1))
            else:
                rl[0, a] = mp.fsum(comb(p, e) * c ** (p - e) * mp.fsum(-sol[m] * (-dl) ** (m + e + 1) / (m + e + 1) for m in range(len(sol)))
                                   for e in range(p + 1))
        IL.append(rl); IR.append(rr_)
    loc[k] = dict(c=c, dl=dl, An=An, Z=Zs[0], JL=JLf, JR=JRf, IL=IL, IR=IR)

Ck = mp.matrix(r, w); Ck[r - 1, 0] = 1
introws = [mp.matrix(1, w) for _ in PW]; sRrow = {}; Cs = {}; Jb = {}
for k in range(1, w + 1):
    d = loc[k]; Cs[k] = Ck.copy()
    for ip in range(len(PW)): introws[ip] += d['IL'][ip] * Ck
    Jb[k] = d['JL'] * Ck                                    # jets at b_k = c_k - dl_k as functions of the unknowns
    end = mp.mpf(0) if k == w else loc[k + 1]['c'] + loc[k + 1]['dl']
    G, rw = transport(d['c'] - d['dl'], end, PW)
    for ip in range(len(PW)): introws[ip] -= rw[ip] * Jb[k]      # transport runs right to left
    Jend = G * Jb[k]
    if k < w:
        e = loc[k + 1]; co = e['JR'] ** -1 * Jend
        for ip in range(len(PW)): introws[ip] += e['IR'][ip] * co
        sRrow[k + 1] = co[r - 1, :]
        Ck = co.copy()
        for a in range(w): Ck[r - 1, a] = 0
        Ck[r - 1, k] = 1
odd = [j for j in range(1, r, 2)]
assert len(odd) + 1 == w
A = mp.matrix(w, w); bb = mp.matrix(w, 1)
zero_singular = (Lc[r][0] == 0)        # n = 9: zero is an apparent singular point of the scalar equation, the jets
if zero_singular:                      # at zero satisfy one linear relation, so one evenness row is replaced by E tau^2
    odd = odd[:-1]
    for a in range(w): A[w - 2, a] = 2 * introws[2][0, a]
    bb[w - 2] = mp.mpf(mom[1].numerator) / mom[1].denominator
    print('zero is a singular point of the scalar equation; using E tau^2 as a constraint in place of the top odd jet')
for i, j in enumerate(odd):
    for a in range(w): A[i, a] = Jend[j, a]
for a in range(w): A[w - 1, a] = 2 * introws[0][0, a]
bb[w - 1] = 1
x = mp.lu_solve(A, bb)
print('\nPart B. unknowns fixed by evenness and mass. Moment checks (computed/exact - 1):')
for q in range(1, 6):
    val = 2 * (introws[2 * q] * x)[0]
    print('  E tau^%d' % (2 * q), mp.nstr(val / (mp.mpf(mom[q].numerator) / mom[q].denominator) - 1, 5))
vol = 2 * mp.pi ** (mp.mpf(n - 1) / 2) / mp.gamma(mp.mpf(n - 1) / 2)
def Kk(k):
    ck = mp.mpf(3 * n) / (2 * mp.sqrt(k * (n - k)))
    return comb(n, k) * mp.pi ** (mp.mpf(n - 2) / 2) / (vol * ck ** (mp.mpf(n - 2) / 2) * mp.gamma(mp.mpf(n - 2) / 2))
Amp = lambda k: Kk(k) * mp.mpf(n) ** ((nu + 1) / 2)
print('  one-sided coefficients of |t-c_k|^nu (left, right), paper amplitude K_k n^((nu+1)/2), predicted side and sign:')
for k in range(1, w + 1):
    sl = x[k - 1]; sr_ = (sRrow[k] * x)[0] if k > 1 else mp.mpf(0)
    pred = -(mp.mpc(0, 1) ** (k - 1)) * mp.expjpi(-nu)        # coefficient of s^nu on the right for even k, in units of K
    print('   k=%d left %s right %s  amplitude %s  %s' % (k, mp.nstr(sl, 20), mp.nstr(sr_, 20), mp.nstr(Amp(k), 20),
          'left +' if k % 2 else 'right %+d' % int(mp.re(pred))))
f0 = (Jend * x)[0]
m1 = 2 * (introws[1] * x)[0]; m3 = 2 * (introws[3] * x)[0]; m5 = 2 * (introws[5] * x)[0]
sn = mp.sqrt(n); dd, aa, b3 = f0 / sn, sn * m1, sn ** 3 * m3
print('  d = f_G(0) =', mp.nstr(dd, 30), '\n  a = E|G| =', mp.nstr(aa, 30), '\n  b = E|G|^3 =', mp.nstr(b3, 30))

# ---------------- Part C: complex germs at tau0, upper paths ----------------
tau0 = mp.mpc(0, mp.mpf('0.3'))
I = mp.mpc(0, 1)
V = {}; H = {}
for k in range(1, n):
    kk = k if k <= w else n - k
    c = loc[kk]['c'] if k <= w else -loc[kk]['c']
    if k <= w: An, Z = loc[kk]['An'], loc[kk]['Z']
    else:
        An = series(c, 0); Z = series(c, nu)[0]
    dl = loc[kk]['dl']; p0 = c + I * dl
    G, _ = transport(p0, tau0)
    zj = mp.matrix(jet(Z, nu, I * dl))                       # principal branch of s^nu at s = i*dl
    V[k] = (I ** (k - 1)) * Amp(kk) * mp.expjpi(-nu) * (G * zj)
    H[k] = G * jetmat(An, 0, I * dl)
tot = V[1] * 0
for k in range(1, n): tot += V[k]
nrm = lambda v: max(abs(z) for z in v)
print('\nPart C. |sum_k V_k| / |V_1| =', mp.nstr(nrm(tot) / nrm(V[1]), 5))
F = {0: V[1] * 0}
for k in range(1, w + 1):
    b = loc[k]['c'] - loc[k]['dl']
    G, _ = transport(b, tau0)
    F[k] = G * (Jb[k] * x)
    print('  |F_%d - F_%d - V_%d| / |V_%d| =' % (k, k - 1, k, k), mp.nstr(nrm(F[k] - F[k - 1] - V[k]) / nrm(V[k]), 5))
idx = [(i, j) for i in range(r) for j in range(i, r)]
rowsS = []
for k in range(1, n):
    u = V[k]
    for a in range(H[k].cols):
        rowsS.append([(u[i] * H[k][j, a] + (u[j] * H[k][i, a] if i != j else 0)) for i, j in idx])
M = mp.matrix(rowsS)
N_ = M.H * M
ev, evec = mp.eigh(N_)
print('  invariant form: equations', M.rows, 'unknowns', M.cols, ' two smallest eigenvalues of M^H M:', mp.nstr(ev[0], 5), mp.nstr(ev[1], 5))
S = mp.matrix(r, r)
for q, (i, j) in enumerate(idx): S[i, j] = evec[q, 0]; S[j, i] = evec[q, 0]
Bf = lambda u, v: (u.T * S * v)[0]
sc = 2 * n / Bf(V[1], V[1])
print('  B(V_k,V_k)/2 normalised by B(V_1,V_1) = 2n:', [mp.nstr(sc * Bf(V[k], V[k]) / 2, 12) for k in range(1, n)])
print('  binomials C(n,k):                        ', [comb(n, k) for k in range(1, n)])
worst = 0
for j in range(1, n):
    for k in range(j + 1, n):
        worst = max(worst, abs(sc * Bf(V[j], V[k]) - (-1) ** (k - j) * comb(n, j) * comb(n - j, k - j)))
print('  max |B(V_j,V_k) - (-1)^(k-j) C(n,j) C(n-j,k-j)| over j<k:', mp.nstr(worst, 5))
for j in range(1, w + 1):
    print('  B(F_%d,F_%d) = %s   theorem 2[1-(-1)^j C(n-1,j)] = %d' % (j, j, mp.nstr(sc * Bf(F[j], F[j]), 15), 2 * (1 - (-1) ** j * comb(n - 1, j))))
if r < n - 2:
    evS = mp.eig(S, left=False, right=False)
    print('  |eigenvalues| of S (radical of dimension', 2 * (n - 2 - r) - (n - 2 - r), 'expected on W_0):', sorted(mp.nstr(abs(z), 3) for z in evS))

# ---------------- Part D: explicit relations ----------------
print('\nPart D.')
if n == 5:
    print('  d(20a-9d) - 80/(3 pi^2) =', mp.nstr(dd * (20 * aa - 9 * dd) - 80 / (3 * mp.pi ** 2), 5))
if n == 7:
    Y = 5 * (9289 * aa - 10010 * b3) - 5442 * dd
    print('  [5(9289a-10010b)-5442d]^2 - 1575 d(100a-39d) - 2016000/pi^2 =', mp.nstr(Y ** 2 - 1575 * dd * (100 * aa - 39 * dd) - 2016000 / mp.pi ** 2, 5),
          ' (size of terms', mp.nstr(Y ** 2, 8), ')')
