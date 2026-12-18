"""C1843 fable check: the constant pi in the binomial total-variation centre
(ordered-reconstruction: best overlap ~ 2 sqrt(log m)/(pi sqrt m)) is the
Fisher-Rao length of the Bernoulli family, and the Jeffreys (arcsine) mixture
Beta-Binomial(m,1/2,1/2) attains the leading constant.
Also Poisson(m*theta), theta in [a,b]: Jeffreys mixture overlap vs
2 sqrt(log m)/(L sqrt m), L = 2(sqrt b - sqrt a).
Refined prediction (same heuristics, no fit): solve phi(x)/sd = q for the window."""
import numpy as np
from scipy import stats, special
def binom_case(m):
    k = np.arange(m + 1)
    logq = (special.gammaln(m + 1) - special.gammaln(k + 1) - special.gammaln(m - k + 1)
            + special.betaln(k + .5, m - k + .5) - special.betaln(.5, .5))
    q = np.exp(logq)
    ps = np.linspace(0.02, 0.5, 49)
    ov = [np.minimum(stats.binom.pmf(k, m, p), q).sum() for p in ps]
    i = int(np.argmin(ov))
    lead = 2 * np.sqrt(np.log(m)) / (np.pi * np.sqrt(m))
    x = np.sqrt(np.log(np.pi * m / 2))           # window half-width in sd units
    refined = (2 * x / (np.pi * np.sqrt(m))) + 2 * stats.norm.sf(x)
    return m, ps[i], ov[i], ov[i] / lead, ov[i] / refined
print("binomial: m, argmin p, min overlap, /leading, /refined")
for m in (10**3, 10**4, 10**5, 10**6):
    print("  %d %.2f %.5g %.4f %.4f" % binom_case(m))
def pois_case(m, a=0.5, b=2.0):
    L = 2 * (np.sqrt(b) - np.sqrt(a))
    kmax = int(m * b + 12 * np.sqrt(m * b)); k = np.arange(kmax + 1)
    th = np.linspace(a, b, 20001); wts = 1 / np.sqrt(th); wts /= wts.sum()
    q = np.zeros(kmax + 1)
    for t, wt in zip(th, wts): q += wt * stats.poisson.pmf(k, m * t)
    ts = np.linspace(a + 0.15, b - 0.15, 13)
    ov = min(np.minimum(stats.poisson.pmf(k, m * t), q).sum() for t in ts)
    x = np.sqrt(np.log(L * L * m / (2 * np.pi)))
    refined = 2 * x / (L * np.sqrt(m)) + 2 * stats.norm.sf(x)
    return m, ov, ov / (2 * np.sqrt(np.log(m)) / (L * np.sqrt(m))), ov / refined
print("poisson [0.5,2]: m, interior min overlap, /leading, /refined")
for m in (10**3, 10**4): print("  %d %.5g %.4f %.4f" % pois_case(m))
