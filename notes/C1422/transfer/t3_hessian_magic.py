"""C1422 transfer test T3 (exact integer arithmetic; numpy, sympy): Hessian-rank census of the pencil
members s + t c over F_p, the stabilizer 2-Renyi entropy of the five-qudit cubic-phase state
|f> = p^(-5/2) sum_x w^f(x) |x>, and the Hessian quintic of the Segre cubic against the weight-four
newform eta(q)^2 eta(q^2)^2 eta(q^3)^2 eta(q^6)^2 of level six (Barth-Nieto quintic)."""
import itertools, os, sys
from fractions import Fraction
import numpy as np, sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I drops the script directory
from pencil import s_c

y = sp.symbols('y0:5'); x = list(y) + [-sum(y)]
s_sym, c_sym = map(sp.expand, s_c(x))
Hs, Hc = sp.hessian(s_sym, y), sp.hessian(c_sym, y)
x6 = sp.symbols('x0:6')
e5 = sum(sp.Mul(*[x6[j] for j in range(6) if j != i]) for i in range(6))
ratio = sp.cancel(sp.expand(Hs.det()) / sp.expand(e5.subs(dict(zip(x6, x)))))
print("det Hess(s | sum-zero) / sigma_5(x) =", ratio, " (sigma_1 = sigma_5 = 0 is the Barth-Nieto quintic)")
def tensor(H): return np.array([[[int(sp.Poly(H[i, j], *y).coeff_monomial(y[k])) for k in range(5)] for j in range(5)] for i in range(5)], dtype=np.int64)
Ts, Tc = tensor(Hs), tensor(Hc)

def proj_points(p):
    pts = []
    for lead in range(5):
        rest = np.array(list(itertools.product(range(p), repeat=4 - lead)), dtype=np.int64).reshape(p ** (4 - lead), 4 - lead)
        blk = np.zeros((rest.shape[0], 5), dtype=np.int64); blk[:, lead] = 1; blk[:, lead + 1:] = rest
        pts.append(blk)
    return np.concatenate(pts)

def batched_rank(M, p):
    M = M.copy() % p; N = M.shape[0]; rank = np.zeros(N, dtype=np.int64); idx = np.arange(N)
    inv = np.array([0] + [pow(a, -1, p) for a in range(1, p)], dtype=np.int64)
    rows = np.arange(5)[None, :]
    for col in range(5):
        mask = (M[:, :, col] != 0) & (rows >= rank[:, None])
        has = mask.any(axis=1); piv = mask.argmax(axis=1)
        h = idx[has]
        if h.size == 0: continue
        r, pv = rank[h], piv[h]
        tmp = M[h, r].copy(); M[h, r] = M[h, pv]; M[h, pv] = tmp
        M[h, r] = (M[h, r] * inv[M[h, r, col]][:, None]) % p
        fac = M[h][:, :, col].copy(); fac[np.arange(h.size), r] = 0
        M[h] = (M[h] - fac[:, :, None] * M[h, r][:, None, :]) % p
        rank[h] += 1
    return rank

def census(p, a, b, P):
    """rank histogram of Hess(a s + b c) over P^4(F_p)."""
    H = (a * np.einsum('ijk,nk->nij', Ts, P) + b * np.einsum('ijk,nk->nij', Tc, P)) % p
    return np.bincount(batched_rank(H, p), minlength=6)

def eta_newform(nmax):
    ser = [0] * (nmax + 1); ser[1] = 1
    for d in (1, 2, 3, 6):
        for _ in range(2):
            for n in range(d, nmax + 1, d):
                for k in range(nmax, n - 1, -1): ser[k] -= ser[k - n]
    return ser
a_form = eta_newform(40)
print("newform 6.4.a.a coefficients a_p:", {p: a_form[p] for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37)})

print("\nSegre member: projective rank census of the Hessian (rank: count), points on the Hessian quintic, and N + a_p")
rowsN = {}
for p in (7, 11, 13, 17, 19, 23, 29, 31):
    P = proj_points(p); hist = census(p, 1, 0, P)
    Nq = int(hist[:5].sum()); rowsN[p] = Nq
    print(f"  p={p:2d}: {dict(enumerate(hist.tolist()))}  N={Nq}  N+a_p={Nq + a_form[p]}  N - (p^3+p^2+p+1) = {Nq - (p**3+p*p+p+1)}")
pp = sp.symbols('p')
primes = sorted(rowsN)
for corr, label in ((lambda p: a_form[p], "N + a_p"), (lambda p: 0, "N"), (lambda p: -a_form[p], "N - a_p")):
    fit = sp.interpolate([(p, rowsN[p] + corr(p)) for p in primes[:4]], pp)
    res = [rowsN[p] + corr(p) - fit.subs(pp, p) for p in primes[4:]]
    print(f"  cubic through p={primes[:4]} of {label}: {sp.expand(fit)} ; residuals at {primes[4:]}: {res}")

print("\nAll members over small fields: member a*s + b*c, projective rank census, Sigma = sum over affine a of p^(-rank), M2 = 5 - log_p(Sigma)")
import math
for p in (7, 11, 13):
    P = proj_points(p)
    sq5 = [r for r in range(p) if (r * r - 5) % p == 0]; sqm3 = [r for r in range(p) if (r * r + 3) % p == 0]
    rows = []
    for (a, b) in [(1, t) for t in range(p)] + [(0, 1)]:
        kind = "Segre" if b == 0 else "conference" if a == 0 else ""
        if a == 1 and b:
            t2 = b * b % p
            if (5 * t2 - 9) % p == 0: kind = "chordal"
            elif (3 * t2 + 1) % p == 0: kind = "5A2"
            elif (t2 + 3) % p == 0: kind = "Fermat"
            elif (3 * t2 - 1) % p == 0: kind = "z=27"
            elif p % 11 in (1, 3, 4, 5, 9) and any((81 * t2 - (4 + r) ** 2) % p == 0 for r in range(p) if (r * r + 11) % p == 0): kind = "Klein"
        hist = census(p, a, b, P)
        Sigma = 1 + (p - 1) * sum(Fraction(int(hist[r]), p ** r) for r in range(6))
        rows.append((a, b, kind, hist.tolist(), Sigma))
    top = 1 + Fraction(p ** 5 - 1, p ** 5)
    for a, b, kind, hist, Sigma in rows:
        print(f"  p={p:2d} [{a}:{b:2d}] {kind:10s} ranks {hist}  Sigma-(2-p^-5)={float(Sigma - top):.6f}  M2={5 - math.log(float(Sigma), p):.6f}")
