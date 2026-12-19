"""Three-body ties, closer look: are the non-balanced outcomes converged?
Replay: uv run --no-project --with numpy --with scipy python conn_threebody.py"""
import itertools
from collections import Counter
import numpy as np
from scipy.integrate import solve_ivp
rng = np.random.default_rng(18504)
for n in (5, 6):
    T3 = list(itertools.combinations(range(n), 3)); ix = {t: a for a, t in enumerate(T3)}
    tets = np.array([[ix[t] for t in itertools.combinations(q, 3)] for q in itertools.combinations(range(n), 4)])
    def grad(x):
        g = np.zeros_like(x); v = x[tets]
        for a in range(4): np.add.at(g, tets[:, a], np.prod(np.delete(v, a, axis=1), axis=1))
        return g
    def f(t, x):
        g = grad(x); return g - (x @ g) * x
    c = Counter(); ex = None
    for _ in range(100):
        x = rng.normal(size=len(T3)); x /= np.linalg.norm(x)
        x = solve_ivp(f, [0, 4000], x, rtol=1e-10, atol=1e-13, method="LSODA").y[:, -1]; x /= np.linalg.norm(x)
        res = np.linalg.norm(f(0, x)); m = len(T3); eps = 1e-6
        J = np.array([(f(0, x + eps*e) - f(0, x - eps*e))/(2*eps) for e in np.eye(m)]).T
        w = np.linalg.eigvals(J).real; w = np.sort(w)[::-1]
        neg = int((np.prod(x[tets], axis=1) < -1e-12).sum()); dead = int((np.abs(x) < 1e-5).sum())
        key = (f"neg tetrads {neg}", f"dead faces {dead}", f"|x| spread {'0' if np.ptp(np.abs(x)) < 1e-5 else '>0'}",
               f"zero modes {int((np.abs(w) < 1e-6).sum())-1}", f"unstable {int((w > 1e-6).sum())}", f"res<1e-8 {res < 1e-8}")
        c[key] += 1
    print(f"n={n}:")
    for k, v in c.most_common(6): print("   ", v, k)
