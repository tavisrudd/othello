"""check3: item 4. Cap bound, n=3 inscribed radius, near-orthogonality, n=4 probe."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
rng = np.random.default_rng(4)

def cap(N, th):
    I = quad(lambda t: np.sin(t)**(N - 2), 0, np.pi)[0]
    return quad(lambda t: np.sin(t)**(N - 2), 0, th)[0] / I
worst = 1e9
for n in range(3, 13):
    N = n * (n - 1) // 2
    for th in np.linspace(1e-3, np.pi / 2, 200):
        worst = min(worst, 0.5 * np.sin(th)**(N - 1) - cap(N, th))
print(f"cap bound: min over n=3..12 of (1/2)sin^(N-1) - c = {worst:.2e} (>= 0 up to quadrature)")
for n in (3, 4, 5, 10):
    N = n * (n - 1) // 2
    th = np.arcsin(np.sqrt(2 / n))
    print(f"n={n}: bound 2^(n-2)(2/n)^((N-1)/2) = {2**(n-2)*(2/n)**((N-1)/2):.3e}; exact cap share/basin share = {cap(N, th)*2**(n-1):.3e}")

# n = 3: limit of a start from the triad rule (ties have measure zero); nearest point outside the basin of (+,+,+)
def limit3(v):
    o = np.argsort(np.abs(v)); s = np.sign(v).copy(); s[o[0]] = s[o[1]] * s[o[2]]; return tuple(s)
c = np.ones(3) / np.sqrt(3); best = 0
V = rng.standard_normal((400000, 3)); V /= np.linalg.norm(V, axis=1)[:, None]
cosv = V @ c
o = np.argsort(np.abs(V), axis=1); S = np.sign(V)
two = np.take_along_axis(S, o[:, 1:], axis=1)
inb = (two > 0).all(axis=1)
print(f"n=3: sampled share of basin (+,+,+) = {inb.mean():.4f} (1/4); largest cosine outside the basin = {cosv[~inb].max():.4f}; "
      f"smallest cosine inside = {cosv[inb].min():.4f}; cos(arcsin sqrt(2/3)) = {1/np.sqrt(3):.4f}")
print(f"n=3: all sampled points with cosine > 1/sqrt3 lie in the basin: {bool(inb[cosv > 1/np.sqrt(3)].all())}")

# near-orthogonality
for n in (7, 10, 30):
    N = n * (n - 1) // 2; rho = 2 / np.sqrt(n - 2)
    exact = 2 * cap(N, np.arccos(rho))
    print(f"n={n}: rho={rho:.3f} exact P(|cos|>=rho)={exact:.2e} <= (1-rho^2)^((N-1)/2)={(1-rho*rho)**((N-1)/2):.2e} "
          f"<= e^-(n+1)={np.exp(-(n+1)):.2e}; union {2**(n-1)*np.exp(-(n+1)):.2e} <= (2/e)^n={(2/np.e)**n:.2e}")

# n = 4 probe (not claimed in the text): nearest point of {T(p)=T(q)} to the all-friendly state
def T(p):
    p = np.asarray(p, float); o = np.argsort(np.abs(p)); w0 = np.sign(p[o[1]] * p[o[2]]) * p[o[0]]
    a, b = p[o[1]]**2 - p[o[0]]**2, p[o[2]]**2 - p[o[0]]**2
    if p[o[1]] == 0 or (a < 1e-14 and w0 <= 0): return np.inf
    f = lambda w: 1 / np.sqrt((w * w + a) * (w * w + b))
    return quad(f, w0, max(1.0, 2 * abs(w0)), limit=200)[0] + quad(f, max(1.0, 2 * abs(w0)), np.inf, limit=200)[0]
unit = lambda v: v / np.linalg.norm(v)
tq = min(minimize(lambda v: T(unit(v)), rng.standard_normal(3) + 1, method="Nelder-Mead").fun for _ in range(6))
print(f"n=4: min of T on the unit sphere of q = {tq:.5f} (sqrt3 = {np.sqrt(3):.5f})")
def cosang(v):
    ph = unit(v); t = T(ph)
    return ph.sum() / np.sqrt(3) / np.sqrt(1 + (tq / t)**2)
best = max(-minimize(lambda v: -cosang(v), np.ones(3) + 0.5 * rng.standard_normal(3), method="Nelder-Mead",
                     options={"xatol": 1e-9, "fatol": 1e-12}).fun for _ in range(8))
print(f"n=4: largest cosine on T(p)=T(q): {best:.6f}; cos(arcsin sqrt(2/4)) = {np.sqrt(0.5):.6f}; "
      f"on the triad separatrix p=(1,0,0), q=0: {1/np.sqrt(3):.6f}")
