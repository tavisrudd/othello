"""Cold-referee check of the triad paragraph, Theorem 1, Corollary 4 and the capped model.

Replay: uv run --no-project --with numpy python cold_flows.py
"""
import itertools
import numpy as np

rng = np.random.default_rng(18500)


def off(X):
    i = np.arange(X.shape[-1])
    Y = X.copy()
    Y[..., i, i] = 0
    return Y


def sphere_field(Z):
    W = off(Z @ Z)
    lam = np.einsum("bij,bji->b", Z, W)
    return W - lam[:, None, None] * Z, lam


def run_sphere(Z, steps=3000, dt=0.03):
    """RK4 on the sphere for a batch; also accumulates log r and t = int dtau / r."""
    logr = np.zeros(len(Z)); t = np.zeros(len(Z))
    for _ in range(steps):
        a, lam = sphere_field(Z)
        b, _ = sphere_field(Z + dt / 2 * a)
        c, _ = sphere_field(Z + dt / 2 * b)
        d, _ = sphere_field(Z + dt * c)
        t += dt * np.exp(-logr)
        logr += dt * lam
        Z = Z + dt / 6 * (a + 2 * b + 2 * c + d)
        Z /= np.sqrt(np.einsum("bij,bij->b", Z, Z))[:, None, None]
    return Z, logr, t


def sym(n, B, dist="uniform"):
    U = rng.uniform(-1, 1, (B, n, n)) if dist == "uniform" else rng.standard_normal((B, n, n))
    U = np.triu(U, 1)
    return U + np.swapaxes(U, 1, 2)


def balanced(Z, tol=0.0):
    """All triads positive (entries nonzero)."""
    n = Z.shape[-1]
    S = np.sign(Z)
    ok = np.ones(len(Z), bool)
    for i, j, k in itertools.combinations(range(n), 3):
        ok &= S[:, i, j] * S[:, j, k] * S[:, k, i] > tol
    return ok


print("Theorem 1: random symmetric starts, normalized flow")
for n, B in ((3, 2000), (4, 2000), (5, 2000), (6, 1000), (8, 500), (12, 200)):
    X0 = sym(n, B)
    r0 = np.sqrt(np.einsum("bij,bij->b", X0, X0))
    Z, logr, t = run_sphere(X0 / r0[:, None, None])
    ok = balanced(Z)
    iu = np.triu_indices(n, 1)
    mag = abs(Z[:, iu[0], iu[1]])
    ratio = (mag.max(1) / mag.min(1))[ok].max() if ok.any() else np.nan
    lam = np.einsum("bij,bjk,bki->b", Z, Z, Z)
    print(f"n={n:2d} starts={B} balanced={ok.sum()} max|ratio-1|={ratio - 1:.1e} "
          f"lambda-(n-2)/sqrt(n(n-1)) max={abs(lam[ok] - (n - 2) / (n * (n - 1)) ** 0.5).max():.1e} "
          f"blow-up time T*r0: median {np.median(t * 1):.3f} (finite, log r end median {np.median(logr):.0f})")

print("\nCorollary 4 at n = 4: frequencies of the 8 balanced states, uniform and Gaussian starts")
for dist in ("uniform", "gauss"):
    B = 20000
    X0 = sym(4, B, dist)
    Z, _, _ = run_sphere(X0 / np.sqrt(np.einsum("bij,bij->b", X0, X0))[:, None, None], steps=1500)
    ok = balanced(Z)
    s = np.sign(Z[:, 0, 1:])  # s_1 = +1 normalisation
    code = ((s > 0) * np.array([4, 2, 1])).sum(1)[ok]
    cnt = np.bincount(code, minlength=8)
    chi2 = ((cnt - ok.sum() / 8) ** 2 / (ok.sum() / 8)).sum()
    print(dist, "balanced", ok.sum(), "of", B, "counts", cnt.tolist(), f"chi2(7 dof)={chi2:.1f}")

print("\nTriad: exact rule versus integration of x'=yz, y'=zx, z'=xy on the sphere")
B = 20000
X0 = sym(3, B)
Z, _, _ = run_sphere(X0 / np.sqrt(np.einsum("bij,bij->b", X0, X0))[:, None, None], steps=3000)
v0 = np.stack([X0[:, 0, 1], X0[:, 0, 2], X0[:, 1, 2]], 1)
v1 = np.stack([Z[:, 0, 1], Z[:, 0, 2], Z[:, 1, 2]], 1)
order = np.argsort(abs(v0), 1)
pred = np.sign(v0).copy()
weak = order[:, 0]
rows = np.arange(B)
pred[rows, weak] = np.sign(v0[rows, order[:, 1]] * v0[rows, order[:, 2]])
print("limit signs follow 'two strongest keep sign, weakest takes their product':",
      int((np.sign(v1) == pred).all(1).sum()), "of", B)
# exceptional set: two weakest equal in magnitude and xyz <= 0
exc = []
for m in (0.0, 0.3, 0.7, 1.0):
    for sx in (1, -1):
        y = m; z = -sx * m  # xyz = -m^2 <= 0 with |y| = |z| = m <= |x| = 1
        exc.append([sx, y, z])
exc = np.array(exc, float)
E = np.zeros((len(exc), 3, 3))
E[:, 0, 1] = E[:, 1, 0] = exc[:, 0]; E[:, 0, 2] = E[:, 2, 0] = exc[:, 1]; E[:, 1, 2] = E[:, 2, 1] = exc[:, 2]
Zf, _, _ = run_sphere(E / np.sqrt(np.einsum("bij,bij->b", E, E))[:, None, None], steps=3000)
vf = np.stack([Zf[:, 0, 1], Zf[:, 0, 2], Zf[:, 1, 2]], 1)
for a, b in zip(exc, vf):
    print("  start", a, "-> direction", np.round(b, 4), "balanced" if b.prod() > 1e-9 else "not balanced")

print("\nCapped model at n = 9")
n = 9
g = np.repeat(np.arange(3), 3)
S = np.where(g[:, None] == g[None, :], 1.0, -1.0); np.fill_diagonal(S, 0)
num = S * (S @ S)
print("numbers S_ij (S^2)_ij: inside", sorted(set(num[g[:, None] == g[None, :]].tolist()) - {0.0}),
      "between", sorted(set(num[g[:, None] != g[None, :]].tolist())))


def capped(X):
    return (1 - X * X) * off(X @ X)


iu = np.triu_indices(n, 1)
eps = 1e-6
J = np.zeros((36, 36))
for c, (i, j) in enumerate(zip(*iu)):
    Hm = np.zeros((1, n, n)); Hm[0, i, j] = Hm[0, j, i] = eps
    d = (capped(S[None] + Hm) - capped(S[None] - Hm))[0] / (2 * eps)
    J[:, c] = d[iu]
print("Jacobian at the three-clique pattern: off-diagonal max", f"{abs(J - np.diag(np.diag(J))).max():.1e}",
      "diagonal values", sorted(set(np.round(np.diag(J), 6).tolist())))


def run_capped(X, steps, dt):
    for _ in range(steps):
        a = capped(X); b = capped(X + dt / 2 * a); c = capped(X + dt / 2 * b); d = capped(X + dt * c)
        X = X + dt / 6 * (a + 2 * b + 2 * c + d)
    return X


for amp, steps, dt in ((1.0, 2000, 0.02), (0.1, 3500, 0.02), (0.01, 7000, 0.05)):
    B = 5000
    X = run_capped(amp * sym(n, B), steps, dt)
    conv = (abs(abs(X[:, iu[0], iu[1]]) - 1) < 1e-3).all(1)
    ok = balanced(X) & conv
    Sg = np.sign(X)
    three = np.zeros(B, bool)
    jam = conv & ~ok
    # count three-clique-type limits: positive graph is a disjoint union of three triangles
    A = (Sg > 0).astype(int)
    deg = A.sum(1)
    three = jam & (deg == 2).all(1) & (np.einsum("bij,bjk,bki->b", A, A, A) == 18)
    para = ok & (Sg[:, iu[0], iu[1]] > 0).all(1)
    print(f"uniform on [-{amp},{amp}]: {B} starts, converged to a sign pattern {conv.sum()}, balanced {ok.sum()}, "
          f"unbalanced sign patterns {jam.sum()} (three cliques of three: {three.sum()}), "
          f"all-friendly {para.sum()} (2^-8 * B = {B / 256:.0f})")
