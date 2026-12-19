"""Basin shape: is sin(phi)=sqrt(2/n) the inscribed radius of a basin?  Ray exit
angles; which state the flow picks versus eigenvector predictors.  Replay:
uv run --no-project --with numpy --with scipy python conn_basin.py"""
import math
import numpy as np
from scipy.optimize import minimize
from conn_common import *
rng = np.random.default_rng(18503)

def hollow_from(vec, n):
    X = np.zeros((n, n)); X[np.triu_indices(n, 1)] = vec; return X + X.T

print("== A. is l(Z) = <Z, Z_s> nondecreasing on the cap l >= sqrt(1-2/n)? ==")
for n in (3, 4, 5, 6, 8, 10):
    Zs = (np.ones((n, n)) - np.eye(n)) / math.sqrt(n*(n-1)); l0 = math.sqrt(1 - 2/n)
    N = n*(n-1)//2
    def ldot(vec, l):
        W = hollow_from(vec, n); W = W - np.sum(W*Zs)*Zs; W /= np.linalg.norm(W)
        Z = l*Zs + math.sqrt(1-l*l)*W
        F, lam = field(Z); return np.sum(F*Zs)
    out = []
    for l in (l0, l0 + 0.25*(1-l0), l0 + 0.6*(1-l0), l0 - 0.02):
        best = min(minimize(ldot, rng.normal(size=N), args=(l,), method="BFGS").fun for _ in range(30))
        out.append(f"l={l:.4f}: min dl/dtau = {best:+.2e}")
    print(f"n={n} (cap edge l0={l0:.4f}; the last level is just outside the cap): " + "; ".join(out), flush=True)

print("== B. first exit from the basin along random great circles through Z_s ==")
def lands_at_ones(Z):
    s, tau, _ = run_to_balance(Z, h=0.1, tmax=5e3)
    return s is not None and np.all(s > 0)
for n in (4, 6, 8, 12, 16):
    Zs = (np.ones((n, n)) - np.eye(n)) / math.sqrt(n*(n-1)); N = n*(n-1)//2; ex = []
    for _ in range(60):
        W = hollow_from(rng.normal(size=N), n); W -= np.sum(W*Zs)*Zs; W /= np.linalg.norm(W)
        lo, hi = 0.0, None
        for phi in np.arange(0.05, math.pi/2 + 0.3, 0.05):
            if not lands_at_ones(math.cos(phi)*Zs + math.sin(phi)*W): hi = phi; break
            lo = phi
        if hi is None: ex.append(lo); continue
        for _ in range(12):
            mid = 0.5*(lo+hi)
            if lands_at_ones(math.cos(mid)*Zs + math.sin(mid)*W): lo = mid
            else: hi = mid
        ex.append(lo)
    ex = np.degrees(ex)
    print(f"n={n}: exit angle along 60 random rays: min {ex.min():.1f}, median {np.median(ex):.1f}, max {ex.max():.1f} degrees;"
          f" inscribed-cap angle asin sqrt(2/n) = {math.degrees(math.asin(math.sqrt(2/n))):.1f}", flush=True)

print("== C. which nodes differ from the leading eigenvector; alternative predictors ==")
for n, runs in ((32, 150), (64, 80)):
    rk = []; gneg = []; pm = {k: 0 for k in (0.0, 0.5, 1.0, 1.5, 2.0)}; nd = []
    for _ in range(runs):
        X = sym_start(n, rng); w, U = np.linalg.eigh(X); u = U[:, -1]; v = np.sign(u)
        s, tau, _ = run_to_balance(unit(X), h=0.1)
        if s @ v < 0: s = -s
        d = np.where(s != v)[0]; nd.append(len(d))
        ranks = np.argsort(np.argsort(np.abs(u)))/(n-1)      # 0 = smallest |u_i|
        rk += list(ranks[d]); g = v*(X @ v); gneg += list(g[d] < 0)
        dg = np.diag(X @ X)
        for k in pm:
            wk, Uk = np.linalg.eigh(X - k*np.diag(dg - dg.mean())/w[-1]); p = np.sign(Uk[:, -1])
            pm[k] += np.array_equal(p*p[0], s*s[0])
    print(f"n={n}: mean number of nodes that differ {np.mean(nd):.2f}; their mean rank in |v1| (0 = smallest) {np.mean(rk):.3f};"
          f" fraction that are improving single flips for sign(v1): {np.mean(gneg):.3f}")
    print("      exact-match rate of sign(top eigenvector of X0 - k*(diag(X0^2)-mean)/lambda1):",
          {k: round(c/runs, 3) for k, c in pm.items()})
