"""Cold referee check 2: a strictly jammed sign pattern that is an equilibrium of the
normalized flow (regular two-graph on 16 points from the Clebsch graph).

Run: uv run --no-project --with numpy python cold2_twograph.py
"""
import itertools
import numpy as np

V = list(itertools.product((0, 1), repeat=4))
n = len(V)
A = np.zeros((n, n))
for i, u in enumerate(V):
    for j, v in enumerate(V):
        d = sum(a != b for a, b in zip(u, v))
        if d in (1, 4):
            A[i, j] = 1
S = np.ones((n, n)) - np.eye(n) - 2 * A  # hostile on Clebsch edges, friendly otherwise
w = np.round(np.linalg.eigvalsh(S), 8)
vals, mult = np.unique(w, return_counts=True)
M = S * (S @ S)
offd = M[~np.eye(n, dtype=bool)]
s = S
tri = [s[i, j] * s[j, k] * s[k, i] for i, j, k in itertools.combinations(range(n), 3)]
k = int((w > 0).sum())
print("eigenvalues", dict(zip(vals.tolist(), mult.tolist())))
print("S_ij (S^2)_ij values off the diagonal:", sorted(set(offd.astype(int).tolist())))
print("unbalanced triads:", sum(t < 0 for t in tri), "of", len(tri))
Z = S / np.sqrt(np.trace(S @ S))
F = Z @ Z
F -= np.diag(np.diag(F))
print("equilibrium residual:", np.abs(F - np.trace(Z @ Z @ Z) * Z).max(), "k =", k,
      "unstable, neutral, stable =", ((k - 1) * (k + 2) // 2, (k - 1) * (n - k - 1), (n - k - 1) * (n - k + 2) // 2))
