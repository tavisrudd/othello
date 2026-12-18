"""C1843 fable check: weighted-sphere cubic = Amari-Chentsov cubic of the simplex.
1. critical points of T on the unit Fisher sphere at p=w are the indicator
   directions u_A, with value = Bernoulli(p_A) skewness (sign convention h=(1-2p)/sqrt(p(1-p))).
2. Count = 2^(n-1)-1 antipodal pairs = Cartwright-Sturmfels eigenvector count
   for a cubic in n-1 variables.
3. Multinomial: sqrt(N)*sum((O-E)^3/E^2)/X2^(3/2) and 3 sqrt(N) (X2-G2)/X2^(3/2)
   have the weighted-sphere law in the limit (two-sample KS).
"""
import itertools, numpy as np
from scipy import stats
rng = np.random.default_rng(1)
n = 5
w = np.array([3, 1, 1.3, 0.7, 10.0]); w /= w.sum()
def T(X): return (w * X**3).sum(-1)
# 1. critical points
worst = 0; vals = set()
for r in range(1, n):
    for A in itertools.combinations(range(n), r):
        ind = np.zeros(n); ind[list(A)] = 1; p = w[list(A)].sum()
        X = (ind - p) / np.sqrt(p * (1 - p))          # score of the event A, unit Fisher norm
        assert abs((w * X).sum()) < 1e-12 and abs((w * X * X).sum() - 1) < 1e-12
        # Lagrange: 3X_i^2 = a + b X_i for all i  (gradient wrt metric sum w dX^2)
        M = np.stack([np.ones(n), X], 1)
        res = np.linalg.lstsq(M, 3 * X**2, rcond=None)
        worst = max(worst, np.abs(M @ res[0] - 3 * X**2).max())
        bern_skew = (1 - 2 * p) / np.sqrt(p * (1 - p))
        assert abs(T(X) - bern_skew) < 1e-12
        vals.add(round(abs(T(X)), 9))
print("max Lagrange residual", worst, "| antipodal pairs", (2**n - 2) // 2,
      "| Cartwright-Sturmfels 2^(n-1)-1 =", 2**(n - 1) - 1)
# 3. multinomial limit
def sphere(k):
    Z = rng.standard_normal((k, n)) / np.sqrt(w)      # isotropic in metric sum w dX^2
    Z -= (Z * w).sum(1, keepdims=True)
    Z /= np.sqrt((w * Z * Z).sum(1, keepdims=True))
    return T(Z)
N = 4_000_000; k = 40000
O = rng.multinomial(N, w, size=k); E = N * w
X2 = ((O - E)**2 / E).sum(1)
c3 = ((O - E)**3 / E**2).sum(1)
G2 = 2 * (O * np.log(O / E)).sum(1)
t1 = np.sqrt(N) * c3 / X2**1.5
t2 = 3 * np.sqrt(N) * (X2 - G2) / X2**1.5
s = sphere(k)
print("KS cubic-residual vs sphere law p =", stats.ks_2samp(t1, s).pvalue)
print("KS 3sqrtN(X2-G2)/X2^1.5 vs sphere law p =", stats.ks_2samp(t2, s).pvalue)
print("control KS sphere vs equal-weight sphere p =",
      stats.ks_2samp(s, (lambda Z: ((Z - Z.mean(1, keepdims=True))**3).mean(1) /
      ((Z - Z.mean(1, keepdims=True))**2).mean(1)**1.5)(rng.standard_normal((k, n)))).pvalue)
