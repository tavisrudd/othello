"""Floating-point family computation (uncertified, double precision).

Question: on the BST a-line, does the real monodromy-coboundary condition
for the Sym^3 normal-function source pin the source up to scale?

Family (BST (4.1), rescaled X = c x, Y = c y with c = a^2 - 4):
    Y^2 = X^3 + A2 X^2 + A4 X,  A2 = 2a(a-2),  A4 = (a-2)^2 (a+2)^2.
Singular fibres: a = -1 (I1), -2 (I4), oo (I1), 2 (I0*).
Candidate admissible sources (with a simple pole at a = 2 assumed):
    g(a) = (c0 + c1 a + c2 a^2) / (a - 2).
For each based loop gamma, J_gamma(g) = int_gamma g(a) w(a) da with
w = (p^3, p^2 q, p q^2, q^3), (p, q) the periods of dX/Y on two integral
cycles.  Condition (twist n): defect J_gamma - (N_gamma - I) c lies in
(2 pi i)^n R^4, i.e. Im-part coboundary for n = 2, Re-part for n = 3
(the Sym^5 paper's case).  We print singular values of the stacked real
system in unknowns (c0, c1, c2, b1..b4) for both parts.

Replay: uv run -q --with sympy --with numpy --with scipy --with mpmath python monodromy_rank.py
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

a, x = sp.symbols("a x")
A2 = 2 * a * (a - 2)
A4 = (a - 2) ** 2 * (a + 2) ** 2
f = x**3 + A2 * x**2 + A4 * x
fa = sp.diff(f, a)
fx = sp.diff(f, x)

# Gauss-Manin: d/da (x^j dx/y) = (alpha_j + beta_j x) dx/y + exact.
rows = []
for j in (0, 1):
    al, be, h0, h1, h2 = sp.symbols("al be h0 h1 h2")
    h = h0 + h1 * x + h2 * x**2
    expr = sp.expand(-sp.Rational(1, 2) * x**j * fa
                     - ((al + be * x + sp.diff(h, x)) * f - sp.Rational(1, 2) * h * fx))
    sol = sp.solve(sp.Poly(expr, x).all_coeffs(), [al, be, h0, h1, h2], dict=True)
    assert len(sol) == 1, sol
    rows.append([sp.simplify(sol[0][al]), sp.simplify(sol[0][be])])
M_sym = sp.Matrix(rows)
M_fun = sp.lambdify(a, M_sym, "numpy")


def initial_periods(a0):
    import mpmath as mp
    mp.mp.dps = 30
    a0 = mp.mpf(a0)
    A2v = 2 * a0 * (a0 - 2)
    A4v = (a0 - 2) ** 2 * (a0 + 2) ** 2
    disc = A2v**2 - 4 * A4v
    assert disc > 0
    r1 = (-A2v + mp.sqrt(disc)) / 2
    r2 = (-A2v - mp.sqrt(disc)) / 2
    e1, e2, e3 = sorted([mp.mpf(0), r1, r2], reverse=True)
    # factored forms keep the sign exact near the endpoints
    Fp = lambda t: (t - e1) * (t - e2) * (t - e3)
    Y = np.zeros((2, 2), dtype=complex)
    for jj in (0, 1):
        v1 = mp.quad(lambda t: t**jj / mp.sqrt(abs(Fp(t))), [e3, e2])
        v2 = mp.quad(lambda t: t**jj / mp.sqrt(abs(Fp(t))), [e2, e1])
        Y[jj, 0] = 2 * float(v1)
        Y[jj, 1] = 2j * float(v2)
    return Y


SOURCES = [lambda z, k=k: z**k / (z - 2) for k in range(3)]


def rhs_factory(z0, z1):
    dz = z1 - z0

    def rhs(t, s):
        z = z0 + t * dz
        Y = s[:4].reshape(2, 2)
        dY = np.array(M_fun(z), dtype=complex) @ Y
        p, q = Y[0, 0], Y[0, 1]
        w = np.array([p**3, p**2 * q, p * q**2, q**3])
        dJ = np.concatenate([g(z) * w for g in SOURCES])
        return np.concatenate([dY.ravel(), dJ]) * dz

    return rhs


def run_path(pts, Y0):
    s = np.concatenate([Y0.ravel(), np.zeros(4 * len(SOURCES), dtype=complex)])
    for z0, z1 in zip(pts[:-1], pts[1:]):
        r = solve_ivp(rhs_factory(z0, z1), (0, 1), s, method="DOP853", rtol=1e-13, atol=1e-16)
        s = r.y[:, -1]
    return s[:4].reshape(2, 2), s[4:].reshape(len(SOURCES), 4)


def circle(c, rad, th0, n=64):
    th = th0 + np.linspace(0, 2 * np.pi, n + 1)
    return list(c + rad * np.exp(1j * th))


def sym3(Mg):
    # (p, q) -> (p, q) Mg; return N with w_end = N w_start.
    P, Q = sp.symbols("P Q")
    pn = P * Mg[0, 0] + Q * Mg[1, 0]
    qn = P * Mg[0, 1] + Q * Mg[1, 1]
    mons = [P**3, P**2 * Q, P * Q**2, Q**3]
    new = [sp.expand(pn**3), sp.expand(pn**2 * qn), sp.expand(pn * qn**2), sp.expand(qn**3)]
    N = np.zeros((4, 4))
    for i, e in enumerate(new):
        poly = sp.Poly(e, P, Q)
        for jdx, m in enumerate(mons):
            N[i, jdx] = float(poly.coeff_monomial(m))
    return N


a0 = -1.5
Y0 = initial_periods(a0)
loops = {
    "-2": circle(-2.0, 0.5, 0.0),
    "-1": circle(-1.0, 0.5, np.pi),
}
stem = [a0, a0 + 1.5j, 2 + 1.5j, 2 + 0.5j]
loops["2"] = stem + circle(2.0, 0.5, np.pi / 2)[1:] + stem[::-1][1:]

print("Gauss-Manin matrix:", M_sym)
print("initial periods row 1:", Y0[0])
blocks_im, blocks_re, Ns = [], [], {}
for name, pts in loops.items():
    Y1, J = run_path(pts, Y0)
    Mg = np.linalg.solve(Y0, Y1)
    Mr = np.round(Mg.real).astype(int)
    print(f"loop {name}: M =", Mr.tolist(), " max|M - round| =", float(np.max(np.abs(Mg - Mr))))
    N = sym3(sp.Matrix(Mr))
    Ns[name] = N
    w0 = np.array([Y0[0, 0] ** 3, Y0[0, 0] ** 2 * Y0[0, 1], Y0[0, 0] * Y0[0, 1] ** 2, Y0[0, 1] ** 3])
    w1 = np.array([Y1[0, 0] ** 3, Y1[0, 0] ** 2 * Y1[0, 1], Y1[0, 0] * Y1[0, 1] ** 2, Y1[0, 1] ** 3])
    print("   check |N w0 - w1| =", float(np.max(np.abs(N @ w0 - w1))))
    blocks_im.append(np.hstack([J.T.imag, -(N - np.eye(4))]))
    blocks_re.append(np.hstack([J.T.real, -(N - np.eye(4))]))

for label, blocks in (("Im (twist 2)", blocks_im), ("Re (twist 3)", blocks_re)):
    A = np.vstack(blocks)
    A = A / np.max(np.abs(A), axis=0)  # column scaling
    sv = np.linalg.svd(A, compute_uv=False)
    _, _, Vt = np.linalg.svd(A)
    print(label, "singular values:", " ".join(f"{s:.3e}" for s in sv))
    kv = Vt[-1] / np.max(np.abs(Vt[-1]))
    print(label, "null vector (scaled cols):", " ".join(f"{v:.6f}" for v in kv))

# Unscaled null vector of the Im (twist 2) system; ratios of source coefficients.
A = np.vstack(blocks_im)
_, sv, Vt = np.linalg.svd(A)
nv = Vt[-1]
c = nv[:3] / nv[2]
print("Im system unscaled singular values:", " ".join(f"{s:.3e}" for s in sv))
print("source ratios c0/c2, c1/c2:", repr(c[0]), repr(c[1]))
from fractions import Fraction
for v in c[:2]:
    print("  best rational (den <= 1000):", Fraction(v).limit_denominator(1000), " err", abs(v - float(Fraction(v).limit_denominator(1000))))
print("coboundary b / c2:", " ".join(f"{v:.12g}" for v in nv[3:] / nv[2]))
