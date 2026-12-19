"""Cold referee check 2: strictly jammed states and the capped model.

Run: uv run --no-project --with numpy --with scipy python cold2_capped.py
"""
import itertools
import numpy as np
from scipy.integrate import solve_ivp


def clique_pattern(sizes):
    n = sum(sizes)
    lab = np.repeat(np.arange(len(sizes)), sizes)
    S = np.where(lab[:, None] == lab[None, :], 1.0, -1.0)
    np.fill_diagonal(S, 0)
    return S


def numbers(S):
    """S_ij (S^2)_ij off the diagonal: balanced minus unbalanced triads through ij."""
    M = S * (S @ S)
    n = S.shape[0]
    return M[~np.eye(n, dtype=bool)]


S9 = clique_pattern([3, 3, 3])
print("n=9, cliques 3+3+3: distinct numbers", sorted(set(numbers(S9).astype(int))))

# three cliques: strictly jammed iff a+b-2 > c for each ordering
print("three near-equal cliques strictly jammed (formula and direct):")
fails = []
for n in range(6, 61):
    a = n // 3
    sizes = [a, (n - a) // 2, n - a - (n - a) // 2]
    direct = numbers(clique_pattern(sizes)).min() > 0
    any3 = any(numbers(clique_pattern([x, y, n - x - y])).min() > 0
               for x in range(1, n) for y in range(x, n) if n - x - y >= y)
    if not direct:
        fails.append((n, any3))
print("  n in 6..60 where near-equal split fails, with (any three-clique split works):", fails)

# exhaustive search for strictly jammed patterns, n <= 8, modulo switching
# (switch so that individual 1 is friendly with everyone)
for n in range(3, 9):
    free = list(itertools.combinations(range(1, n), 2))
    m = len(free)
    total = 1 << m
    found = 0
    chunk = 1 << 16
    iu = np.array([p[0] for p in free])
    ju = np.array([p[1] for p in free])
    for start in range(0, total, chunk):
        codes = np.arange(start, min(start + chunk, total), dtype=np.int64)
        bits = ((codes[:, None] >> np.arange(m)) & 1) * 2.0 - 1.0
        S = np.zeros((len(codes), n, n), dtype=np.float32)
        S[:, 0, 1:] = 1
        S[:, 1:, 0] = 1
        S[:, iu, ju] = bits
        S[:, ju, iu] = bits
        M = S * np.matmul(S, S)
        offd = M[:, ~np.eye(n, dtype=bool)]
        strict = offd.min(axis=1) > 0
        balanced = bits.min(axis=1) > 0 if m else np.array([True])
        # after switching, balanced patterns are exactly those with two cliques;
        # detect balance by all triads positive
        if strict.any():
            for idx in np.nonzero(strict)[0]:
                s = S[idx]
                tri_ok = all(s[i, j] * s[j, k] * s[k, i] > 0 for i, j, k in itertools.combinations(range(n), 3))
                found += not tri_ok
    print(f"n={n}: unbalanced strictly jammed switching classes found = {found} (of {total} classes)")


def capped_rhs(n):
    def rhs(_, z):
        X = z.reshape(n, n)
        F = X @ X
        np.fill_diagonal(F, 0)
        return ((1 - X * X) * F).ravel()
    return rhs


rng = np.random.default_rng(3)
n = 9
ret = 0
for eps in (0.05, 0.2, 0.4):
    hit = 0
    for _ in range(40):
        E = rng.uniform(0, eps, (n, n))
        E = np.triu(E, 1)
        E = E + E.T
        X0 = S9 * (1 - E)
        sol = solve_ivp(capped_rhs(n), (0, 60.0), X0.ravel(), rtol=1e-8, atol=1e-10)
        hit += np.allclose(sol.y[:, -1].reshape(n, n), S9, atol=1e-5)
    print(f"capped n=9: starts within {eps} of the three-clique corner returning to it: {hit}/40")

# uniform starts in the cube: how often is the outcome not balanced?
tally = {"balanced": 0, "three-clique type / other sign pattern": 0, "not at a corner": 0}
trials = 1500
for _ in range(trials):
    X0 = np.triu(rng.uniform(-1, 1, (n, n)), 1)
    X0 = X0 + X0.T
    sol = solve_ivp(capped_rhs(n), (0, 80.0), X0.ravel(), rtol=1e-7, atol=1e-9)
    X = sol.y[:, -1].reshape(n, n)
    offm = ~np.eye(n, dtype=bool)
    if not np.allclose(np.abs(X[offm]), 1, atol=1e-3):
        tally["not at a corner"] += 1
        continue
    s = np.sign(X)
    bal = all(s[i, j] * s[j, k] * s[k, i] > 0 for i, j, k in itertools.combinations(range(n), 3))
    tally["balanced" if bal else "three-clique type / other sign pattern"] += 1
print(f"capped n=9 uniform starts, {trials} trials:", tally)
