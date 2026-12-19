"""check3: item 5. Four individuals: (p,q) splitting, T(p) integral, outcome rule, ties."""
import numpy as np, itertools
from scipy.integrate import quad, solve_ivp
rng = np.random.default_rng(5)
off = lambda M: M - np.diag(np.diag(M))
IDX = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
def mat(x12, x13, x14, x23, x24, x34):
    X = np.zeros((4, 4))
    for (i, j), v in zip(IDX, (x12, x13, x14, x23, x24, x34)): X[i, j] = X[j, i] = v
    return X
def pq(X):
    p = np.array([X[0, 1] + X[2, 3], X[0, 2] + X[1, 3], X[0, 3] + X[1, 2]])
    q = np.array([X[2, 3] - X[0, 1], X[1, 3] - X[0, 2], X[1, 2] - X[0, 3]])
    return p, q
def from_pq(p, q):
    return mat((p[0] - q[0]) / 2, (p[1] - q[1]) / 2, (p[2] - q[2]) / 2, (p[2] + q[2]) / 2, (p[1] + q[1]) / 2, (p[0] + q[0]) / 2)
tri = lambda p: np.array([p[1] * p[2], p[2] * p[0], p[0] * p[1]])
err = 0
for _ in range(1000):
    X = mat(*rng.standard_normal(6)); p, q = pq(X); dp, dq = pq(off(X @ X))
    err = max(err, np.abs(dp - tri(p)).max(), np.abs(dq - tri(q)).max(), np.abs(from_pq(p, q) - X).max())
print(f"(p,q) splitting: max error over 1000 random X = {err:.1e}")
# switching individual k exchanges p and q up to an even number of sign changes
for k in range(4):
    X = mat(*rng.standard_normal(6)); E = np.eye(4); E[k, k] = -1; p, q = pq(X); p2, q2 = pq(E @ X @ E)
    print(f"switch {k+1}: p'/q = {np.round(p2/q,6)}, q'/p = {np.round(q2/p,6)}")

def T(p):
    p = np.asarray(p, float); o = np.argsort(np.abs(p)); w0 = np.sign(p[o[1]] * p[o[2]]) * p[o[0]]
    a, b = p[o[1]]**2 - p[o[0]]**2, p[o[2]]**2 - p[o[0]]**2
    if p[o[1]] == 0 or (a == 0 and w0 <= 0): return np.inf
    f = lambda w: 1 / np.sqrt((w * w + a) * (w * w + b)); c = max(1.0, 2 * abs(w0))
    return quad(f, w0, c, limit=200)[0] + quad(f, c, np.inf, limit=200)[0]
def blowup(p):
    ev = lambda t, y: np.abs(y).max() - 1e7; ev.terminal = True
    s = solve_ivp(lambda t, y: tri(y), [0, 1e4], p, rtol=1e-11, atol=1e-13, events=ev)
    return s.t[-1] + 1 / np.abs(s.y[:, -1]).min() if s.status == 1 else np.inf
err = 0
for _ in range(200):
    p = rng.standard_normal(3); err = max(err, abs(T(p) - blowup(p)) / T(p))
print(f"T(p) integral vs integrated blow-up time, 200 random triads: max relative error {err:.1e}")
print(f"scaling T(cp) = T(p)/c: {T(3*p)*3/T(p):.9f}; sign change of two entries: {T(p*[1,-1,-1])/T(p):.9f}")

def rule3(v):
    o = np.argsort(np.abs(v)); s = np.sign(v).copy(); s[o[0]] = s[o[1]] * s[o[2]]; return s
def predict(X):
    p, q = pq(X)
    if T(p) < T(q): return np.sign(from_pq(rule3(p), np.zeros(3)))
    return np.sign(from_pq(np.zeros(3), rule3(q)))
def simulate(X):
    Z0 = X / np.linalg.norm(X)
    f = lambda t, y: (lambda Z: (off(Z @ Z) - np.trace(Z @ Z @ Z) * Z).ravel())(y.reshape(4, 4))
    return solve_ivp(f, [0, 400], Z0.ravel(), rtol=1e-10, atol=1e-12).y[:, -1].reshape(4, 4)
agree = 0; kinds = {}; trials = 2000
for _ in range(trials):
    X = mat(*rng.uniform(-1, 1, 6)); Z = simulate(X); S = predict(X)
    bal = np.abs(np.abs(Z[np.triu_indices(4, 1)]) - 1 / np.sqrt(12)).max() < 1e-5
    agree += bal and np.array_equal(np.sign(np.round(Z, 6)), S)
    neg = int((S[np.triu_indices(4, 1)] < 0).sum()); kinds[neg] = kinds.get(neg, 0) + 1
print(f"outcome rule vs simulation: {agree}/{trials} agree; hostile-tie counts (0 friendly, 4 two-two, 3 one-three): {dict(sorted(kinds.items()))}")

# tie T(p) = T(q) < infinity: three entries of the direction vanish
p = rng.standard_normal(3); q = rng.standard_normal(3); q *= T(q) / T(p)
X = from_pq(p, q); Z = simulate(X)
print(f"tie T(p)=T(q): |T(p)-T(q)|={abs(T(p)-T(q)):.1e}; direction at tau=400 times 2 (saddle approached, then left by rounding): shown at tau=12")
f = lambda t, y: (lambda Z: (off(Z @ Z) - np.trace(Z @ Z @ Z) * Z).ravel())(y.reshape(4, 4))
Z = solve_ivp(f, [0, 12], (X / np.linalg.norm(X)).ravel(), rtol=1e-12, atol=1e-14).y[:, -1].reshape(4, 4)
print("   entries (12,13,14,23,24,34):", np.round(Z[np.triu_indices(4, 1)], 4))
# both infinite: p and q on triad separatrices
p = np.array([1.3, 0.4, -0.4]); q = np.array([-0.7, -0.7, -0.7]); X = from_pq(p, q)
s = solve_ivp(lambda t, y: off(y.reshape(4, 4) @ y.reshape(4, 4)).ravel(), [0, 2000], X.ravel(), rtol=1e-11, atol=1e-14)
print("both infinite: X(2000) entries:", np.round(s.y[:, -1].reshape(4, 4)[np.triu_indices(4, 1)], 4), " T:", T(p), T(q))
