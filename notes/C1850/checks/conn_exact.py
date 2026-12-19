"""Exact structures of X' = off(X^2): the n=4 splitting into two triads, the
rank-one family and its blow-up time, signatures of disconnected equilibria,
the bystander passes, blow-up exponents.  Replay:
uv run --no-project --with numpy --with scipy python conn_exact.py"""
import itertools, math
import numpy as np
from scipy.integrate import solve_ivp, quad
from conn_common import *
rng = np.random.default_rng(1850)

print("== A. n=4: two independent triads ==")
def pq(X):
    a, a2, b, b2, c, c2 = X[0,1], X[2,3], X[0,2], X[1,3], X[0,3], X[1,2]
    return np.array([a+a2, b+b2, c+c2]), -np.array([a-a2, b-b2, c-c2])
def triad(p): return np.array([p[1]*p[2], p[0]*p[2], p[0]*p[1]])
err = 0
for _ in range(200):
    X = sym_start(4, rng); F = off(X@X); h = 1e-6
    p, q = pq(X); dp, dq = pq(F)       # pq is linear, so this is d/dt of (p,q)
    err = max(err, np.abs(dp-triad(p)).max(), np.abs(dq-triad(q)).max())
print("max |d(p,q)/dt - triad field| over 200 random X:", err)

def triad_T(p):
    """Blow-up time of p1'=p2p3 etc: explicit elliptic integral."""
    o = np.argsort(-np.abs(p)); p1, p2, p3 = p[o]
    A, B = p1*p1-p3*p3, p2*p2-p3*p3
    sg = np.sign(p1*p2)
    val, _ = quad(lambda w: 1/math.sqrt((w*w+A)*(w*w+B)), sg*p3, np.inf)
    s = np.sign(p).copy(); s[o[2]] = sg       # weakest takes the product sign
    return val, s
def predict4(X):
    p, q = pq(X); Tp, sp = triad_T(p); Tq, sq = triad_T(q)
    # limit direction: winner triad at (s1,s2,s3)/(T-t), loser finite
    if Tp < Tq: a = a2 = sp[0]; b = b2 = sp[1]; c = c2 = sp[2]
    else: a, b, c = -sq; a2, b2, c2 = sq
    S = np.array([[0,a,b,c],[a,0,c2,b2],[b,c2,0,a2],[c,b2,a2,0]])
    return min(Tp, Tq), S
agree = 0; terr = 0; N = 400; even = 0
for _ in range(N):
    X = sym_start(4, rng); T, S = predict4(X)
    sol = solve_ivp(lambda t, x: off(x.reshape(4,4)@x.reshape(4,4)).ravel(), [0, T*(1-1e-6)],
                    X.ravel(), rtol=1e-11, atol=1e-13)
    Xe = sol.y[:, -1].reshape(4, 4)
    agree += np.array_equal(np.sign(Xe), S)
    terr = max(terr, abs(np.linalg.norm(Xe)*(T-sol.t[-1])*2/math.sqrt(12)-1))
    even += S[0,1]*S[2,3] > 0
print(f"n=4 rule (first triad to blow up + two strongest keep sign): {agree}/{N} sign patterns right;"
      f" max rel error of |X|(T-t)(n-2)/sqrt(n(n-1)) at t=T(1-1e-6): {terr:.2e}")
print(f"   even splits (4+0 or 2+2) in {even}/{N}; equal-basin law says 1/2")

print("== B. rank-one family x_ij = y_i y_j ==")
for n in (3, 4, 5, 8):
    y = rng.normal(size=n); u0 = y*y; X0 = off(np.outer(y, y))
    T, _ = quad(lambda g: 1/math.sqrt(np.prod(1+2*g*u0)), 0, np.inf)
    # check closed form at a chosen g
    g = 0.7/np.max(u0)
    t, _ = quad(lambda s: 1/math.sqrt(np.prod(1+2*s*u0)), 0, g)
    sol = solve_ivp(lambda t, x: off(x.reshape(n,n)@x.reshape(n,n)).ravel(), [0, t], X0.ravel(), rtol=1e-12, atol=1e-14)
    Xt = sol.y[:, -1].reshape(n, n)
    fac = np.sqrt(1+2*g*u0); Pall = np.prod(fac)
    pred = X0*Pall/np.outer(fac, fac)
    # blow-up check: integrate to 0.999 T and compare the norm with the asymptote
    sol2 = solve_ivp(lambda t, x: off(x.reshape(n,n)@x.reshape(n,n)).ravel(), [0, T*0.9999], X0.ravel(), rtol=1e-12, atol=1e-14)
    r = np.linalg.norm(sol2.y[:, -1]); asym = math.sqrt(n*(n-1))/((n-2)*T*1e-4)
    print(f"n={n}: closed form error {np.abs(Xt-pred).max():.1e}; T={T:.6f}; |X|(0.9999T)/asymptote={r/asym:.4f}")

print("== C. signatures of disconnected equilibria: formula vs direct ==")
def block(n, k):
    """unit-norm connected equilibrium block, its alpha, and lambda"""
    if n == 1: return np.zeros((1, 1)), 0.0, None
    P = tight_frame(n, k, rng); Z = unit(off(P))
    return Z, math.sqrt((n-k)/(n*k)), (n-2*k)/math.sqrt(n*k*(n-k))
def assemble(spec, z):
    """spec: list of (n_c,k_c) with a common sign of n_c-2k_c; z isolated nodes."""
    blocks = [block(n, k) for n, k in spec]
    ls = [b[2] for b in blocks]
    if all(abs(l) < 1e-12 for l in ls): w = np.ones(len(spec))   # lambda=0: any weights
    else: w = np.array([1/abs(l) for l in ls])
    w = w/np.linalg.norm(w)
    N = sum(n for n, _ in spec)+z; Z = np.zeros((N, N)); o = 0
    for (n, k), (Zc, a, l), wc in zip(spec, blocks, w):
        Z[o:o+n, o:o+n] = wc*Zc; o += n
    alph = [wc*b[1] for b, wc in zip(blocks, w)]
    lam = w[0]*ls[0]
    return Z, alph, lam
def formula(spec, z, alph, lam):
    m = len(spec); sg = int(lam > 1e-12)-int(lam < -1e-12)
    ind = sum(k*(k+1)//2-1 for n, k in spec); co = sum((n-k)*(n-k+1)//2-1 for n, k in spec)
    nul = sum((k-1)*(n-k-1) for n, k in spec)
    ind += (m-1)*(sg > 0); co += (m-1)*(sg < 0); nul += (m-1)*(sg == 0)
    for (i, (n1, k1)), (j, (n2, k2)) in itertools.combinations(enumerate(spec), 2):
        ind += k1*k2; co += (n1-k1)*(n2-k2)
        d = alph[i]-alph[j]
        if d > 1e-9: ind += k1*(n2-k2); co += (n1-k1)*k2
        elif d < -1e-9: ind += (n1-k1)*k2; co += k1*(n2-k2)
        else: nul += k1*(n2-k2)+(n1-k1)*k2
    for n, k in spec: ind += z*k; co += z*(n-k)
    c2 = z*(z-1)//2
    ind += c2*(sg < 0); co += c2*(sg > 0); nul += c2*(sg == 0)
    return ind, nul, co
cases = [([(3,1)],1), ([(4,1)],1), ([(5,1)],1), ([(3,1)],2), ([(3,1),(3,1)],0), ([(3,1),(4,1)],0),
         ([(4,1),(4,1)],1), ([(2,1),(2,1)],0), ([(2,1)],2), ([(2,1)],3), ([(5,2),(3,1)],0), ([(5,2)],2),
         ([(4,2),(2,1)],0), ([(4,2)],1), ([(3,2)],1), ([(3,2),(4,3)],0), ([(3,2)],2), ([(6,2),(3,1)],1),
         ([(3,1),(3,1),(3,1)],0), ([(4,3),(5,3)],1), ([(6,3),(2,1)],1), ([(7,1)],1), ([(5,2),(5,2)],0)]
bad = 0
for spec, z in cases:
    Z, alph, lam = assemble(spec, z)
    w, res = hessian_spectrum(Z); got = signature(w); want = formula(spec, z, alph, lam)
    ok = got == want and res < 1e-9; bad += not ok
    print(spec, "isolated", z, f"lam={lam:+.4f}", "direct", got, "formula", want, "OK" if ok else "CHECK")
print("signature mismatches:", bad)

print("== D. index-1 equilibria and the top unstable rate at the bystander pass ==")
for n in (4, 5, 6, 9):
    Z, alph, lam = assemble([(n-1, 1)], 1); w, _ = hessian_spectrum(Z)
    print(f"n={n}: lam={lam:.6f} (pass level {pass_level(n):.6f}); signature {signature(w)};"
          f" unstable rate {w.max():.6f} vs 1/sqrt((n-1)(n-2)) = {1/math.sqrt((n-1)*(n-2)):.6f}")

print("== E. blow-up exponents: deviation ~ (T-t)^(2/(n-2)) ==")
for n in (3, 4, 5, 6, 8):
    X = sym_start(n, rng); Z = unit(X); r = 1.0; tau = 0; h = 0.01
    rec = []
    for step in range(int(400*n/h/8)):
        Z, lam = rk4(Z, h); tau += h; r *= math.exp(lam*h)   # r in tau-time
        s = signs_of(Z)
        if s is not None and lam > top_level(n)*(1-1e-4) and step % 50 == 0:
            Zs = (np.outer(s, s)-np.eye(n))/math.sqrt(n*(n-1))
            d = np.linalg.norm(Z-Zs)
            if d < 1e-9: break
            rec.append((math.log(r), math.log(d)))
    rec = np.array(rec); sl = np.polyfit(rec[:, 0], rec[:, 1], 1)[0]
    # |X| = r ~ 1/(T-t), so deviation ~ r^slope = (T-t)^(-slope)
    print(f"n={n}: d log(dev)/d log|X| = {sl:.4f}; predicted -2/(n-2) = {-2/(n-2):.4f}")
