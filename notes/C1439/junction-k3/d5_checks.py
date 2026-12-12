"""Independent double-precision checks of the recurrence used in d5_quad.py.
 (a) p_5 (density of f=sum y^3 on S^3) from the recurrence: total mass and second moment
     (exact: E f^2 = Var(sqrt b1)/5 = [6(n-2)/((n+1)(n+3))]/5 = 0.075 at n=5).
 (b) one more recurrence step reproduces the released six-sample value d_6 = P^{1/4}/sqrt(640).
 (c) Monte Carlo window estimate of d_5 = f_G(0) directly from simulated normal samples.
Replay: taskset -c 0-2,4-14,16-23 uv run --with numpy --with scipy --with mpmath python d5_checks.py
"""
import numpy as np
from scipy.special import ellipkm1

S3 = 1 / np.sqrt(3.0)


def p4(v):
    v = np.abs(np.asarray(v, dtype=float))
    out = np.zeros_like(v)
    ok = (v < S3) & (v > 0)
    c = 4 * v[ok] ** 2 / 9
    th = np.arccos(np.clip(1 - 27 * c / 2, -1, 1)) / 3
    # smallest root t1 of t(1-t)^2=c:  s=1-t largest root of s^3-s^2+c
    t1 = 1 - (1 / 3 + 2 / 3 * np.cos(th))
    t1 = np.where(c < 1e-6, c * (1 + 2 * c), t1)
    for _ in range(3):  # Newton polish
        t1 = t1 - (t1 * (1 - t1) ** 2 - c) / np.maximum((1 - t1) * (1 - 3 * t1), 1e-300)
    t1 = np.clip(t1, 0, 1 / 3)
    r = np.sqrt(t1 * (4 - 3 * t1))
    t2, t3 = (2 - t1 - r) / 2, (2 - t1 + r) / 2
    kp2 = np.clip(t1 * r / ((t3 - t1) * t2), 1e-300, 1)
    out[ok] = 2 / (3 * np.pi) * ellipkm1(kp2) / np.sqrt((t3 - t1) * t2)
    return out


def step(pprev, n, v, N=200001, tmax=40.0):
    """p_n(v) = c_n int cos^{n-6} a  p_{n-1}(v sec^3 a + h(tan a)) da, midpoint rule in a."""
    from math import gamma, sqrt, pi
    a_, b_ = 1 / sqrt(n * (n - 1)), (n - 2) / sqrt(n * (n - 1))
    cn = gamma((n - 1) / 2) / (sqrt(pi) * gamma((n - 2) / 2))
    al = (np.arange(N) + 0.5) / N * np.pi - np.pi / 2
    tau = np.tan(al)
    arg = v / np.cos(al) ** 3 + 3 * a_ * tau - b_ * tau ** 3
    return cn * np.sum(np.cos(al) ** (n - 6) * pprev(arg)) * np.pi / N


def main():
    # (a)
    vmax = 0.9  # f on S^3 is bounded by max sum y^3 = (4^3-4)/20^{1.5}... support checked below
    vs = (np.arange(4000) + 0.5) / 4000 * vmax
    p5 = np.array([step(p4, 5, v) for v in vs])
    print("p5(0) midpoint       = %.7f   (mp value 1.3553147813)" % step(p4, 5, 0.0, N=2000001))
    print("mass of p5           = %.6f" % (2 * p5.sum() * vmax / 4000))
    print("E f^2 (exact 0.075)  = %.6f" % (2 * (p5 * vs ** 2).sum() * vmax / 4000))
    print("p5 beyond v=0.68     = %.2e" % p5[vs > 0.68].sum())
    # (b)
    p5i = lambda x: np.interp(np.abs(x), vs, p5, right=0.0)
    p60 = step(p5i, 6, 0.0, N=400001)
    print("d_6 via recurrence   = %.5f   (released value 0.68910...)" % (p60 / np.sqrt(6)))
    # (c)
    rng = np.random.default_rng(20261211)
    tot, c1, c2 = 0, 0, 0
    for _ in range(400):
        x = rng.standard_normal((1_000_000, 5))
        x -= x.mean(axis=1, keepdims=True)
        g = (x ** 3).mean(axis=1) / (x ** 2).mean(axis=1) ** 1.5
        tot += len(g); c1 += np.count_nonzero(np.abs(g) < 0.02); c2 += np.count_nonzero(np.abs(g) < 0.05)
    for h, c in ((0.02, c1), (0.05, c2)):
        est = c / tot / (2 * h)
        print("MC d_5 window %.2f   = %.5f +- %.5f  (N=%d)" % (h, est, est / np.sqrt(c), tot))


main()
