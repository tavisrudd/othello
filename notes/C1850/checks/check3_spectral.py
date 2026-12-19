"""check3: items 1-3. Second variation, skewness, even powers, entropy, cube."""
import numpy as np, itertools
from scipy.integrate import solve_ivp
rng = np.random.default_rng(3)
off = lambda M: M - np.diag(np.diag(M))
nrm = lambda M: np.linalg.norm(M)  # Frobenius; equals sqrt(tr M^2) for symmetric M
def Zs(s):
    s = np.asarray(s, float); n = len(s)
    return (np.outer(s, s) - np.eye(n)) / np.sqrt(n * (n - 1))
def randV(n):
    M = rng.standard_normal((n, n)); return off(M + M.T)
def basisV(n):
    B = []
    for i in range(n):
        for j in range(i + 1, n):
            E = np.zeros((n, n)); E[i, j] = E[j, i] = 1 / np.sqrt(2); B.append(E)
    return B

# --- item 1: q(H) = (a-b)(|A|^2-|B|^2) = second derivative of (1/3)tr Z^3 along a great circle
def conference6():
    S = -np.ones((6, 6)); np.fill_diagonal(S, 0)
    for i in range(5):
        S[i, (i + 1) % 5] = S[(i + 1) % 5, i] = 1
    return S
def clebsch():
    n = 16; A = np.zeros((n, n))
    for u in range(n):
        for v in range(n):
            if bin(u ^ v).count("1") in (1, 4): A[u, v] = 1
    return np.ones((n, n)) - np.eye(n) - 2 * A
for name, S in [("conf6", conference6()), ("clebsch", clebsch()), ("Zs5", Zs([1, 1, -1, 1, -1]))]:
    Z = S / nrm(S); n = len(Z); w, U = np.linalg.eigh(Z)
    al, be = w.max(), w.min(); assert np.allclose(np.sort(np.unique(np.round(w, 9))), [be, al])
    P = U[:, w > 0] @ U[:, w > 0].T; Q = np.eye(n) - P; lam = np.trace(Z @ Z @ Z)
    worst = 0
    for _ in range(20):
        H = randV(n); H -= np.trace(Z @ H) * Z; H /= nrm(H)
        A, B = P @ H @ P, Q @ H @ Q
        q = 2 * np.trace(Z @ H @ H) - lam
        form = (al - be) * (np.sum(A * A) - np.sum(B * B))
        f = lambda e: np.trace(np.linalg.matrix_power(np.cos(e) * Z + np.sin(e) * H, 3)) / 3
        e = 1e-3; fd = (f(e) - 2 * f(0) + f(-e)) / e**2
        worst = max(worst, abs(q - form), abs(fd - q), abs(np.trace(A)), abs(np.trace(B)))
    print(f"item1 {name}: max |q-form|,|fd-q|,|trA|,|trB| = {worst:.2e}")

# --- item 2: skewness and its maximum
for n in (3, 4, 7):
    Z = randV(n); Z /= nrm(Z); w = np.linalg.eigvalsh(Z)
    sk = np.mean((w - w.mean())**3) / np.mean((w - w.mean())**2)**1.5
    best = max((n - 2 * k) / np.sqrt(n * k * (n - k)) for k in range(1, n))
    samp = max(np.trace(np.linalg.matrix_power(x / nrm(x), 3)) for x in (randV(n) for _ in range(20000)))
    print(f"item2 n={n}: |skew-sqrt(n)lam|={abs(sk-np.sqrt(n)*np.trace(Z@Z@Z)):.1e} "
          f"lam(Zs)={(n-2)/np.sqrt(n*(n-1)):.4f} max two-valued={best:.4f} sampled max={samp:.4f}")

# --- item 3a: even powers, X' = off(X^{2m}) -> blow-up, balanced direction
def is_balanced_dir(Z, tol=1e-3):
    n = len(Z); s = np.sign(Z[0] + np.eye(n)[0]); return nrm(Z / nrm(Z) - Zs(s)) < tol
for m in (2, 3):
    for n in (4, 6):
        ok = 0; trials = 30
        for _ in range(trials):
            Z0 = randV(n); Z0 /= nrm(Z0)
            def rhs(tau, y):
                Z = y[:-2].reshape(n, n); r = y[-2]
                G = off(np.linalg.matrix_power(Z, 2 * m)); lam = np.trace(Z @ G)
                return np.concatenate([(G - lam * Z).ravel(), [lam * r, r**(1 - 2 * m)]])
            # tau-time; last component accumulates t
            sol = solve_ivp(rhs, [0, 4000], np.concatenate([Z0.ravel(), [1.0, 0.0]]), rtol=1e-9, atol=1e-12)
            Z = sol.y[:-2, -1].reshape(n, n)
            t1, t2 = sol.y[-1, -1], sol.y[-1, len(sol.t) * 9 // 10]
            ok += is_balanced_dir(Z) and abs(t1 - t2) < 1e-6 * max(1, t1)
        print(f"item3 even m={m} n={n}: balanced limit with finite T in {ok}/{trials}")

# --- item 3b: entropy
def twoval(n, k):
    return np.sqrt((n - k) / (n * k)), -np.sqrt(k / (n * (n - k)))
for n in (4, 6, 9):
    for r in (0.3, 1.0):
        vals = [k * np.log(1 + r * twoval(n, k)[0]) + (n - k) * np.log(1 + r * twoval(n, k)[1]) for k in range(1, n)]
        samp = max(np.linalg.slogdet(np.eye(n) + r * x / nrm(x))[1] for x in (randV(n) for _ in range(20000)))
        print(f"item3 entropy n={n} r={r}: logdet two-valued k=1..: argmax k={1+int(np.argmax(vals))} "
              f"val={max(vals):.5f} sampled max={samp:.5f}")
# beyond r=1 (not claimed in the text): two-valued spectra with I+rZ>0
for n in (4, 6):
    for r in (1.5, 0.9 * np.sqrt(n * (n - 1))):
        vals = {k: k * np.log(1 + r * twoval(n, k)[0]) + (n - k) * np.log(1 + r * twoval(n, k)[1])
                for k in range(1, n) if 1 + r * twoval(n, k)[1] > 0}
        print(f"item3 entropy beyond n={n} r={r:.2f}: feasible k={list(vals)} argmax k={max(vals, key=vals.get)}")
n, r = 5, 1.0; ok = 0
for _ in range(30):
    Z0 = randV(n); Z0 /= nrm(Z0)
    def rhs(tau, y):
        Z = y.reshape(n, n); G = off(r * np.linalg.inv(np.eye(n) + r * Z))
        # lambda = n - tr C^{-1} < 0 here, so |Z| = 1 repels numerically; divide by the exact norm
        return (G - np.trace(Z @ G) / np.trace(Z @ Z) * Z).ravel()
    # convergence is slow (small rates at r = 1): long horizon, stiff solver
    Z = solve_ivp(rhs, [0, 30000], Z0.ravel(), rtol=1e-10, atol=1e-13, method='LSODA').y[:, -1].reshape(n, n)
    Z /= nrm(Z)
    ok += is_balanced_dir(Z)
print(f"item3 entropy ascent n=5 r=1: balanced limit in {ok}/30")
Z = randV(6); Z /= nrm(Z)
for r in (0.1, 0.05):
    err = np.linalg.slogdet(np.eye(6) + r * Z)[1] - (-r**2 / 2 + r**3 / 3 * np.trace(Z @ Z @ Z))
    print(f"item3 expansion r={r}: remainder/r^4 = {err/r**4:.4f}  (-tr Z^4/4 = {-np.trace(np.linalg.matrix_power(Z,4))/4:.4f})")
# domain: least eigenvalue on S
print("item3 domain: min eig bound -sqrt((n-1)/n), n=3:", -np.sqrt(2 / 3))

# --- item 3c: cube
for n in (3, 4, 5, 8):
    Z = -Zs(np.ones(n)); w = np.linalg.eigvalsh(Z); lam = np.trace(np.linalg.matrix_power(Z, 4))
    B = basisV(n); N = len(B)
    def dphi(H, e=1e-5):
        return (np.linalg.matrix_power(Z + e * H, 3) - np.linalg.matrix_power(Z - e * H, 3)) / (2 * e)
    Qm = np.array([[np.trace(Bi @ dphi(Bj)) - lam * (i == j) for j, Bj in enumerate(B)] for i, Bi in enumerate(B)])
    z = np.array([np.trace(Z @ Bi) for Bi in B]); Pr = np.eye(N) - np.outer(z, z)
    ev = np.sort(np.linalg.eigvalsh(Pr @ Qm @ Pr))
    ev = np.delete(ev, np.argmin(abs(ev)))  # drop the normal direction
    b = 1 / np.sqrt(n * (n - 1))
    print(f"item3 cube n={n}: Hessian eig range at -Zs [{ev.min():.4f},{ev.max():.4f}], predicted -n(n-3)b^2={-n*(n-3)*b*b:.4f}")
n = 5; ok = 0
for _ in range(20):
    Z0 = -Zs(np.ones(n)) + 0.05 * randV(n) / np.sqrt(n * n); Z0 /= nrm(Z0)
    def rhs(tau, y):
        Z = y.reshape(n, n); G = off(Z @ Z @ Z); return (G - np.trace(Z @ G) * Z).ravel()
    Z = solve_ivp(rhs, [0, 400], Z0.ravel(), rtol=1e-9, atol=1e-12).y[:, -1].reshape(n, n)
    ok += nrm(Z + Zs(np.ones(n))) < 1e-4
print(f"item3 cube n=5: starts near -Zs returning to -Zs: {ok}/20")
# higher odd powers: sign of phi[a,b]-phi'(b) at Zs
for mm in (1, 2, 3):
    row = []
    for n in (3, 4, 5):
        x = n - 1; row.append(((x**(2 * mm + 1) + 1) / (x + 1)) - (2 * mm + 1))
    print(f"item3 odd power {2*mm+1}: (phi[a,b]-phi'(b))/b^(2m) for n=3,4,5 = {row}")
