"""Cold referee check 2: cap-share inequality, union bound, inscribed radius probe.

Run: uv run --no-project --with numpy --with scipy python cold2_basins.py
"""
import itertools
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import betainc

# --- c(phi) <= sin^{N-1}(phi)/2 on [0, pi/2] -------------------------------
worst = 0.0
for N in list(range(3, 60)) + [100, 300, 1000, 4950]:
    for ph in np.linspace(1e-4, np.pi / 2, 400):
        # c(phi) = I_{sin^2 phi}((N-1)/2, 1/2) / 2 for phi <= pi/2
        c = 0.5 * betainc((N - 1) / 2, 0.5, np.sin(ph) ** 2)
        bound = 0.5 * np.sin(ph) ** (N - 1)
        worst = max(worst, c - bound)
    if N in (3, 6):
        I = quad(lambda t: np.sin(t) ** (N - 2), 0, np.pi)[0]
        cq = quad(lambda t: np.sin(t) ** (N - 2), 0, 1.0)[0] / I
        print(f"N={N}: quadrature c(1)={cq:.10f} betainc={0.5*betainc((N-1)/2,0.5,np.sin(1.0)**2):.10f}")
print("max of c(phi) - sin^{N-1}(phi)/2 over grid (should be <= 0):", worst)

# --- constants -------------------------------------------------------------
for n in (3, 4, 5, 6, 10, 20):
    N = n * (n - 1) // 2
    print(f"n={n}: bound (a) 2^(n-2) (2/n)^((N-1)/2) = {2.0**(n-2)*(2/n)**((N-1)/2):.3e}")
for n in (7, 8, 10, 30, 100):
    N = n * (n - 1) // 2
    rho = 2 / np.sqrt(n - 2)
    exact_one = 0.5 * betainc((N - 1) / 2, 0.5, 1 - rho**2)
    print(f"n={n}: rho={rho:.3f} exact single-state tail={exact_one:.3e} "
          f"bound e^-(n+1)/2={0.5*np.exp(-(n+1)):.3e} union={2.0**(n-1)*exact_one:.3e} (2/e)^n={(2/np.e)**n:.3e} "
          f"exponent check {(N-1)*rho**2/2:.6f} vs n+1={n+1}")

# --- inscribed radius probe ------------------------------------------------
rng = np.random.default_rng(11)


def off(M):
    return M - np.diag(np.diag(M))


def limit(Z0):
    n = Z0.shape[0]

    def rhs(_, z):
        Z = z.reshape(n, n)
        F = off(Z @ Z)
        return (F - np.trace(Z @ Z @ Z) * Z).ravel()

    sol = solve_ivp(rhs, (0, 400.0), Z0.ravel(), rtol=1e-9, atol=1e-11, method="DOP853")
    Z = sol.y[:, -1].reshape(n, n)
    return Z / np.sqrt(np.trace(Z @ Z))


def probe(n, frac, trials):
    """Random points at angle frac*phi0 from the all-friendly state; count escapes."""
    Z1 = (np.ones((n, n)) - np.eye(n)) / np.sqrt(n * (n - 1))
    phi0 = np.arcsin(np.sqrt(2 / n))
    th = frac * phi0
    esc = 0
    for _ in range(trials):
        H = rng.standard_normal((n, n))
        H = off(H + H.T)
        H -= np.trace(H @ Z1) * Z1
        H /= np.sqrt(np.trace(H @ H))
        Z = np.cos(th) * Z1 + np.sin(th) * H
        L = limit(Z)
        esc += not np.allclose(L, Z1, atol=1e-4)
    return esc


def directed(n, frac):
    """Point at angle frac*phi0 along the geodesic towards the isolated-individual equilibrium."""
    Z1 = (np.ones((n, n)) - np.eye(n)) / np.sqrt(n * (n - 1))
    W = Z1.copy()
    W[0, :] = 0
    W[:, 0] = 0
    W /= np.sqrt(np.trace(W @ W))
    phi0 = np.arccos(np.trace(W @ Z1))
    H = W - np.trace(W @ Z1) * Z1
    H /= np.sqrt(np.trace(H @ H))
    th = frac * phi0
    L = limit(np.cos(th) * Z1 + np.sin(th) * H)
    return phi0, np.allclose(L, Z1, atol=1e-4)


for n in (4, 5, 6):
    phi0, in0 = directed(n, 0.98)
    _, in1 = directed(n, 1.02)
    print(f"n={n}: phi0={phi0:.5f} sin={np.sin(phi0):.5f} sqrt(2/n)={np.sqrt(2/n):.5f}; "
          f"along the geodesic to the isolated-individual state: 0.98 phi0 in basin={in0}, 1.02 phi0 in basin={in1}")
    for frac in (0.5, 0.8, 0.95, 0.999):
        t = 300 if n < 6 else 150
        print(f"   random directions at {frac:.3f} phi0: escapes {probe(n, frac, t)}/{t}")


def minimise_escape(n, trials=40):
    """Crude search for the nearest point outside the basin: bisect along random and
    structured directions, then report the smallest escape angle found."""
    Z1 = (np.ones((n, n)) - np.eye(n)) / np.sqrt(n * (n - 1))
    best = np.inf
    dirs = []
    for _ in range(trials):
        H = rng.standard_normal((n, n))
        dirs.append(off(H + H.T))
    # structured: lower one tie, lower one individual's ties, lower a 2-2 cut
    for i, j in itertools.combinations(range(n), 2):
        H = np.zeros((n, n))
        H[i, j] = H[j, i] = -1
        dirs.append(H)
    for i in range(n):
        H = np.zeros((n, n))
        H[i, :] = H[:, i] = -1
        dirs.append(off(H))
    for H in dirs:
        H = H - np.trace(H @ Z1) * Z1
        H = H / np.sqrt(np.trace(H @ H))
        lo, hi = 0.0, np.pi / 2
        if np.allclose(limit(np.cos(hi) * Z1 + np.sin(hi) * H), Z1, atol=1e-4):
            continue
        for _ in range(22):
            mid = (lo + hi) / 2
            if np.allclose(limit(np.cos(mid) * Z1 + np.sin(mid) * H), Z1, atol=1e-4):
                lo = mid
            else:
                hi = mid
        best = min(best, hi)
    return best


for n in (4, 5):
    b = minimise_escape(n)
    print(f"n={n}: smallest first-escape angle over tested rays = {b:.5f}; phi0 = {np.arcsin(np.sqrt(2/n)):.5f}")
