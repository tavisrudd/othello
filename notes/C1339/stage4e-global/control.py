"""Compare a fivefold Haar mean with independent canonical-height bounds."""

from flint import acb, arb, ctx, fmpz
import sympy as sp

ctx.dps = 45
tau = acb("0.5", "0.131733450952141295")
omega = arb("3.054069720935874910")
u = -(omega**2) / 3
p = acb(u).elliptic_inv_p(tau)


def green(z):
    theta1 = z.modular_theta(tau)[0]
    return (
        arb.pi() * z.imag**2 / tau.imag
        - abs(theta1).log()
        + abs(tau.modular_eta()).log()
    )


def haar(z):
    x = z.elliptic_p(tau) / omega**2 + arb(1) / 3
    return abs(x).log() + green(z - p) + green(z + p) - 2 * green(z)


values = [haar(acb("0.17", "0.05")), haar(acb("0.31", "0.013"))]
assert abs(float(values[0].mid()) - float(values[1].mid())) < 1e-12
X = sp.Symbol("X")
f = X**4 + 154 * X**2 - 2312 * X + 7085
g = 4 * X**3 - 4 * X**2 - 308 * X + 1156
charts = []
for reverse in (False, True):
    F, G = (
        tuple(sp.expand(X**4 * v.subs(X, 1 / X)) for v in (f, g)) if reverse else (f, g)
    )
    u, v, h = sp.gcdex(F, G, X)
    assert sp.expand(u * F + v * G) == 1 and h == 1
    charts.append([sp.Poly(poly, X) for poly in (u, v)])
r = sp.ilcm(
    *(sp.denom(c) for pair in charts for poly in pair for c in poly.all_coeffs())
)
upper = max(sum(abs(int(c)) for c in sp.Poly(poly, X).all_coeffs()) for poly in (f, g))
lower = max(
    sum(abs(int(r * c)) for poly in pair for c in poly.all_coeffs()) for pair in charts
)
x, y = fmpz(0), fmpz(1)
for n in range(1, 11):
    fval = x**4 + 154 * x * x * y * y - 2312 * x * y**3 + 7085 * y**4
    gval = 4 * x**3 * y - 4 * x * x * y * y - 308 * x * y**3 + 1156 * y**4
    common = fval.gcd(gval)
    assert int(r) % common == 0
    x, y = fval // common, gval // common
h = (arb(max(abs(x), abs(y))).log()) / 4**n
err = arb(max(upper, lower)).log() / (3 * 4**n)
for v in values:
    print("Jensen mean at anchor:", v.str(16))
    assert abs(v - h) < err
print("height at doubling 10:", h.str(16))
print("absolute tail bound:", err.str(10))
print("Bezout common integer, arch bounds:", r, upper, lower)
