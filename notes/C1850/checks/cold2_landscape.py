"""Cold referee check 2: equilibria, inertia counts, convex phi, cubic counterexample.

Run: uv run --no-project --with numpy --with scipy python cold2_landscape.py
Independent of the draft's own scripts. Finite-difference Jacobians of the
vector field are compared with the closed-form counts and with the
Daleckii-Krein quadratic form.
"""
import itertools
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

rng = np.random.default_rng(20261218)


def off(M):
    return M - np.diag(np.diag(M))


def matfun(phi, Z):
    w, U = np.linalg.eigh(Z)
    return (U * phi(w)) @ U.T


def field(phi, Z):
    P = matfun(phi, Z)
    return off(P) - np.trace(Z @ P) * Z


def basis(n):
    B = []
    for i, j in itertools.combinations(range(n), 2):
        E = np.zeros((n, n))
        E[i, j] = E[j, i] = 1 / np.sqrt(2)
        B.append(E)
    return B


def tangent_basis(Z):
    n = Z.shape[0]
    B = basis(n)
    z = np.array([np.trace(Z @ E) for E in B])
    # orthonormal complement of z in R^N
    _, _, Vt = np.linalg.svd(z[None, :])
    T = Vt[1:]
    return [sum(c * E for c, E in zip(row, B)) for row in T]


def fd_jacobian(phi, Z, h=1e-6):
    """Linearization on the tangent space by central differences."""
    T = tangent_basis(Z)
    m = len(T)
    J = np.zeros((m, m))
    for b, H in enumerate(T):
        Zp = Z + h * H
        Zm = Z - h * H
        Zp /= np.sqrt(np.trace(Zp @ Zp))
        Zm /= np.sqrt(np.trace(Zm @ Zm))
        D = (field(phi, Zp) - field(phi, Zm)) / (2 * h)
        for a, K in enumerate(T):
            J[a, b] = np.trace(K @ D)
    return J


def dk_form(phi, dphi, Z):
    """Quadratic form sum (phi[mu_a,mu_b]-lambda) H_ab^2 on the tangent space."""
    w, U = np.linalg.eigh(Z)
    n = len(w)
    lam = np.trace(Z @ matfun(phi, Z))
    C = np.zeros((n, n))
    for a in range(n):
        for b in range(n):
            if abs(w[a] - w[b]) < 1e-9:
                C[a, b] = dphi(w[a])
            else:
                C[a, b] = (phi(w[a]) - phi(w[b])) / (w[a] - w[b])
    T = tangent_basis(Z)
    m = len(T)
    Q = np.zeros((m, m))
    Ht = [U.T @ H @ U for H in T]
    for a in range(m):
        for b in range(m):
            Q[a, b] = np.sum((C - lam) * Ht[a] * Ht[b])
    return Q


def inertia(M, tol=1e-5):
    w = np.linalg.eigvalsh((M + M.T) / 2)
    return int((w > tol).sum()), int((abs(w) <= tol).sum()), int((w < -tol).sum())


def counts(n, k):
    return ((k - 1) * (k + 2) // 2, (k - 1) * (n - k - 1), (n - k - 1) * (n - k + 2) // 2)


def from_projection(P):
    n = P.shape[0]
    k = int(round(np.trace(P)))
    al = np.sqrt((n - k) / (n * k))
    be = -np.sqrt(k / (n * (n - k)))
    Z = (al - be) * P + be * np.eye(n)
    assert np.allclose(np.diag(Z), 0, atol=1e-12), "diagonal not constant"
    return Z, k


def frame_projection(angles):
    V = np.array([[np.cos(t), np.sin(t)] for t in angles]) * np.sqrt(2 / len(angles))
    assert np.allclose(V.T @ V, np.eye(2), atol=1e-12)
    return V @ V.T


PHIS = {
    "t^2": (lambda t: t**2, lambda t: 2 * t),
    "exp": (np.exp, np.exp),
    "t^4": (lambda t: t**4, lambda t: 4 * t**3),
    "t^2+0.3t^3": (lambda t: t**2 + 0.3 * t**3, lambda t: 2 * t + 0.9 * t**2),
}

equilibria = {}
for n in (4, 5, 6, 7):
    s = rng.choice([-1.0, 1.0], n)
    equilibria[f"Z_s n={n}"] = ((np.outer(s, s) - np.eye(n)) / np.sqrt(n * (n - 1)), 1)
    equilibria[f"-Z_s n={n}"] = (-(np.outer(s, s) - np.eye(n)) / np.sqrt(n * (n - 1)), n - 1)
# conference matrix of order 6: pentagon of friends plus a hostile sixth
S = -np.ones((6, 6))
for i in range(5):
    S[i, (i + 1) % 5] = S[(i + 1) % 5, i] = 1
np.fill_diagonal(S, 0)
assert np.allclose(S @ S, 5 * np.eye(6))
equilibria["conference n=6"] = (S / np.sqrt(30), 3)
P5 = frame_projection([2 * np.pi * j / 5 for j in range(5)])
equilibria["pentagon frame n=5 k=2"] = from_projection(P5)
equilibria["pentagon complement n=5 k=3"] = from_projection(np.eye(5) - P5)
a, b = 0.2, 0.9
P6 = frame_projection([a + j * np.pi / 3 for j in range(3)] + [b + j * np.pi / 3 for j in range(3)])
equilibria["two-triple frame n=6 k=2"] = from_projection(P6)
equilibria["two-triple complement n=6 k=4"] = from_projection(np.eye(6) - P6)
P7 = frame_projection([a + j * np.pi / 3 for j in range(3)] + [b + j * np.pi / 4 for j in range(4)])
equilibria["3+4 frame n=7 k=2"] = from_projection(P7)
equilibria["3+4 complement n=7 k=5"] = from_projection(np.eye(7) - P7)
P4 = frame_projection([0.0, 0.7, np.pi / 2, 0.7 + np.pi / 2])
equilibria["n=4 k=2 generic"] = from_projection(P4)

print("== connected equilibria: residual, inertia (FD) vs formula, DK form inertia ==")
bad = 0
for name, (Z, k) in equilibria.items():
    n = Z.shape[0]
    connected = np.all(np.linalg.matrix_power((abs(Z) > 1e-12).astype(float) + np.eye(n), n) > 0)
    for pname, (phi, dphi) in PHIS.items():
        res = np.abs(field(phi, Z)).max()
        J = fd_jacobian(phi, Z)
        asym = np.abs(J - J.T).max()
        iJ = inertia(J)
        iQ = inertia(dk_form(phi, dphi, Z))
        dJQ = np.abs(J - dk_form(phi, dphi, Z)).max()
        ok = connected and res < 1e-10 and iJ == counts(n, k) == iQ and dJQ < 1e-6
        bad += not ok
        if pname in ("t^2", "exp") or not ok:
            print(f"{name:30s} {pname:11s} res={res:.1e} asym={asym:.1e} FD={iJ} formula={counts(n,k)} |J-Q|={dJQ:.1e} {'ok' if ok else 'FAIL'}")
print("connected failures:", bad)

print("== disconnected equilibria: positive direction 2(phi[a,a']-phi[a,b]) ==")


def dd(phi, dphi, x, y):
    return dphi(x) if abs(x - y) < 1e-12 else (phi(x) - phi(y)) / (x - y)


def block_diag(*Bs):
    n = sum(B.shape[0] for B in Bs)
    Z = np.zeros((n, n))
    i = 0
    for B in Bs:
        m = B.shape[0]
        Z[i:i + m, i:i + m] = B
        i += m
    return Z


tri = np.ones((3, 3)) - np.eye(3)
pair = np.array([[0.0, 1.0], [1.0, 0.0]])
iso = np.zeros((1, 1))
for pname, (phi, dphi) in PHIS.items():
    cases = {}
    # balanced block plus isolated individual
    Zb = block_diag((np.ones((4, 4)) - np.eye(4)) / np.sqrt(12), iso)
    cases["K4 + isolated"] = Zb
    # triangle + pair with matched chord slope
    def g(c1):
        c2 = np.sqrt((1 - 6 * c1 * c1) / 2)
        return dd(phi, dphi, 2 * c1, -c1) - dd(phi, dphi, c2, -c2)
    lo, hi = 1e-6, 1 / np.sqrt(6) - 1e-9
    if g(lo) * g(hi) < 0:
        c1 = brentq(g, lo, hi, xtol=1e-15)
        c2 = np.sqrt((1 - 6 * c1 * c1) / 2)
        cases[f"triangle({c1:.4f}) + pair({c2:.4f})"] = block_diag(c1 * tri, c2 * pair)
    else:
        cases["triangle + pair: no matched scale (endpoints same sign)"] = None
    # two unequal pairs (equilibrium only if chord slopes agree)
    c1 = 0.3
    c2 = np.sqrt((1 - 2 * c1 * c1) / 2)
    cases["pair(0.3) + pair unequal"] = block_diag(c1 * pair, c2 * pair)
    for cname, Z in cases.items():
        if Z is None:
            print(f"{pname:11s} {cname}")
            continue
        res = np.abs(field(phi, Z)).max()
        if res > 1e-9:
            print(f"{pname:11s} {cname:38s} not an equilibrium (res={res:.2e})")
            continue
        J = fd_jacobian(phi, Z)
        top = np.linalg.eigvalsh((J + J.T) / 2).max()
        Q = dk_form(phi, dphi, Z)
        print(f"{pname:11s} {cname:38s} res={res:.1e} top eig FD={top:.4f} DK={np.linalg.eigvalsh(Q).max():.4f} inertia={inertia(J)}")

print("== cubic phi=t^3: +-Z_s are sinks for n>=4 ==")
cub = (lambda t: t**3, lambda t: 3 * t**2)
for n in (3, 4, 5, 6, 7):
    Z = (np.ones((n, n)) - np.eye(n)) / np.sqrt(n * (n - 1))
    be = -1 / np.sqrt(n * (n - 1))
    for sgn in (1, -1):
        J = fd_jacobian(cub[0], sgn * Z)
        w = np.linalg.eigvalsh((J + J.T) / 2)
        print(f"n={n} sign={sgn:+d} res={np.abs(field(cub[0], sgn*Z)).max():.1e} eig range [{w.min():.5f},{w.max():.5f}] predicted -n(n-3)beta^2={-n*(n-3)*be*be:.5f} inertia={inertia(J)}")


def flow_limit(phi, Z0, tmax=400.0):
    n = Z0.shape[0]

    def rhs(_, z):
        Z = z.reshape(n, n)
        Z = (Z + Z.T) / 2
        return field(phi, Z).ravel()

    sol = solve_ivp(rhs, (0, tmax), Z0.ravel(), rtol=1e-9, atol=1e-11, method="DOP853")
    Z = sol.y[:, -1].reshape(n, n)
    Z = off((Z + Z.T) / 2)
    return Z / np.sqrt(np.trace(Z @ Z))


def classify(Z):
    n = Z.shape[0]
    c = 1 / np.sqrt(n * (n - 1))
    if not np.allclose(abs(off(Z)) + c * np.eye(n), c, atol=1e-4):
        return "other"
    sg = np.sign(Z)
    tri_prod = [sg[i, j] * sg[j, k] * sg[k, i] for i, j, k in itertools.combinations(range(n), 3)]
    if all(t > 0 for t in tri_prod):
        return "balanced"
    if all(t < 0 for t in tri_prod):
        return "anti-balanced"
    return "equal-magnitude other"


def random_start(n):
    X = rng.standard_normal((n, n))
    X = off(X + X.T)
    return X / np.sqrt(np.trace(X @ X))


print("== simulated limits from uniform starts on the sphere ==")
for pname, phi, n, trials in (("t^2", PHIS["t^2"][0], 5, 150), ("exp", PHIS["exp"][0], 5, 150),
                              ("exp", PHIS["exp"][0], 6, 80), ("t^4", PHIS["t^4"][0], 5, 80),
                              ("t^3", cub[0], 5, 150), ("t^3", cub[0], 4, 150)):
    tally = {}
    for _ in range(trials):
        c = classify(flow_limit(phi, random_start(n)))
        tally[c] = tally.get(c, 0) + 1
    print(f"phi={pname:4s} n={n} trials={trials} {tally}")
