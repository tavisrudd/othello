"""C1354 Stage 2b, Task 1: exact inputs to the Sym^3 integral-lattice lemma and
the rational separation of the geometric source.

Lemma (report-stage2b.org section 1): at a Gauss point where an integral
Weierstrass model of E_a has unit discriminant and integral frame
(omega_g, eta_g = x omega_g) with Higgs coefficient b_g, the de Rham source
coefficient I_g of W_0 = omega_g^3 satisfies v(I_g) >= -v(2 b_g) - v(3 b_g)
(two gauge eliminations, leading coefficients 2b_g and 3b_g; the cycle-class
factor for codimension two is c_2(O_Z) = -[Z], a unit).

This script checks, exactly:
  odd p: the rescaled BST model Y^2 = X^3 + A2 X^2 + A4 X has Delta with
         content 2^8 and Higgs coefficient M01 = 1/(4(a-2)(a+1)(a+2)) with
         content 1/4, so both are Gauss units for p odd;
  p = 2: with a = -2 + 16 w, X = 64 X', Y = 512 (Y'' + X'/2), the model
         Y''^2 + X' Y'' = X'^3 + (8w^2-3w) X'^2 + w^2 (4w-1)^2 X' is integral with
         unit discriminant; omega_BST = omega_new / 4; b_new has 2-adic
         Gauss valuation 2.
It then converts the valuation bounds into a common denominator D for the
coefficients c~ = (c~0, c~1, c~2) of P(a) = (a-2) g_dR(a), and checks that
the certified enclosure (stage2a/kernel_certificate.out) together with the exact
residue c~0 + 2c~1 + 4c~2 = 108 (stage2a/branch_contraction.out) separates
c~ = (34, 29, 4) in (1/D) Z^3.

Replay: uv run -q --with sympy python lattice_bound.py
"""
import sympy as sp

a, w, X, Y = sp.symbols("a w X Y")


def content_val(expr, var, prime):
    """Gauss valuation of a rational function in var: v(content num) - v(content den)."""
    n, d = sp.fraction(sp.factor(expr))
    def v(poly):
        P = sp.Poly(sp.expand(poly), var)
        coeffs = [sp.Rational(c) for c in P.coeffs()]
        return min(sp.multiplicity(prime, c.p) - sp.multiplicity(prime, c.q) if c != 0 else 10**9 for c in coeffs)
    return v(n) - v(d)


A2 = 2 * a * (a - 2)
A4 = (a - 2) ** 2 * (a + 2) ** 2
Delta = -256 * (a - 2) ** 6 * (a + 1) * (a + 2) ** 4
M01 = 1 / (4 * (a - 2) * (a + 1) * (a + 2))
print("odd p: content of Delta = 2^8 ->", [content_val(Delta, a, p_) for p_ in (3, 5, 7, 13)],
      "; Higgs M01 valuations", [content_val(M01, a, p_) for p_ in (3, 5, 7, 13)])

# p = 2 model
sub = {a: -2 + 16 * w}
A2w, A4w = sp.expand(A2.subs(sub)), sp.expand(A4.subs(sub))
# X = 64 X', Y = 512 Y'  ->  Y'^2 = X'^3 + (A2/64) X'^2 + (A4/4096) X'
a2p, a4p = sp.expand(A2w / 64), sp.expand(A4w / 4096)
# Y' = Y'' + X'/2 : Y''^2 + X' Y'' = X'^3 + (a2p - 1/4) X'^2 + a4p X'
a1, a2n, a3, a4n, a6 = 1, sp.expand(a2p - sp.Rational(1, 4)), 0, a4p, 0
print("p=2 model: a1=1, a2 =", sp.factor(a2n), ", a4 =", sp.factor(a4n))
b2 = a1**2 + 4 * a2n
b4 = 2 * a4n + a1 * a3
b6 = a3**2 + 4 * a6
b8 = a1**2 * a6 + 4 * a2n * a6 - a1 * a3 * a4n + a2n * a3**2 - a4n**2
Dn = sp.factor(-b2**2 * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6)
print("   Delta_new =", Dn, "  2-adic Gauss valuation:", content_val(Dn, w, 2))
print("   Delta_new * 2^36 == Delta_BST(a(w)):", sp.simplify(Dn * 2**36 - Delta.subs(sub)) == 0)
for name, c in (("a2", a2n), ("a4", a4n)):
    assert all(sp.Rational(k).q == 1 for k in sp.Poly(c, w).coeffs()), name
# frame: omega_BST = dX/Y = 64 dX'/(512 Y') = dX'/(8 Y'); omega_new = dX'/(2Y''+X') = dX'/(2Y')
eps = sp.Rational(1, 4)
print("   omega_BST = (1/4) omega_new;  eta_new = X' omega_new = eta_BST / 16")
b_new = sp.factor(64 * 16 * M01.subs(sub))  # 4 * (da/dw=16) * M01 * 16
vb = content_val(b_new, w, 2)
print("   Higgs b_new =", b_new, "  valuation", vb)

# Gauge losses and conversion.
loss2 = (1 + vb) + (0 + vb)          # 1/(2b), 1/(3b) at p = 2
loss3 = 0 + 1                        # at p = 3 (b unit): 1/(2b) and 1/(3b)
# I_new = g_dR * eps^3 * (da/dw) / 1 :  g omega_BST^3 da = g eps^3 omega_new^3 16 dw
conv = eps**3 * 16                   # I_new = conv * g
v_g_min_2 = -loss2 - sp.multiplicity(2, conv.p) + sp.multiplicity(2, conv.q)
print("p=2: v(I_new) >= -%d, I_new = (1/4) g  =>  v_2(g) >= %d at the Gauss point of w" % (loss2, v_g_min_2))
# P(a) = (a-2) g ; a - 2 = 4(4w - 1) has Gauss valuation 2
v_P_min = v_g_min_2 + 2
c0, c1, c2 = sp.symbols("c0 c1 c2")
Pw = sp.Poly(sp.expand((c0 + c1 * a + c2 * a**2).subs(sub)), w)
print("   P(-2+16w) coefficients:", Pw.all_coeffs(), " each has v_2 >=", v_P_min)
# Solve back: c2 = [w^2]/256, c1 = ([w^1] + 64 c2)/16, c0 = [w^0] + 2 c1 - 4 c2
v_c2 = v_P_min - 8
v_c1 = min(v_P_min, v_c2 + 6) - 4
v_c0 = min(v_P_min, v_c1 + 1, v_c2 + 2)
print("   => v_2(c~2) >= %d, v_2(c~1) >= %d, v_2(c~0) >= %d" % (v_c2, v_c1, v_c0))
k2 = -min(v_c0, v_c1, v_c2)
print("p=3: v_3(g) >= -%d, (a-2) Gauss unit => v_3(c~i) >= -%d ; p >= 5: integral" % (loss3, loss3))
D = 2**k2 * 3**loss3
print("common denominator D = 2^%d * 3^%d = %d" % (k2, loss3, D))

# Separation.  Certified: |r0 - 17/2| <= 2.68e-76, |r1 - 29/4| <= 7.39e-77 (r = c/c2),
# exact residue c~0 + 2 c~1 + 4 c~2 = 108  =>  c~2 = 108/(r0 + 2 r1 + 4).
e0, e1 = sp.Rational(268, 10**78), sp.Rational(739, 10**79)
den_lo = sp.Rational(17, 2) + 2 * sp.Rational(29, 4) + 4 - e0 - 2 * e1
den_hi = sp.Rational(17, 2) + 2 * sp.Rational(29, 4) + 4 + e0 + 2 * e1
c2_lo, c2_hi = 108 / den_hi, 108 / den_lo
err_c2 = max(abs(c2_lo - 4), abs(c2_hi - 4))
err_c1 = err_c2 * (sp.Rational(29, 4) + e1) + 4 * e1
err_c0 = err_c2 * (sp.Rational(17, 2) + e0) + 4 * e0
err = max(err_c0, err_c1, err_c2)
print("enclosure: |c~ - (34,29,4)| <= %s ; D * that = %s < 1/2 : %s" % (
    sp.N(err, 5), sp.N(D * err, 5), D * err < sp.Rational(1, 2)))
print("=> D c~ in Z^3 within D*err < 1/2 of D (34,29,4): c~ = (34, 29, 4) exactly")
