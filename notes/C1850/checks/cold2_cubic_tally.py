"""Cold referee check 2: tally of limits for phi=t^3 with other seeds (sanity of the 75/75 split).

Run: uv run --no-project --with numpy --with scipy python cold2_cubic_tally.py
"""
import itertools
import numpy as np
from scipy.integrate import solve_ivp


def off(M):
    return M - np.diag(np.diag(M))


def limit(Z0):
    n = Z0.shape[0]

    def rhs(_, z):
        Z = z.reshape(n, n)
        Z3 = Z @ Z @ Z
        return (off(Z3) - np.trace(Z @ Z3) * Z).ravel()

    sol = solve_ivp(rhs, (0, 600.0), Z0.ravel(), rtol=1e-9, atol=1e-11, method="DOP853")
    return sol.y[:, -1].reshape(n, n)


for seed, n, trials in ((1, 5, 200), (2, 6, 120)):
    rng = np.random.default_rng(seed)
    tally = {}
    agree = 0
    for _ in range(trials):
        X = rng.standard_normal((n, n))
        Z0 = off(X + X.T)
        Z0 /= np.sqrt(np.trace(Z0 @ Z0))
        Z = limit(Z0)
        s = np.sign(Z)
        t = [s[i, j] * s[j, k] * s[k, i] for i, j, k in itertools.combinations(range(n), 3)]
        c = 1 / np.sqrt(n * (n - 1))
        eq = np.allclose(abs(off(Z)) + c * np.eye(n), c, atol=1e-4)
        kind = "other" if not eq else "balanced" if min(t) > 0 else "anti-balanced" if max(t) < 0 else "mixed"
        tally[kind] = tally.get(kind, 0) + 1
        agree += (kind == "balanced") == (np.trace(Z0 @ Z0 @ Z0) > 0)
    print(f"seed={seed} n={n} trials={trials} {tally}; outcome sign equals sign of tr Z0^3 in {agree}/{trials}")
