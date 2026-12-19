"""Check the algebraic form of the cap inequality: for X = (J-I) + R, R hollow,
1^T R 1 = 0, m = n(n-1):  (|X1|^2-|X|^2)|X|^2 - (1^T X 1) tr X^3
 = m n r - 2 m p + p r - r^2 - m tau,  r=|R|^2, p=|R1|^2, tau=tr R^3,
and search for a negative value with r <= 2m/(n-2).
Replay: uv run --no-project --with numpy --with scipy python conn_capform.py"""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(18505)
for n in (4, 5, 7, 9, 12):
    m = n*(n-1); J = np.ones((n, n)) - np.eye(n); one = np.ones(n); iu = np.triu_indices(n, 1)
    def mk(v, r):
        R = np.zeros((n, n)); R[iu] = v; R = R + R.T; R -= (one @ R @ one)/m*J
        return R*np.sqrt(r)/np.linalg.norm(R)
    def Qs(R):
        X = J + R; lhs = ((X@one)@(X@one) - np.sum(X*X))*np.sum(X*X) - (one@X@one)*np.trace(X@X@X)
        r = np.sum(R*R); p = (R@one)@(R@one); tau = np.trace(R@R@R)
        return lhs, m*n*r - 2*m*p + p*r - r*r - m*tau
    R = mk(rng.normal(size=len(iu[0])), 1.3); a, b = Qs(R)
    B = 2*m/(n-2)
    def obj(z):
        r = B/(1+np.exp(-z[0])); return Qs(mk(z[1:], r))[1]/m**2
    best = min(minimize(obj, np.r_[rng.normal(), rng.normal(size=len(iu[0]))], method="BFGS").fun for _ in range(40))
    print(f"n={n}: identity error {abs(a-b)/abs(a):.1e}; min of Q/m^2 over r <= 2m/(n-2): {best:+.2e}")
