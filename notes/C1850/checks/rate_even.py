"""Check the rate in the even-power corollary: (T-t)|x|^(2m-1) -> n/((2m-1)((n-1)^(2m)-1))."""
import numpy as np
rng = np.random.default_rng(5)
off = lambda A: A - np.diag(np.diag(A))
for n, m in ((3, 2), (4, 1), (4, 2), (5, 2), (4, 3)):
    A = rng.normal(size=(n, n)); Z = off(A + A.T); Z /= np.linalg.norm(Z)
    h, u, us, lam = .05, 1.0, [1.0], []          # u = |X|^(1-2m), dt = u dtau
    for _ in range(6000):
        def f(Z):
            W = np.linalg.matrix_power(Z, 2*m); l = np.trace(W @ Z); return off(W) - l*Z, l
        a, l0 = f(Z); b, _ = f(Z + h*a); Z = Z + h/2*(a + b); Z /= np.linalg.norm(Z)
        u *= np.exp(-(2*m-1)*h*(l0 + f(Z)[1])/2); us.append(u); lam.append(l0)
    us = np.array(us); k = np.argmax(np.abs(np.array(lam) - f(Z)[1]) < 1e-8)
    left = h*np.sum((us[k:-1] + us[k+1:])/2) + us[-1]/((2*m-1)*f(Z)[1])
    got = left/us[k]*(n*(n-1))**(-(2*m-1)/2)
    print(n, 2*m, f'{got:.6f}', f'{n/((2*m-1)*((n-1)**(2*m)-1)):.6f}')
