"""Referee checks for C1848 report sections 2.2-2.6 (independent of balance_landscape.py).

Replay: uv run --no-project --with numpy --with scipy python referee_landscape.py
Floating point only; fixed seeds.  Prints one short line per check.
"""
import itertools
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(20261218)


def off(M):
    return M - np.diag(np.diag(M))


def basis(n):
    """Orthonormal basis of symmetric zero-diagonal matrices."""
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            E = np.zeros((n, n))
            E[i, j] = E[j, i] = 1 / np.sqrt(2)
            out.append(E)
    return out


def hessian_spectrum(Z):
    """Spectrum of the linearisation of Z' = off(Z^2) - tr(Z^3) Z on the tangent space at Z."""
    n = Z.shape[0]
    lam = np.trace(Z @ Z @ Z)
    assert np.allclose(off(Z @ Z), lam * Z, atol=1e-7), "not an equilibrium"
    B = basis(n)
    z = np.array([np.sum(Z * E) for E in B])
    # orthonormal basis of z-perp in coordinates
    Q, _ = np.linalg.qr(np.column_stack([z, np.eye(len(B))]))
    T = Q[:, 1:len(B)]
    Hs = [sum(c * E for c, E in zip(T[:, a], B)) for a in range(T.shape[1])]
    L = np.zeros((len(Hs), len(Hs)))
    for a, H in enumerate(Hs):
        img = off(Z @ H + H @ Z) - 3 * np.trace(Z @ Z @ H) * Z - lam * H
        for b, G in enumerate(Hs):
            L[b, a] = np.sum(G * img)
    assert np.allclose(L, L.T, atol=1e-8)
    return np.linalg.eigvalsh(L)


def counts(ev, tol=1e-6):
    return int((ev > tol).sum()), int((ev < -tol).sum()), int((abs(ev) <= tol).sum())


def entf_projection(n, k, iters=200000):
    """Random rank-k projection with constant diagonal k/n via frame-potential descent."""
    if k == 1:
        s = rng.choice([-1.0, 1.0], n)
        return np.outer(s, s) / n
    if k == n - 1:
        return np.eye(n) - entf_projection(n, 1)
    if k > n / 2:
        return np.eye(n) - entf_projection(n, n - k)
    F = rng.normal(size=(k, n))
    F /= np.linalg.norm(F, axis=0)
    step = 0.02
    for _ in range(iters):
        S = F @ F.T - (n / k) * np.eye(k)
        if np.linalg.norm(S) < 1e-13:
            break
        F = F - step * S @ F
        F /= np.linalg.norm(F, axis=0)
    assert np.linalg.norm(F @ F.T - (n / k) * np.eye(k)) < 1e-10, (n, k)
    return (k / n) * F.T @ F


def connected_eq(n, k):
    P = entf_projection(n, k)
    c = 1 / np.sqrt(n * k * (n - k))
    Z = n * c * P - k * c * np.eye(n)
    return Z


def check_b():
    bad = 0
    tested = 0
    for n in range(3, 11):
        for k in range(1, n):
            if n == 4 and k == 2 and False:
                continue
            for _ in range(2):
                Z = connected_eq(n, k)
                if np.min(np.abs(Z[np.triu_indices(n, 1)])) < 1e-9:
                    pass  # may be disconnected; formula still tested below only if connected
                A = (np.abs(Z) > 1e-9).astype(int)
                reach = np.linalg.matrix_power(A + np.eye(n, dtype=int), n)
                connected = (reach > 0).all()
                ev = hessian_spectrum(Z)
                got = counts(ev)
                want = (k * (k + 1) // 2 - 1, (n - k) * (n - k + 1) // 2 - 1, (k - 1) * (n - k - 1))
                lam = np.trace(Z @ Z @ Z)
                tested += 1
                if connected and (got != want or abs(lam - (n - 2 * k) / np.sqrt(n * k * (n - k))) > 1e-8):
                    bad += 1
                    print("  MISMATCH", n, k, got, want)
    print(f"(b) index/coindex/nullity vs formula, n=3..10, all k: {tested} equilibria, {bad} mismatches")


def block_eq(blocks):
    """Direct sum; blocks = list of (n_c, k_c) or (m, 0) for m isolated nodes.  Common lambda sign needed."""
    nz = [(n, k) for n, k in blocks if k > 0]
    signs = {np.sign(n - 2 * k) for n, k in nz}
    assert len(signs) == 1
    eps = signs.pop()
    mats = []
    for n, k in blocks:
        if k == 0:
            mats.append(np.zeros((n, n)))
            continue
        P = entf_projection(n, k)
        if eps == 0:
            a = rng.uniform(0.5, 2.0)
            al, be = a, -a
        else:
            lam = eps
            al = lam * (n - k) / (n - 2 * k)
            be = lam - al
        assert al > 0 > be
        mats.append((al - be) * P + be * np.eye(n))
    N = sum(n for n, _ in blocks)
    Z = np.zeros((N, N))
    p = 0
    for M in mats:
        m = M.shape[0]
        Z[p:p + m, p:p + m] = M
        p += m
    Z = off(Z)
    return Z / np.linalg.norm(Z)


def check_c():
    cases = [
        [(3, 1), (1, 0)], [(3, 1), (3, 1)], [(4, 1), (3, 1)], [(3, 1), (2, 0)], [(2, 1), (2, 1)],
        [(2, 1), (2, 1), (2, 1)], [(2, 1), (1, 0)], [(4, 2), (2, 1)], [(3, 2), (3, 2)], [(3, 2), (1, 0)],
        [(5, 2), (4, 1)], [(4, 3), (3, 2), (2, 0)], [(6, 3), (4, 2), (2, 1)], [(5, 1), (1, 0)],
    ]
    fails = 0
    for blocks in cases:
        Z = block_eq(blocks)
        ev = hessian_spectrum(Z)
        i, c, z = counts(ev)
        if i < 1:
            fails += 1
        print(f"  blocks {blocks}: index {i}, coindex {c}, nullity {z}, lambda {np.trace(Z@Z@Z):+.4f}")
    print(f"(c) disconnected / zero-block equilibria with no growth direction: {fails} of {len(cases)}")
    # balanced rates
    for n in (3, 5, 8):
        s = rng.choice([-1.0, 1.0], n)
        Z = off(np.outer(s, s)) / np.sqrt(n * (n - 1))
        ev = np.round(hessian_spectrum(Z) * np.sqrt(n * (n - 1)), 6)
        vals, mult = np.unique(ev, return_counts=True)
        print(f"  balanced n={n}: rates*sqrt(n(n-1)) {dict(zip(vals.tolist(), mult.tolist()))}"
              f" expect {{-n: {n*(n-3)//2}, -2: {n-1}}}")


def flow(Z0, T=400.0, bounded=False):
    n = Z0.shape[0]
    iu = np.triu_indices(n, 1)

    def rhs(t, y):
        Z = np.zeros((n, n))
        Z[iu] = y
        Z = Z + Z.T
        G = off(Z @ Z)
        if bounded:
            return ((1 - Z * Z) * G)[iu]
        return (G - np.trace(Z @ Z @ Z) * Z)[iu]

    sol = solve_ivp(rhs, (0, T), Z0[iu], rtol=1e-9, atol=1e-11, method="DOP853")
    Z = np.zeros((n, n))
    Z[iu] = sol.y[:, -1]
    return Z + Z.T


def is_balanced_sign(Z):
    n = Z.shape[0]
    s = np.sign(Z[0].copy())
    s[0] = 1
    return bool((np.sign(Z) == np.sign(off(np.outer(s, s)))).all()), s


def rand_start(n, law="gauss"):
    if law == "gauss":
        A = rng.normal(size=(n, n))
    else:
        A = rng.uniform(-100, 100, size=(n, n))
    Z = off(np.triu(A, 1) + np.triu(A, 1).T)
    return Z / np.linalg.norm(Z)


def check_d():
    for n, runs in ((3, 300), (4, 300), (5, 300), (7, 200), (9, 150), (10, 100), (16, 40)):
        ok = 0
        eq = 0
        for _ in range(runs):
            Z = flow(rand_start(n, "unif"), T=60 * np.sqrt(n))
            b, s = is_balanced_sign(Z)
            ok += b
            eq += np.allclose(Z, off(np.outer(s, s)) / np.sqrt(n * (n - 1)), atol=1e-6)
        print(f"(d) n={n}: {ok}/{runs} balanced sign pattern, {eq}/{runs} at equal-strength equilibrium")
    # starts near saddles of each k, including continua with nullity > 0
    tot = ok = 0
    for n in (6, 8):
        for k in range(2, n):
            for _ in range(10):
                Z = connected_eq(n, k) + 1e-4 * rand_start(n)
                Z /= np.linalg.norm(Z)
                b, _ = is_balanced_sign(flow(Z, T=600))
                tot += 1
                ok += b
    print(f"(d) starts 1e-4 from connected saddles (n=6,8; all k>=2): {ok}/{tot} end balanced")
    tot = ok = 0
    for blocks in ([(3, 1), (3, 1)], [(4, 1), (1, 0)], [(2, 1), (2, 1), (2, 1)], [(5, 1), (2, 0)]):
        for _ in range(10):
            Z = block_eq(blocks) + 1e-4 * rand_start(sum(b[0] for b in blocks))
            Z /= np.linalg.norm(Z)
            b, _ = is_balanced_sign(flow(Z, T=600))
            tot += 1
            ok += b
    print(f"(d) starts 1e-4 from disconnected saddles: {ok}/{tot} end balanced")


def check_blowup():
    # X' = off(X^2): finite-time blow-up, direction balanced
    n = 6
    X0 = rand_start(n) * 3.0
    iu = np.triu_indices(n, 1)

    def rhs(t, y):
        X = np.zeros((n, n))
        X[iu] = y
        X = X + X.T
        return off(X @ X)[iu]

    ev = lambda t, y: np.linalg.norm(y) - 1e8
    ev.terminal = True
    sol = solve_ivp(rhs, (0, 1e3), X0[iu], rtol=1e-10, atol=1e-10, events=ev, method="DOP853")
    X = np.zeros((n, n))
    X[iu] = sol.y[:, -1]
    X = X + X.T
    b, s = is_balanced_sign(X)
    ratio = np.abs(X[iu]).max() / np.abs(X[iu]).min()
    print(f"(d) X'=off(X^2), n=6: |X| reached 1e8 at t={sol.t[-1]:.4f}; balanced sign {b}; max/min |x_ij| = {ratio:.6f}")


def check_e():
    n = 4
    keys = {}
    runs = 4000
    for law in ("gauss", "shifted"):
        cnt = {}
        for _ in range(runs):
            Z0 = rand_start(n)
            if law == "shifted":
                Z0 = Z0 + 0.25 * off(np.ones((n, n)))
                Z0 /= np.linalg.norm(Z0)
            Z = flow(Z0, T=80)
            b, s = is_balanced_sign(Z)
            if b:
                cnt[tuple(s.astype(int))] = cnt.get(tuple(s.astype(int)), 0) + 1
        freq = sorted(v / runs for v in cnt.values())
        print(f"(e) n=4, {law} starts: {len(cnt)} states hit; freq min {freq[0]:.3f} max {freq[-1]:.3f} (1/8 = 0.125)")


def check_conference6():
    # Paley conference matrix on 6 points (pentagon + point at infinity)
    C = np.zeros((6, 6))
    for i in range(5):
        for j in range(5):
            if i != j:
                C[i, j] = 1 if (i - j) % 5 in (1, 4) else -1
    C[5, :5] = C[:5, 5] = 1
    assert np.allclose(C @ C, 5 * np.eye(6))
    Z = C / np.linalg.norm(C)
    ev = np.round(hessian_spectrum(Z), 6)
    vals, mult = np.unique(ev, return_counts=True)
    print(f"2.5 conference n=6 rates {dict(zip(vals.tolist(), mult.tolist()))}; 2*sqrt3/sqrt30 = {2*np.sqrt(3)/np.sqrt(30):.6f}")
    vals = {}
    for bits in itertools.product([1, -1], repeat=5):
        s = np.array((1,) + bits, float)
        v = int(round(s @ C @ s))
        vals[v] = vals.get(v, 0) + 1
    print(f"2.5 s^T S s over the 32 balanced states: {dict(sorted(vals.items()))}")
    # rescaling identity
    y = rng.normal(size=6)
    X = C * np.outer(y, y)
    lhs = np.trace(X @ X @ X) / 6
    rhs = sum(C[i, j] * C[j, k] * C[k, i] * (y[i] * y[j] * y[k]) ** 2 for i, j, k in itertools.combinations(range(6), 3))
    print(f"2.5 rescaling identity residual {abs(lhs - rhs):.2e}")
    hits = {}
    runs = 600
    for _ in range(runs):
        Z0 = Z + 1e-3 * rand_start(6)
        Z0 /= np.linalg.norm(Z0)
        b, s = is_balanced_sign(flow(Z0, T=300))
        v = int(round(s @ C @ s)) if b else None
        hits[v] = hits.get(v, 0) + 1
    print(f"2.5 noise at conference state, {runs} runs, limit by s^T S s: {hits}")


def check_bounded9():
    n = 9
    S = -np.ones((n, n))
    for c in range(3):
        S[3 * c:3 * c + 3, 3 * c:3 * c + 3] = 1
    S = off(S)
    q = (S * (S @ S))[np.triu_indices(n, 1)]
    tri_bal = all(S[i, j] * S[j, k] * S[k, i] > 0 for i, j, k in itertools.combinations(range(n), 3))
    print(f"2.6 n=9 three cliques: S_ij (S^2)_ij values {sorted(set(q.astype(int).tolist()))}; balanced: {tri_bal}")
    # finite-difference Jacobian of the bounded field at S
    iu = np.triu_indices(n, 1)
    m = len(iu[0])

    def f(y):
        X = np.zeros((n, n))
        X[iu] = y
        X = X + X.T
        return ((1 - X * X) * off(X @ X))[iu]

    y0 = S[iu]
    J = np.zeros((m, m))
    h = 1e-6
    for a in range(m):
        e = np.zeros(m)
        e[a] = h
        J[:, a] = (f(y0 + e) - f(y0 - e)) / (2 * h)
    offdiag = np.abs(J - np.diag(np.diag(J))).max()
    print(f"2.6 Jacobian at S: max |off-diagonal| {offdiag:.1e}; diagonal values {sorted(set(np.round(np.diag(J)).astype(int).tolist()))}")
    stay = 0
    runs = 40
    for _ in range(runs):
        X0 = np.clip(S + 0.3 * off(np.triu(rng.uniform(-1, 1, (n, n)), 1) + np.triu(rng.uniform(-1, 1, (n, n)), 1).T), -0.999, 0.999)
        X = flow(X0, T=60, bounded=True)
        stay += np.allclose(X, S, atol=1e-4)
    print(f"2.6 bounded flow from S + uniform(-0.3,0.3) noise inside the cube: {stay}/{runs} return to S")
    ok = 0
    for _ in range(runs):
        Z0 = S / np.linalg.norm(S) + 0.02 * rand_start(n)
        Z0 /= np.linalg.norm(Z0)
        b, _ = is_balanced_sign(flow(Z0, T=400))
        ok += b
    ev = hessian_spectrum(S / np.linalg.norm(S)) if np.allclose(off(S @ S), (np.sum(S * (S @ S)) / np.sum(S * S)) * S) else None
    print(f"2.6 sphere flow from near the same S: {ok}/{runs} end balanced; S an equilibrium of (2): {ev is not None}")


def check_triad():
    def rhs(t, y):
        a, b, c = y
        return [b * c, a * c, a * b]
    sol = solve_ivp(rhs, (0, 40), [1, -1, 2], rtol=1e-11, atol=1e-13)
    a, b, c = sol.y[:, -1]
    print(f"triad from (1,-1,2): t=40 -> ({a:.2e}, {b:.2e}, {c:.6f}); sqrt3 = {np.sqrt(3):.6f}; product {a*b*c:.2e}")
    bad = 0
    for _ in range(500):
        y0 = rng.normal(size=3)
        ev = lambda t, y: np.linalg.norm(y) - 1e6
        ev.terminal = True
        s = solve_ivp(rhs, (0, 1e4), y0, rtol=1e-9, atol=1e-12, events=ev)
        bad += not (np.prod(s.y[:, -1]) > 0)
    print(f"triad from 500 Gaussian starts (unequal absolute values): {bad} fail to reach positive product")


if __name__ == "__main__":
    check_b()
    check_c()
    check_conference6()
    check_bounded9()
    check_triad()
    check_blowup()
    check_e()
    check_d()
