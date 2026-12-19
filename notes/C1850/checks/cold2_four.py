"""Cold referee check 2: four individuals (Proposition on p, q triads).

Run: uv run --no-project --with numpy --with scipy --with sympy python cold2_four.py
"""
import itertools
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

# --- symbolic identity: all six equations -------------------------------
pairs = list(itertools.combinations(range(1, 5), 2))
x = {p: sp.Symbol(f"x{p[0]}{p[1]}") for p in pairs}
X = sp.zeros(4, 4)
for (i, j), v in x.items():
    X[i - 1, j - 1] = X[j - 1, i - 1] = v
R = X * X
d = {p: sp.expand(R[p[0] - 1, p[1] - 1]) for p in pairs}
P = [x[1, 2] + x[3, 4], x[1, 3] + x[2, 4], x[1, 4] + x[2, 3]]
Q = [x[3, 4] - x[1, 2], x[2, 4] - x[1, 3], x[2, 3] - x[1, 4]]
dP = [d[1, 2] + d[3, 4], d[1, 3] + d[2, 4], d[1, 4] + d[2, 3]]
dQ = [d[3, 4] - d[1, 2], d[2, 4] - d[1, 3], d[2, 3] - d[1, 4]]
ok = True
for a in range(3):
    b, c = (a + 1) % 3, (a + 2) % 3
    ok &= sp.expand(dP[a] - P[b] * P[c]) == 0
    ok &= sp.expand(dQ[a] - Q[b] * Q[c]) == 0
print("symbolic: p and q obey the triad equations:", bool(ok))

# --- divergence time of a triad -------------------------------------------


def T_triad(p):
    """Blow-up time by quadrature when one magnitude is strictly weakest."""
    idx = int(np.argmin(np.abs(p)))
    o = [i for i in range(3) if i != idx]
    a = p[o[0]] ** 2 - p[idx] ** 2
    b = p[o[1]] ** 2 - p[idx] ** 2
    w0 = p[idx] * np.sign(p[o[0]] * p[o[1]])
    val, _ = quad(lambda w: 1 / np.sqrt((w * w + a) * (w * w + b)), w0, np.inf, limit=200)
    return val


def triad_limit_signs(p):
    idx = int(np.argmin(np.abs(p)))
    s = np.sign(p).astype(int)
    o = [i for i in range(3) if i != idx]
    s[idx] = s[o[0]] * s[o[1]]
    return s


def simulate(x0):
    """Integrate the full n=4 flow in direction/log-radius form; return limit direction."""
    def rhs(_, z):
        Z = np.zeros((4, 4))
        for k, (i, j) in enumerate(pairs):
            Z[i - 1, j - 1] = Z[j - 1, i - 1] = z[k]
        F = Z @ Z
        F -= np.diag(np.diag(F))
        lam = np.trace(Z @ Z @ Z)
        G = F - lam * Z
        return [G[i - 1, j - 1] for (i, j) in pairs]

    z0 = np.array(x0) / np.sqrt(2 * np.sum(np.array(x0) ** 2))
    sol = solve_ivp(rhs, (0, 600.0), z0, rtol=1e-10, atol=1e-12, method="DOP853")
    return sol.y[:, -1]


rng = np.random.default_rng(7)
agree = 0
pfirst = 0
kinds = {}
N = 400
for _ in range(N):
    x0 = rng.uniform(-1, 1, 6)
    xv = dict(zip(pairs, x0))
    p = np.array([xv[1, 2] + xv[3, 4], xv[1, 3] + xv[2, 4], xv[1, 4] + xv[2, 3]])
    q = np.array([xv[3, 4] - xv[1, 2], xv[2, 4] - xv[1, 3], xv[2, 3] - xv[1, 4]])
    Tp, Tq = T_triad(p), T_triad(q)
    if Tp < Tq:
        pfirst += 1
        s = triad_limit_signs(p)
        pred = {(1, 2): s[0], (3, 4): s[0], (1, 3): s[1], (2, 4): s[1], (1, 4): s[2], (2, 3): s[2]}
        kind = "all friendly" if all(s > 0) else "two against two"
    else:
        s = triad_limit_signs(q)
        pred = {(1, 2): -s[0], (3, 4): s[0], (1, 3): -s[1], (2, 4): s[1], (1, 4): -s[2], (2, 3): s[2]}
        kind = "one against three"
    kinds[kind] = kinds.get(kind, 0) + 1
    zl = simulate(x0)
    got = {pr: int(np.sign(v)) for pr, v in zip(pairs, zl)}
    equal_mag = np.allclose(np.abs(zl), 1 / np.sqrt(12), atol=1e-5)
    agree += (got == pred) and equal_mag
print(f"rule vs simulation: {agree}/{N} agree; p first in {pfirst}/{N}; outcomes {kinds}")

# --- scaling of T and the tie T(p)=T(q) -----------------------------------
p = np.array([0.9, -0.5, 0.2])
print("T(cp)*c constant:", [round(T_triad(c * p) * c, 10) for c in (0.5, 1.0, 3.0)])
# a start on the null set: q = p gives equal times; limit is not balanced
p = np.array([0.9, 0.7, 0.3])
q = p.copy()
x0 = {(1, 2): (p[0] - q[0]) / 2, (3, 4): (p[0] + q[0]) / 2, (1, 3): (p[1] - q[1]) / 2,
      (2, 4): (p[1] + q[1]) / 2, (1, 4): (p[2] - q[2]) / 2, (2, 3): (p[2] + q[2]) / 2}
zl = simulate([x0[pr] for pr in pairs])
print("tie start p=q limit direction (12,13,14,23,24,34):", np.round(zl, 4))
# a start where p does not diverge (two weakest equal, product negative) but q does
p = np.array([-0.9, 0.4, 0.4])
q = np.array([0.8, 0.5, 0.3])
x0 = {(1, 2): (p[0] - q[0]) / 2, (3, 4): (p[0] + q[0]) / 2, (1, 3): (p[1] - q[1]) / 2,
      (2, 4): (p[1] + q[1]) / 2, (1, 4): (p[2] - q[2]) / 2, (2, 3): (p[2] + q[2]) / 2}
zl = simulate([x0[pr] for pr in pairs])
print("p non-divergent, q divergent: limit", np.round(zl * np.sqrt(12), 4))
# neither diverges: both triads on their exceptional sets
q = np.array([-0.8, 0.3, 0.3])
x0 = {(1, 2): (p[0] - q[0]) / 2, (3, 4): (p[0] + q[0]) / 2, (1, 3): (p[1] - q[1]) / 2,
      (2, 4): (p[1] + q[1]) / 2, (1, 4): (p[2] - q[2]) / 2, (2, 3): (p[2] + q[2]) / 2}
# The limit direction is an unstable equilibrium, so integrate X itself (it stays bounded)
# over a moderate time instead of the normalized flow over a long one.


def rhs_x(_, z):
    Xm = np.zeros((4, 4))
    for k, (i, j) in enumerate(pairs):
        Xm[i - 1, j - 1] = Xm[j - 1, i - 1] = z[k]
    F = Xm @ Xm
    return [F[i - 1, j - 1] for (i, j) in pairs]


sol = solve_ivp(rhs_x, (0, 40.0), [x0[pr] for pr in pairs], rtol=1e-11, atol=1e-13, method="DOP853")
print("neither diverges: X(40) (12,13,14,23,24,34) =", np.round(sol.y[:, -1], 5),
      "expected x12,x34 =", round((-np.sqrt(0.81 - 0.16) + np.sqrt(0.64 - 0.09)) / 2, 5),
      round((-np.sqrt(0.81 - 0.16) - np.sqrt(0.64 - 0.09)) / 2, 5))
