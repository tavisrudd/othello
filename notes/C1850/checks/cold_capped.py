"""Cold-referee check: how often the capped model at n = 9 ends unbalanced from uniform starts.

Replay: uv run --no-project --with numpy python -u cold_capped.py
"""
import itertools
import numpy as np

rng = np.random.default_rng(185009)
n = 9
iu = np.triu_indices(n, 1)
tri = np.array(list(itertools.combinations(range(n), 3)))


def capped(X):
    W = X @ X
    i = np.arange(n)
    W[:, i, i] = 0
    return (1 - X * X) * W


def run(X, steps=2000, dt=0.02):
    for _ in range(steps):
        a = capped(X); b = capped(X + dt / 2 * a); c = capped(X + dt / 2 * b); d = capped(X + dt * c)
        X = X + dt / 6 * (a + 2 * b + 2 * c + d)
    return X


def unbalanced_triads(X):
    S = np.sign(X)
    p = S[:, tri[:, 0], tri[:, 1]] * S[:, tri[:, 1], tri[:, 2]] * S[:, tri[:, 0], tri[:, 2]]
    return (p < 0).sum(1)


tot = 0; hist = {}
for _ in range(8):
    B = 5000
    U = np.triu(rng.uniform(-1, 1, (B, n, n)), 1)
    X = run(U + np.swapaxes(U, 1, 2))
    conv = (abs(abs(X[:, iu[0], iu[1]]) - 1) < 1e-3).all(1)
    u = unbalanced_triads(X)
    tot += B
    for v in u[conv & (u > 0)]:
        hist[int(v)] = hist.get(int(v), 0) + 1
    print(f"starts so far {tot}: not converged {int((~conv).sum())}, unbalanced limits by number of unbalanced triads {hist}", flush=True)
print("three hostile cliques of three have 27 unbalanced triads; switching preserves that number")

# the basin of the three-clique pattern is entered from a visible neighbourhood
g = np.repeat(np.arange(3), 3)
S = np.where(g[:, None] == g[None, :], 1.0, -1.0); np.fill_diagonal(S, 0)
for scale, noise in ((0.5, 0.2), (0.3, 0.2), (0.2, 0.2)):
    U = np.triu(rng.uniform(-noise, noise, (2000, n, n)), 1)
    X = run(scale * S[None] + U + np.swapaxes(U, 1, 2))
    hit = (np.sign(X[:, iu[0], iu[1]]) == S[iu]).all(1)
    print(f"start {scale}*S + uniform noise of size {noise}: {int(hit.sum())} of 2000 end at the three-clique pattern")
