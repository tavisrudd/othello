"""n=9, three cliques of three: attractor of the saturated flow
x'=(1-x^2) offdiag(X^2), but not of the projected flow."""
import numpy as np
rng = np.random.default_rng(9)
n = 9; c = np.arange(n)//3
S = np.where(c[:, None] == c[None], 1., -1.); np.fill_diagonal(S, 0)
m = S*(S@S); print("edge margins", sorted(set(m[~np.eye(n, dtype=bool)].astype(int))))
N = 2000; I = 1-np.eye(n)
E = rng.uniform(-.3, .3, (N, n, n)); E = np.triu(E, 1); E = E+np.swapaxes(E, 1, 2)
def bal(X):
    s = np.sign(X[:, 0, :]); s[:, 0] = 1
    return np.mean(np.all(np.sign(X)*I == s[:, :, None]*s[:, None]*I, axis=(1, 2)))
X = .7*S+E; h = .01
for _ in range(6000):
    G = (1-X*X)*((X@X)*I); M = X+h/2*G; X = X+h*(1-M*M)*((M@M)*I)
print("saturated: stays at jammed state", np.mean(np.max(abs(X-S), axis=(1, 2)) < 1e-3), "balanced", bal(X))
X = .7*S+E; X /= np.linalg.norm(X, axis=(1, 2))[:, None, None]
for _ in range(4000):
    G = (X@X)*I; X = X+.3*G; X /= np.linalg.norm(X, axis=(1, 2))[:, None, None]
print("projected: balanced", bal(X))
# uniform starts in the cube, saturated flow
N = 20000; E = rng.uniform(-1, 1, (N, n, n)); E = np.triu(E, 1); X = E+np.swapaxes(E, 1, 2)
for _ in range(6000):
    G = (1-X*X)*((X@X)*I); M = X+h/2*G; X = X+h*(1-M*M)*((M@M)*I)
done = np.min(abs(X)+np.eye(n), axis=(1, 2)) > .99
print("saturated, uniform starts: at a vertex", done.mean(), "balanced", bal(X), "unbalanced vertices", int(round(N*(done.mean()-bal(X[done])*done.mean()))))
