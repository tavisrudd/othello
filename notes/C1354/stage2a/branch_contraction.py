"""C1354 Stage 2a, Task 2: exact branch derivative at the double-conic point a = 2.

Family near a = 2: s^2 = a - 2, C_s: {Q0 = s u, u^2 = -G} in P(1,1,1,2),
Q0 = x^2+y^2+z^2, G = x^2y^2+y^2z^2+z^2x^2 (the BST quartic is Q0^2 + s^2 G).
Good elliptic model E_s: Y'^2 = X'^3 + 2a X'^2 + (a+2)^2 X' (X = (a-2)X' in the
rescaled BST model), so omega_BST = s^{-1} omega', omega' = dX'/Y', eta' = X' dX'/Y'.
The BST map pi(x,y,z) = (x_B, y_B) = (y^2/z^2, y(2x^2+a(y^2+z^2))/z^3) becomes
X' = (a+2) y^2/z^2, Y' = (a+2) y (2u + s(y^2+z^2))/z^3, and phi = (pi, pi sigma,
pi sigma^2) with sigma(x,y,z) = (y,z,x).

At s = 0 the curve is the hyperelliptic double cover u^2 = h(p) of the conic
(x,y,z) = (1-p^2, i(1+p^2), 2p).  The first-order motion is dx = u/(2x)
(dQ0 = u); V_k = dX'_k(motion)/Y'_k.  The test class is
iota(omega',omega',eta') = 2 sum_cyc omega'_i ^ omega'_j ^ eta'_k, and
F'(0) = 2 (Ceresa difference) * 2 * sum_cyc int_C eta_ij ^ theta_k,
eta_ij = V_i omega_j - V_j omega_i, theta_k = phi_k^* eta',
int_C alpha ^ beta = 2 pi i sum_P Res_P((int alpha) beta).

The conversion to the residue of the pilot source g at a = 2 uses the flat-frame
gauge asymptotics (report-stage2a.org section 2.2).  All arithmetic exact.

Replay: uv run -q --with sympy python branch_contraction.py
"""
import itertools

import sympy as sp

p, w, t = sp.symbols("p w t")
I = sp.I
x0, y0, z0 = 1 - p**2, I * (1 + p**2), 2 * p
X, Yv, Z = sp.symbols("X Y Z")
Gf = X**2 * Yv**2 + Yv**2 * Z**2 + Z**2 * X**2
h = sp.expand(-Gf.subs({X: x0, Yv: y0, Z: z0}))
print("h(p) =", sp.factor(h), " degree", sp.degree(h, p))
U = sp.Symbol("U")  # stands for u, with U^2 = h

# Maps in homogeneous coordinates (X,Y,Z), with a + 2 = 4 at s = 0.
def maps(Xh, Yh, Zh, u):
    return [(4 * Yh**2 / Zh**2, 8 * Yh * u / Zh**3),
            (4 * Zh**2 / Xh**2, 8 * Zh * u / Xh**3),
            (4 * Xh**2 / Yh**2, 8 * Xh * u / Yh**3)]


mp_hom = maps(X, Yv, Z, U)
# check each image lies on Y'^2 = X'^3 + 4X'^2 + 16X' modulo Q0 = 0 and U^2 = -G
for Xk, Yk in mp_hom:
    e = sp.together((Yk**2 - (Xk**3 + 4 * Xk**2 + 16 * Xk)).subs(U**2, -Gf))
    num = sp.numer(e).subs({X: x0, Yv: y0, Z: z0})
    assert sp.expand(num.subs(U**2, h)) == 0
print("image curves check: ok")

# Velocity: dX = U/(2X), dY = dZ = 0.
V = []
omega = []
theta = []
for Xk, Yk in mp_hom:
    dXk = sp.diff(Xk, X) * U / (2 * X)
    Vk = (dXk / Yk).subs({X: x0, Yv: y0, Z: z0})
    Xp = Xk.subs({X: x0, Yv: y0, Z: z0})
    Yp = Yk.subs({X: x0, Yv: y0, Z: z0})
    om = sp.diff(Xp, p) / Yp  # coefficient of dp
    V.append(sp.simplify(Vk))
    omega.append(sp.simplify(om))
    theta.append(sp.simplify(Xp * om))


def reduce_u(expr):
    """Write expr as A(p) + B(p) U with U^2 = h."""
    e = sp.together(sp.expand(expr))
    n, d = sp.fraction(e)
    n = sp.expand(n)
    d = sp.expand(d)
    # rationalize denominator in U
    dU = sp.Poly(d, U)
    if dU.degree() >= 1:
        conj = d.subs(U, -U)
        n = sp.expand(n * conj)
        d = sp.expand(d * conj)
    n = sp.expand(n)
    for _ in range(6):
        n = sp.expand(n.subs(U**2, h))
    d = sp.expand(d)
    for _ in range(6):
        d = sp.expand(d.subs(U**2, h))
    nP = sp.Poly(n, U)
    A = nP.coeff_monomial(1) / d
    B = nP.coeff_monomial(U) / d
    return sp.factor(A), sp.factor(B)


for k in range(3):
    A_, B_ = reduce_u(omega[k])
    print(f"omega_{k} = ({A_}) + ({B_}) u   [dp]")
eta = {}
for i, j in itertools.permutations(range(3), 2):
    eta[(i, j)] = reduce_u(V[i] * omega[j] - V[j] * omega[i])
for (i, j), (A_, B_) in sorted(eta.items()):
    if i < j:
        print(f"eta_{i}{j} = ({A_}) + ({B_}) u   [dp]")

# Residues of (int eta_ij) * theta_k at poles of theta_k, summed over both sheets.
def local_series(expr_pu, p0, sheet, order):
    """Laurent series in local parameter t at the point over p0 (p = p0 + t, or p = 1/t)
    on the sheet u = sheet*sqrt(h) (branch with value sheet*sqrt(h(p0)) or leading coefficient)."""
    if p0 == sp.oo:
        hh = sp.expand(t**8 * h.subs(p, 1 / t))
        uu = sheet * sp.sqrt(hh).series(t, 0, order + 12).removeO() / t**4
        sub = {p: 1 / t}
        jac = -1 / t**2
    else:
        hh = sp.expand(h.subs(p, p0 + t))
        uu = sheet * sp.sqrt(hh).series(t, 0, order + 12).removeO()
        sub = {p: p0 + t}
        jac = 1
    e = expr_pu.subs(sub).subs(U, uu) * jac
    return sp.series(sp.simplify(e), t, 0, order).removeO()


def poles_of_theta(k):
    return {0: [0, sp.oo], 1: [1, -1], 2: [I, -I]}[k]


S = 0
details = []
ORDER = 8
for (i, j, k) in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
    A_, B_ = eta[(i, j)]
    eta_ij = A_ + B_ * U
    for p0 in poles_of_theta(k):
        for sheet in (1, -1):
            hval = h.subs(p, p0) if p0 != sp.oo else sp.Poly(h, p).LC()
            assert hval != 0
            ser_eta = local_series(eta_ij, p0, sheet, ORDER)
            Hser = sp.integrate(sp.expand(ser_eta), t)
            ser_th = local_series(theta[k], p0, sheet, ORDER)
            prod = sp.expand(Hser * ser_th)
            res = sp.nsimplify(sp.simplify(prod.coeff(t, -1)))
            details.append(((i, j, k), p0, sheet, res))
            S += res
S = sp.nsimplify(sp.simplify(S))
for d in details:
    print("residue", d)
print("S_res = sum of residues =", S)

# Algebraic Legendre constant L = Res_O(int omega' * eta') on Y^2 = X^3+4X^2+16X.
tt = sp.symbols("tt")
# local parameter tt = X/Y at O; solve X as series in tt from X = tt*Y, Y^2 = X^3+4X^2+16X
# => X = tt^2 (X^3+4X^2+16X)/X... use Y = X/tt: X^2/tt^2 = X^3+4X^2+16X -> X = tt^2 (X^2+4X+16)
Xs = 1 / tt**2
for _ in range(12):
    Xs = sp.series(1 / tt**2 - 4 - 16 / Xs, tt, 0, 12).removeO()
# from X^2/tt^2 = X^3+4X^2+16X: divide by X^2: 1/tt^2 = X + 4 + 16/X
Ys = Xs / tt
om = sp.series(sp.diff(Xs, tt) / Ys, tt, 0, 10).removeO()
etas = sp.series(Xs * om, tt, 0, 10).removeO()
Lval = sp.expand(sp.integrate(om, tt) * etas).coeff(tt, -1)
print("Legendre constant L =", Lval)

# Q1 = int_{E^3} iota(e,B,B) ^ iota(e,e,B) in the exterior algebra.
tau = sp.Symbol("tau")
gens = []
for f_ in range(3):
    gens += [("A", f_), ("B", f_)]


def wedge(m1, m2):
    out = {}
    for k1, c1 in m1.items():
        for k2, c2 in m2.items():
            seq = list(k1) + list(k2)
            if len(set(seq)) < len(seq):
                continue
            perm = sorted(range(len(seq)), key=lambda r: gens.index(seq[r]))
            sign = sp.combinatorics.Permutation(perm).signature()
            key = tuple(sorted(seq, key=gens.index))
            out[key] = out.get(key, 0) + sign * c1 * c2
    return {k: v for k, v in out.items() if v != 0}


def one(kind, f_):
    if kind == "e":
        return {(("A", f_),): 1, (("B", f_),): tau}
    return {(("B", f_),): 1}


def iota(kinds):
    tot = {}
    for perm in itertools.permutations(range(3)):
        sgn = sp.combinatorics.Permutation(list(perm)).signature()
        m = {(): 1}
        for slot in range(3):
            m = wedge(m, one(kinds[slot], perm[slot]))
        for k_, v_ in m.items():
            tot[k_] = tot.get(k_, 0) + sgn * v_
    return tot


top = tuple(gens)
Q1 = sp.expand(wedge(iota("eBB"), iota("eeB")).get(top, 0))
print("Q1 = int iota(eBB)^iota(eeB) =", Q1, "  (int_E A^B = 1 per factor)")

# Conversion chain (section 2.2): symbols mu (omega' = mu e), L, Q1, F = F'(0).
mu, F, c3 = sp.symbols("mu F c3")
theta_c = 2 * sp.pi * I * Lval / mu          # eta' = rho e + theta B
k_s = sp.Rational(1, 24)                      # KS coefficient / s at s = 0
kappa = k_s * theta_c / mu / 2                # tau = tau0 + kappa s^2
a2p = -3 * c3 / (2 * kappa)
c3_sol = sp.solve(sp.Eq(a2p * mu**2 * theta_c * Q1, F), c3)[0]
# I tau' = g mu^3 / (3 s^2) with I tau' ~ -(3 c3/(16 kappa^3)) s^-4 and g ~ R/s^2
R = sp.simplify(-sp.Rational(9, 16) * c3_sol / (kappa**3 * mu**3))
F_val = 4 * 2 * sp.pi * I * S
R_val = sp.simplify(R.subs(F, F_val))
lam = sp.simplify(R_val / 108)
q = sp.simplify(lam * (2 * sp.pi * I) ** 2)
print("Residue of g at a=2 (pilot normalization, Ceresa difference Xi):", R_val)
print("lambda_B =", lam, "   q = lambda_B (2 pi i)^2 =", q)
for vec in ([0, -16, 0, -8], [-592, 104, -16, 0]):
    print("q * Tate cocycle", vec, "=", [sp.nsimplify(q * v_) for v_ in vec])
