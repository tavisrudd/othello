"""Check (T-t)|x_ij| -> 1/(n-2) and the tied four-person limit in floating point."""
import numpy as np
rng = np.random.default_rng(3)
off = lambda A: A - np.diag(np.diag(A))
for n in (3, 4, 5, 6, 8):
    worst = 0
    for _ in range(20):
        A = rng.normal(size=(n, n)); Z = off(A + A.T); Z /= np.linalg.norm(Z)
        u, t, h = 1.0, 0.0, .01            # u = 1/|X|, t = time
        us, ts, lam = [u], [t], []
        f = lambda Z, u: ((lambda W: (off(W) - np.trace(W @ Z) * Z, -np.trace(W @ Z) * u, u))(Z @ Z))
        for _ in range(9000):
            lam.append(np.trace(Z @ Z @ Z))
            a = f(Z, u); b = f(Z + h/2*a[0], u + h/2*a[1]); c = f(Z + h/2*b[0], u + h/2*b[1]); d = f(Z + h*c[0], u + h*c[1])
            Z = Z + h/6*(a[0] + 2*b[0] + 2*c[0] + d[0]); u += h/6*(a[1] + 2*b[1] + 2*c[1] + d[1]); t += h/6*(a[2] + 2*b[2] + 2*c[2] + d[2])
            Z /= np.linalg.norm(Z); us.append(u); ts.append(t)
        # Sum the time left backwards from the end. Subtracting two values of t loses every digit.
        k = np.argmax(np.abs(np.array(lam) - (n-2)/np.sqrt(n*(n-1))) < 1e-5)  # the direction has settled
        assert k > 0
        u_ = np.array(us[k:]); left = np.sum((u_[1:] + u_[:-1]) / 2) * h + u_[-1] / np.trace(Z @ Z @ Z)
        r = left / us[k] / np.sqrt(n*(n-1))
        worst = max(worst, abs(r*(n-2) - 1))
    print(n, 'largest error in (n-2)(T-t)|x|:', f'{worst:.1e}')
