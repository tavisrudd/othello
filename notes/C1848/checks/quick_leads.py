"""Lead 3: Fisher volume of a two-state chain and path overlap.
Lead 5: frequency skewness in finite locked Kuramoto states."""
import math
import numpy as np
from scipy.integrate import dblquad
from scipy.special import gammaln
from scipy.optimize import brentq
G = 0.915965594177219
v, _ = dblquad(lambda a, b: 4/(2-a*a-b*b), 0, 1, 0, 1)
print("Fisher volume", v, "4*Catalan", 4*G)

# Path of T steps from state 0: sufficient statistics (n00,n01,n10,n11).
def lC(a, b): return gammaln(a+1)-gammaln(b+1)-gammaln(a-b+1)
def types(T):
    r = []
    for n01 in range(T//2+2):
        for n10 in (n01, n01-1):
            if n10 < 0: continue
            rem = T-n01-n10
            if rem < 0: continue
            for n00 in range(rem+1):
                n11 = rem-n00
                if n01 == 0 and n11 > 0: continue
                k0 = n10+1; k1 = n01         # number of visits-blocks to 0 and 1
                if k1 == 0: c = 0. if n11 == 0 else -np.inf
                else: c = lC(n00+k0-1, k0-1)+lC(n11+k1-1, k1-1)
                r.append((n00, n01, n10, n11, c))
    return np.array(r)
def logp(S, p, q): return S[:, 4]+S[:, 0]*math.log(1-p)+S[:, 1]*math.log(p)+S[:, 2]*math.log(q)+S[:, 3]*math.log(1-q)
a, b = .2, .8
gx, gw = np.polynomial.legendre.leggauss(60)
def grid(lo, hi): return (hi-lo)/2*gx+(hi+lo)/2, (hi-lo)/2*gw
P, W = grid(a, b)
dens = lambda p, q: 1/((p+q)*math.sqrt((1-p)*(1-q)))
Vbox = sum(W[i]*W[j]*dens(P[i], P[j]) for i in range(60) for j in range(60))
for T in (50, 100, 200, 400):
    S = types(T); tot = np.exp(logp(S, .5, .5)).sum()
    q = np.zeros(len(S)); 
    for i in range(60):
        for j in range(60): q += W[i]*W[j]*dens(P[i], P[j])/Vbox*np.exp(logp(S, P[i], P[j]))
    ov = np.minimum(q, np.exp(logp(S, .5, .5))).sum()
    print("T", T, "norm", round(tot, 10), "overlap at centre", round(ov, 5),
          "Gaussian 2 pi (log T + c)/(V T) with c=1 convention", round(math.pi*2*(math.log(T*Vb/(2*math.pi))+1)/(Vbox*T), 5) if (Vb := Vbox) else "")

# Lead 5: locked states theta_i = arcsin(w_i/(K r)), r = mean cos
def r_of(w, K):
    f = lambda r: np.mean(np.sqrt(1-(w/(K*r))**2))-r
    return brentq(f, .75, 1)
w = np.array([-1, -1, -1, 3.])/4; u = np.array([-3, 1, 1, 1.])/4
for K in (3, 6, 12):
    for z in (w, u):
        r = r_of(z, K); th = np.arcsin(z/(K*r))
        print("K", K, "skew sign", np.sign(np.sum(z**3)), "r", r, "mean phase - psi", th.mean(), "m3/6K^3r^3", np.mean(z**3)/(6*(K*r)**3))
