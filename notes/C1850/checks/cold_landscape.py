"""Cold-referee check of Theorem 2, Lemma 3, the n = 4 graph and the jammed counts.

Replay: uv run --no-project --with numpy python cold_landscape.py
"""
import itertools
import numpy as np

rng = np.random.default_rng(1850)


def off(M):
    return M - np.diag(np.diag(M))


def basis(n):
    out = []
    for i, j in itertools.combinations(range(n), 2):
        E = np.zeros((n, n))
        E[i, j] = E[j, i] = 2 ** -0.5
        out.append(E)
    return out


def field(Z):
    return off(Z @ Z) - np.trace(Z @ Z @ Z) * Z


def inertia(Z, tol=1e-7):
    """Eigenvalues of the linearization on the tangent space at Z, two ways."""
    n = len(Z)
    lam = np.trace(Z @ Z @ Z)
    B = basis(n)
    z = np.array([np.trace(Z @ E) for E in B])
    # orthonormal basis of the tangent space
    q, _ = np.linalg.qr(np.column_stack([z, np.eye(len(B))]))
    T = q[:, 1:len(B)]
    assert abs(T.T @ z).max() < 1e-10
    Hs = [sum(c * E for c, E in zip(col, B)) for col in T.T]
    L = np.array([[np.trace(K @ (off(Z @ H + H @ Z) - lam * H)) for H in Hs] for K in Hs])
    assert abs(L - L.T).max() < 1e-10
    # finite-difference Jacobian of the sphere field, restricted to the tangent space
    eps = 1e-6
    J = np.array([[np.trace(K @ (field(Z + eps * H) - field(Z - eps * H))) / (2 * eps)
                   for H in Hs] for K in Hs])
    assert abs(J - L).max() < 1e-6, abs(J - L).max()
    ev = np.linalg.eigvalsh(L)
    return (int((ev > tol).sum()), int((abs(ev) <= tol).sum()), int((ev < -tol).sum())), ev


def entf(n, k, iters=20000):
    """Rank-k projection with constant diagonal k/n, by alternating projection."""
    V = rng.standard_normal((n, k))
    for _ in range(iters):
        V *= (k / n) ** 0.5 / np.linalg.norm(V, axis=1, keepdims=True)
        u, _, vt = np.linalg.svd(V, full_matrices=False)
        V = u @ vt
    P = V @ V.T
    return P


def connected(Z, tol=1e-6):
    n = len(Z)
    A = (abs(Z) > tol).astype(int) + np.eye(n, dtype=int)
    return (np.linalg.matrix_power(A, n) > 0).all()


print("Theorem 2(a): n k | found (u,0,s) | formula | lambda err | Lemma 3 rank")
bad = 0
for n in range(3, 10):
    for k in range(1, n):
        P = entf(n, k)
        if abs(np.diag(P) - k / n).max() > 1e-9 or abs(P @ P - P).max() > 1e-9:
            print(n, k, "alternating projection did not converge; skipped")
            continue
        a = ((n - k) / (n * k)) ** 0.5
        b = -(k / (n * (n - k))) ** 0.5
        Z = (a - b) * P + b * np.eye(n)
        assert abs(np.diag(Z)).max() < 1e-9 and abs(np.trace(Z @ Z) - 1) < 1e-9
        assert abs(field(Z)).max() < 1e-9
        if not connected(Z):
            print(n, k, "disconnected sample; skipped")
            continue
        got, _ = inertia(Z)
        want = ((k - 1) * (k + 2) // 2, (k - 1) * (n - k - 1), (n - k - 1) * (n - k + 2) // 2)
        lam_err = abs(np.trace(Z @ Z @ Z) - (n - 2 * k) / (n * k * (n - k)) ** 0.5)
        # Lemma 3: rank of M -> diag(M + M^T) on {M = P M Q}
        Q = np.eye(n) - P
        rows = []
        for i in range(n):
            for j in range(n):
                N = np.zeros((n, n)); N[i, j] = 1
                M = P @ N @ Q
                rows.append(np.diag(M + M.T))
        rk = np.linalg.matrix_rank(np.array(rows), tol=1e-8)
        ok = got == want and lam_err < 1e-9 and rk == n - 1
        bad += not ok
        print(n, k, got, want, f"{lam_err:.1e}", rk, "ok" if ok else "MISMATCH")
print("mismatches:", bad)

print("\nTheorem 2(b): rates at a balanced state, times sqrt(n(n-1))")
for n in (3, 4, 5, 7):
    s = rng.choice([-1, 1], n)
    Z = (np.outer(s, s) - np.eye(n)) / (n * (n - 1)) ** 0.5
    _, ev = inertia(Z)
    vals, cnt = np.unique(np.round(ev * (n * (n - 1)) ** 0.5, 8), return_counts=True)
    print(n, dict(zip(vals.tolist(), cnt.tolist())), "expected", {-n: n * (n - 3) // 2, -2: n - 1})

print("\nTheorem 2(c): disconnected equilibria, largest eigenvalue of L and q(H) of the proof")


def blockdiag(*Bs):
    n = sum(len(B) for B in Bs)
    Z = np.zeros((n, n)); p = 0
    for B in Bs:
        Z[p:p + len(B), p:p + len(B)] = B; p += len(B)
    return Z


def bal(m):
    return np.ones((m, m)) - np.eye(m)


cases = {
    "balanced 4 + isolated 1": blockdiag(bal(4), np.zeros((1, 1))),
    "balanced 3 + isolated 2": blockdiag(bal(3), np.zeros((2, 2))),
    "2-block + 2-block (unequal)": blockdiag(0.3 * bal(2), 0.9 * bal(2)),
    # lambda-matching: blocks c_i*(J-I) of sizes m_i need c_i*(m_i-2) equal
    "balanced 3 + balanced 4": blockdiag(2 * bal(3), 1 * bal(4)),
    "balanced 3 + anti-balanced 3 fails matching": None,
}
for name, Z in cases.items():
    if Z is None:
        continue
    Z = Z / np.trace(Z @ Z) ** 0.5
    res = abs(field(Z)).max()
    got, ev = inertia(Z)
    print(f"{name}: residual {res:.1e}, inertia {got}, max rate {ev.max():.4f}")

print("\nJammed six-person state (5-ring of friends, rest hostile)")
S = -np.ones((6, 6)) + np.eye(6)
for i in range(5):
    S[i, (i + 1) % 5] = S[(i + 1) % 5, i] = 1
print("off(S^2) = 0:", abs(off(S @ S)).max() == 0, " S^2 = 5I:", abs(S @ S - 5 * np.eye(6)).max() == 0)
Z = S / np.trace(S @ S) ** 0.5
print("inertia (unstable, neutral, stable):", inertia(Z)[0], " lambda:", round(np.trace(Z @ Z @ Z), 12))
print("single flips: change in number of unbalanced triads =",
      sorted({int(S[i, j] * (S @ S)[i, j]) for i in range(6) for j in range(i)}))

print("\nn = 4, k = 2: sign-pattern supports of orthogonal symmetric zero-diagonal matrices")
# exact: rows unit and orthogonal; enumerate zero patterns numerically by Newton from random starts
sup = set()
for _ in range(400):
    P = entf(4, 2, iters=3000)
    Z = 2 * P - np.eye(4)
    if abs(np.diag(Z)).max() > 1e-8:
        continue
    sup.add(tuple((abs(Z[np.triu_indices(4, 1)]) > 1e-5).astype(int)))
print("supports seen (entries 12,13,14,23,24,34):", sorted(sup))
