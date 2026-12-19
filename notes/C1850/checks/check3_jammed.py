"""check3: item 6. Clebsch pattern, inertia, capped linearization, strictly jammed patterns for small n."""
import numpy as np, itertools
rng = np.random.default_rng(6)
off = lambda M: M - np.diag(np.diag(M))
n = 16; A = np.zeros((n, n), int)
for u in range(n):
    for v in range(n):
        if bin(u ^ v).count("1") in (1, 4): A[u, v] = 1
S = np.ones((n, n), int) - np.eye(n, dtype=int) - 2 * A
wA = np.round(np.linalg.eigvalsh(A)).astype(int); wS = np.round(np.linalg.eigvalsh(S)).astype(int)
print("Clebsch: degree", set(A.sum(0)), "A spectrum", dict(zip(*np.unique(wA, return_counts=True))),
      "S spectrum", dict(zip(*np.unique(wS, return_counts=True))))
J = S * (S @ S)
print("S^2 = 2S + 15I:", np.array_equal(S @ S, 2 * S + 15 * np.eye(n, dtype=int)),
      "; S_ij (S^2)_ij off-diagonal values:", set(J[~np.eye(n, dtype=bool)]))
tri = sum(1 for i, j, k in itertools.combinations(range(n), 3) if S[i, j] * S[j, k] * S[i, k] < 0)
print("unbalanced triads:", tri, "of", n * (n - 1) * (n - 2) // 6)
# inertia of q on the tangent space
Z = S / np.linalg.norm(S); lam = np.trace(Z @ Z @ Z); B = []
for i in range(n):
    for j in range(i + 1, n):
        E = np.zeros((n, n)); E[i, j] = E[j, i] = 1 / np.sqrt(2); B.append(E)
N = len(B); ZB = [Z @ b for b in B]
Q = np.array([[2 * np.sum(ZB[i] * B[j]) for j in range(N)] for i in range(N)]) - lam * np.eye(N)
z = np.array([np.sum(Z * b) for b in B]); U = np.linalg.svd(np.eye(N) - np.outer(z, z))[0][:, :N - 1]
ev = np.linalg.eigvalsh(U.T @ Q @ U)
print(f"equilibrium residual {np.abs(off(Z@Z)-lam*Z).max():.1e}; lambda={lam:.6f} (4/sqrt960={4/np.sqrt(960):.6f}); "
      f"inertia (+,0,-) = ({(ev>1e-9).sum()},{(abs(ev)<=1e-9).sum()},{(ev<-1e-9).sum()})  predicted (20,45,54)")
# capped model: Jacobian at S by finite differences, on the upper-triangular coordinates
def capped(x, n):
    X = np.zeros((n, n)); X[np.triu_indices(n, 1)] = x; X = X + X.T
    return ((1 - X * X) * off(X @ X))[np.triu_indices(n, 1)]
x0 = S[np.triu_indices(n, 1)].astype(float); e = 1e-6; Jc = np.zeros((N, N))
for a in range(N):
    d = np.zeros(N); d[a] = e; Jc[:, a] = (capped(x0 + d, n) - capped(x0 - d, n)) / (2 * e)
print(f"capped Jacobian at Clebsch S: off-diagonal max {np.abs(Jc-np.diag(np.diag(Jc))).max():.1e}; diagonal values {set(np.round(np.diag(Jc),4))} (predicted -2*2)")
# a capped trajectory from near S returns to S
x = x0 * (1 - 0.3 * rng.uniform(size=N)) 
for _ in range(4000): x = x + 0.01 * capped(x, n)
print("capped flow from a perturbed start returns to S:", np.allclose(x, x0, atol=1e-6))

# strictly jammed sign patterns, small n: exhaustive up to switching for n <= 8, search for n = 9..12
def strictly_jammed(S):
    n = len(S); M = S * (S @ S); o = ~np.eye(n, dtype=bool)
    unb = any(S[i, j] * S[j, k] * S[i, k] < 0 for i, j, k in itertools.combinations(range(n), 3))
    return unb and (M[o] > 0).all()
for n in range(4, 9):
    iu = [(i, j) for i in range(1, n) for j in range(i + 1, n)]; m = len(iu); found = 0
    # switching class representative: row 1 all +1
    codes = np.arange(2**m, dtype=np.int64); chunk = 1 << 16
    for st in range(0, 2**m, chunk):
        c = codes[st:st + chunk]; Sb = np.ones((len(c), n, n), dtype=np.int8)
        for b, (i, j) in enumerate(iu):
            v = (1 - 2 * ((c >> b) & 1)).astype(np.int8); Sb[:, i, j] = v; Sb[:, j, i] = v
        Sb[:, range(n), range(n)] = 0
        M = Sb * np.matmul(Sb.astype(np.int16), Sb.astype(np.int16))
        ok = (M + np.eye(n, dtype=np.int16)[None] > 0).all(axis=(1, 2))
        ok &= ~(M + 2 * n * np.eye(n, dtype=np.int16)[None] == n - 2 + (2 * n - n + 2) * np.eye(n, dtype=np.int16)[None]).all(axis=(1, 2))
        found += int(ok.sum())
    print(f"n={n}: switching classes with S_ij(S^2)_ij > 0 for all pairs and not balanced: {found}")
def search(n, tries):
    for t in range(tries):
        S = rng.choice([-1, 1], size=(n, n)); S = np.triu(S, 1); S = S + S.T
        while True:
            M = S * (S @ S); np.fill_diagonal(M, 1)
            bad = np.argwhere(M < 0)
            if len(bad) == 0: break
            i, j = bad[rng.integers(len(bad))]; S[i, j] = S[j, i] = -S[i, j]
        if strictly_jammed(S): return t + 1, S
    return None, None
for n in (9, 10, 11, 12):
    t, S9 = search(n, 20000 if n != 10 else 60000)
    print(f"n={n}: strictly jammed pattern found by descent after {t} random starts" if t else f"n={n}: none found in the random-start descent (no proof of absence)")
    if t and n == 9:
        print("   n=9 example, S*(S@S) off-diagonal values:", set((S9 * (S9 @ S9))[~np.eye(9, dtype=bool)]))
