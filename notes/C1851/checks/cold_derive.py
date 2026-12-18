"""Cold referee re-derivation (independent of exact.py) of the symbolic content of
"Exact Mean Absolute Skewness in Small Normal Samples".

Run:  uv run --no-project --with sympy python -I cold_derive.py

All displayed objects below are typed from the manuscript PDF, not from exact.json.
The elimination is coded on sympy Function objects; half-line identities are tested
on explicit smooth even test functions by exact integration.
"""
from sympy import (Function, Rational as R, Symbol, binomial, diff, exp, expand, factor, gamma,
                   integrate, oo, pi, simplify, sqrt, symbols, Poly, together, numer, denom, cancel)

g = Symbol('g')
f = Function('f')(g)


def scalar_equation(n):
    """M_{n+1}^{(n-2)} written through f, from the system (2.2) differentiated j-3 times."""
    # T[j] = M_j^{(j-3)} for j>=3 ; low-order ones given directly
    def Mder(j, m):
        """M_j^{(m)} for j in {0,1,2,3} (explicit) or j>=4 with m>=j-3."""
        if j == 1: return 0
        if j == 0: return diff(f, g, m)
        if j == 2: return -R(n, 2)*diff(f, g, m)
        if j == 3: return diff(R(n, 3)*g*f, g, m)
        assert m >= j-3
        return diff(T[j], g, m-(j-3))
    T = {}
    for j in range(3, n+1):
        m = j-3
        # 3(j+1) M_{j+1}^{(m+1)} = (n-j+2)(n-j+1) M_{j-2}^{(m)} + j(j+n-3) M_j^{(m)}
        #                         - 3(n-j+1) M_{j-1}^{(m+1)} - 3j D^{m+1}(g M_j)
        DgM = g*Mder(j, m+1) + (m+1)*Mder(j, m)
        rhs = ((n-j+2)*(n-j+1)*Mder(j-2, m) + j*(j+n-3)*Mder(j, m)
               - 3*(n-j+1)*Mder(j-1, m+1) - 3*j*DgM)
        T[j+1] = expand(rhs/(3*(j+1)))
    e = expand(T[n+1])
    return [e.coeff(diff(f, g, i)) if i else e.coeff(f, 1).subs(diff(f, g), 0) for i in range(n-1)], e


def coeffs(expr, r):
    out = []
    for i in range(r, 0, -1):
        c = expr.coeff(diff(f, g, i)); out.append(c); expr = expand(expr - c*diff(f, g, i))
    out.append(expr.coeff(f)); assert expand(expr - out[-1]*f) == 0
    return out[::-1]


def adjoint(c):
    r = len(c)-1
    return [expand(sum((-1)**i*binomial(i, j)*diff(c[i], g, i-j) for i in range(j, r+1))) for j in range(r+1)]


def apply(c, y):
    return sum(c[i]*diff(y, g, i) for i in range(len(c)))


def K2(n, k):
    vol = 2*pi**R(n-1, 2)/gamma(R(n-1, 2))
    ck = R(3*n, 2)/sqrt(k*(n-k))
    return simplify((binomial(n, k)*pi**R(n-2, 2)/(vol*gamma(R(n-2, 2))))**2/ck**(n-2))


# ---------------------------------------------------------------- n = 5
_, e5 = scalar_equation(5)
c5 = coeffs(e5, 3)
A5 = (4*g**2-9)*(6*g**2-1); K5 = R(40, 3)*g**2-6
L5 = [diff(K5, g)/2, diff(A5, g, 2)/2+K5, R(3, 2)*diff(A5, g), A5]
ratio = cancel(c5[3]/A5)
assert ratio.is_number and all(expand(a-ratio*b) == 0 for a, b in zip(c5, L5))
print('n=5: derived equation = (%s) * (2.4)' % ratio)
assert all(expand(a+b) == 0 for a, b in zip(L5, adjoint(L5)))            # L* = -L
Q5 = A5*(2*f*diff(f, g, 2)-diff(f, g)**2) + diff(A5, g)*f*diff(f, g) + K5*f**2
assert expand(diff(Q5, g) - 2*f*apply(L5, f)) == 0                      # (3.? eq:Q5)
assert expand(apply(L5, f) - diff(A5*diff(f, g, 2)+diff(A5, g)*diff(f, g)/2+K5*f, g) + R(40, 3)*g*f) == 0
assert expand(apply(L5, g**2) - (616*g**3-476*g)) == 0
print('n=5: skew-adjoint, Q identity, half-line form, L g^2 = 616 g^3 - 476 g  OK')
t1, t2 = R(3, 2), 1/sqrt(6)
assert diff(A5, g).subs(g, t1) == 150 and simplify(diff(A5, g).subs(g, t2)+100/sqrt(6)) == 0
assert simplify(K2(5, 1)-64/(135*pi**2)) == 0 and simplify(K2(5, 2)-64*sqrt(6)/(45*pi**2)) == 0
q1 = R(150, 4)*K2(5, 1); q2 = 25/sqrt(6)*K2(5, 2)
assert simplify(q1-160/(9*pi**2)) == 0 and simplify(q2-320/(9*pi**2)) == 0
d, a, f2s = symbols('d a f2')
zero5 = 18*d*f2s-6*d**2+160/(9*pi**2)
mom5 = -(9*f2s-6*d)-R(20, 3)*a
from sympy import solve
rel = expand(zero5.subs(f2s, solve(mom5, f2s)[0]))
assert simplify(rel*R(-3, 2) - (d*(20*a-9*d)-80/(3*pi**2))) == 0
print('n=5: constants and elimination give d(20 E|G| - 9d) = 80/(3 pi^2)  OK')
# half-line identities on a smooth even test function (exact integrals)
for y in (exp(-g**2), (1+3*g**2+g**4)*exp(-2*g**2)):
    lhs = integrate(expand(apply(L5, y)), (g, 0, oo))
    rhs = -(9*diff(y, g, 2).subs(g, 0)-6*y.subs(g, 0)) - R(40, 3)*integrate(g*y, (g, 0, oo))
    assert simplify(lhs-rhs) == 0
    lhs = integrate(expand(2*g**2*apply(L5, y)), (g, 0, oo))
    rhs = -36*y.subs(g, 0) - 2*integrate(expand((616*g**3-476*g)*y), (g, 0, oo))
    assert simplify(lhs-rhs) == 0
print('n=5: half-line integrations (4.3) and third-moment step confirmed on test functions')

# ---------------------------------------------------------------- n = 7
_, e7 = scalar_equation(7)
c7 = coeffs(e7, 5)
A7 = (6*g**2-25)*(10*g**2-9)*(12*g**2-1)
L7 = [-R(2800, 9)*g, R(400, 9)*(263*g**2-96), 60*g*(920*g**2-961),
      20*(2260*g**4-4669*g**2+632), R(5, 2)*diff(A7, g), A7]
ratio = cancel(c7[5]/A7)
assert ratio.is_number and all(expand(a-ratio*b) == 0 for a, b in zip(c7, L7))
print('n=7: derived equation = (%s) * (5.1)' % ratio)
assert all(expand(a+b) == 0 for a, b in zip(L7, adjoint(L7)))
F = [diff(f, g, i) for i in range(6)]
Q7 = (A7*(2*F[0]*F[4]-2*F[1]*F[3]+F[2]**2) + diff(A7, g)*(3*F[0]*F[3]-F[1]*F[2])
      + (25600*g**4-53272*g**2+7256)*F[0]*F[2] - (2000*g**4-4388*g**2+624)*F[1]**2
      + (8000*g**3-8776*g)*F[0]*F[1] + (R(364, 3)-R(2800, 9)*g**2)*F[0]**2)
assert expand(diff(Q7, g) - 2*f*apply(L7, f)) == 0
print('n=7: skew-adjoint and (5.2) is a first integral  OK')
s = Symbol('s', positive=True); a1 = Symbol('a1')
# kappa: h = s^{3/2}, s = eps (g-t), A ~ eps A'(t) s ; first line of (5.2) only
for eps in (1, -1):
    h = s**R(3, 2); H = [eps**i*diff(h, s, i) for i in range(5)]
    val = eps*a1*s*(2*H[0]*H[4]-2*H[1]*H[3]+H[2]**2) + a1*(3*H[0]*H[3]-H[1]*H[2])
    assert simplify(val - R(9, 16)*eps*a1) == 0
ts = [5/sqrt(6), 3/sqrt(10), 1/sqrt(12)]
Ap = [simplify(diff(A7, g).subs(g, t)) for t in ts]
assert simplify(Ap[0]-96040/sqrt(6)) == 0 and simplify(Ap[1]+57624/(5*sqrt(10))) == 0 and simplify(Ap[2]-2401/sqrt(3)) == 0
KK = [K2(7, k) for k in (1, 2, 3)]
assert simplify(KK[0]-2048*sqrt(6)/(83349*pi**2)) == 0
assert simplify(KK[1]-51200*sqrt(10)/(83349*pi**2)) == 0
assert simplify(KK[2]-409600*sqrt(3)/(83349*pi**2)) == 0
q = 35840/(27*pi**2)
eps = [-1, 1, -1]
print('n=7: Q(h)/q at t1,t2,t3 =', [simplify(R(9, 16)*e*k*ap/q) for e, k, ap in zip(eps, KK, Ap)])
# half-line identities (5.4), (5.5) on test functions
for y in (exp(-g**2), (1+3*g**2+g**4)*exp(-2*g**2)):
    d0, y2, y4 = y.subs(g, 0), diff(y, g, 2).subs(g, 0), diff(y, g, 4).subs(g, 0)
    m1 = 2*integrate(g*y, (g, 0, oo)); m3 = 2*integrate(g**3*y, (g, 0, oo))
    r1 = 225*y4-3628*y2-R(364, 3)*d0+R(1400, 9)*m1
    r3 = 450*y2-7256*d0+R(185780, 3)*m1-R(200200, 3)*m3
    i1 = integrate(expand(apply(L7, y)), (g, 0, oo)); i3 = integrate(expand(g**2*apply(L7, y)), (g, 0, oo))
    print('   test function: int_0^oo Lf / (5.4) =', simplify(i1/r1), '   int_0^oo g^2 Lf / (5.5) =', simplify(i3/r3))
dd, aa, bb, y2, y4 = symbols('d a b f2 f4')
zero7 = -450*dd*y4-225*y2**2+7256*dd*y2+R(364, 3)*dd**2+35840/(9*pi**2)
m1e = 225*y4-3628*y2-R(364, 3)*dd+R(1400, 9)*aa
m3e = 450*y2-7256*dd+R(185780, 3)*aa-R(200200, 3)*bb
z = zero7.subs(y4, solve(m1e, y4)[0]).subs(y2, solve(m3e, y2)[0])
target = (5*(9289*aa-10010*bb)-5442*dd)**2 - 1575*dd*(100*aa-39*dd) - 2016000/pi**2
assert simplify(expand(z)*R(-2025, 4) - expand(target)) == 0
print('n=7: elimination gives (1.4)  OK')

# ---------------------------------------------------------------- last section
for n in (5, 7, 9, 11, 13):
    Bm = lambda i, k: 2*binomial(n, k) if i == k else (-1)**(k-i)*binomial(n, k)*binomial(k, i)
    for j in range(1, n-1):
        tot = sum(Bm(min(i, k), max(i, k)) for i in range(1, j+1) for k in range(1, j+1))
        assert tot == 2*(1-(-1)**j*binomial(n-1, j)) and tot != 0
print('general formula (6.1) from the stated Gram values, n = 5..13  OK')
# moments
for n in (5, 7):
    m2 = R(6*(n-2), (n+1)*(n+3)); m4 = R(108*(n-2)*(n*n+27*n-70), (n+1)*(n+3)*(n+5)*(n+7)*(n+9))
    print('n=%d  E G^2 = %s  E G^4 = %s  kurtosis = %s' % (n, m2, m4, m4/m2**2))
