"""Skewness ascent on centred unit vectors: Moebius form, triad form, MKKS triad
counterexample, four-cluster normal form, exceptional probabilities."""
import math
import numpy as np
from scipy.integrate import solve_ivp
rng = np.random.default_rng(1849)
def std(y): y = y-y.mean(); return y/np.linalg.norm(y)
def F(t, x): return x*x-np.sum(x**3)*x-1/len(x)
def cr(x): return (x[0]-x[1])*(x[2]-x[3])/((x[0]-x[2])*(x[1]-x[3]))
worst = wc = 0
for _ in range(50):
    n = rng.integers(4, 9); x0 = std(rng.normal(size=n))
    X = solve_ivp(F, (0, 3), x0, rtol=1e-11, atol=1e-12).y[:, -1]
    # find s by matching the skewness value along x/(1-s x)
    lo, hi = 0, 1/x0.max()*(1-1e-13)
    for _ in range(200):
        m = (lo+hi)/2
        if np.sum(std(x0/(1-m*x0))**3) < np.sum(X**3): lo = m
        else: hi = m
    worst = max(worst, np.max(abs(std(x0/(1-lo*x0))-X))); wc = max(wc, abs(cr(X)/cr(x0)-1))
print("flow vs x/(1-sx):", worst, " cross-ratio drift:", wc)

# n=3: T = tanh(artanh T0 + sqrt(3/2) t)
x0 = std(rng.normal(size=3)); s = solve_ivp(F, (0, 1.3), x0, rtol=1e-11, atol=1e-12)
T = math.sqrt(6)*np.sum(s.y**3, axis=0)
print("n=3 tanh law:", T[-1]-math.tanh(math.atanh(T[0])+math.sqrt(1.5)*1.3))

# n=4: coordinates turn skewness ascent into the isolated triad a'=bc
H = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])/2
a = rng.normal(size=3); x = H@a
print("n=4 triad identity:", np.max(abs((x*x-np.mean(x*x))-H@np.array([a[1]*a[2], a[0]*a[2], a[0]*a[1]]))))

# triad a'=bc with distinct values but equal moduli
s = solve_ivp(lambda t, a: [a[1]*a[2], a[0]*a[2], a[0]*a[1]], (0, 12), [1, -1, 2], rtol=1e-12, atol=1e-14)
print("triad from (1,-1,2):", s.y[:, -1], "max product", np.max(np.prod(s.y, axis=0)))

# four-cluster normal form x'=-2g yz, y'=-2g xz, z'=-4g xy: (x,y,z/sqrt2) is a triad
x, y, z, g = *rng.normal(size=3), .7
A = np.array([x, y, z/math.sqrt(2)]); V = np.array([-2*g*y*z, -2*g*x*z, -4*g*x*y/math.sqrt(2)])
print("four-cluster form:", V/np.array([A[1]*A[2], A[0]*A[2], A[0]*A[1]]), -2*math.sqrt(2)*g)

# P(no positive eigenvalue) for a rotation-invariant Gaussian start
for n, ex in [(2, (2-math.sqrt(2))/4), (3, (math.pi-2*math.sqrt(2))/(4*math.pi))]:
    G = rng.normal(size=(2000000, n, n)); G = (G+np.swapaxes(G, 1, 2))/2
    print("all ties negative definite n", n, np.mean(np.linalg.eigvalsh(G)[:, -1] < 0), ex)
