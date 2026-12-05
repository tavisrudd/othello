"""Finite verification for the six-axis dyadic gluing."""
from itertools import product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


J = sp.Matrix([[0, 1, 1, 0], [1, 0, 0, 1], [0, 1, 1, 1], [1, 0, 1, 1]])


EXPONENTS = (
    (0, 0, 0, 0, 0, 0),
    (0, 0, 1, 1, 2, 2),
    (0, 1, 0, 2, 2, 1),
    (0, 1, 2, 0, 1, 2),
    (0, 2, 2, 1, 0, 1),
    (0, 2, 1, 2, 1, 0),
)


def mul4(left, right):
    return 0 if left == 0 or right == 0 else 1+(left+right-2) % 3


def apply4(matrix, vector):
    result = []
    for row in matrix:
        entry = 0
        for x, y in zip(row, vector, strict=True):
            entry ^= mul4(x,y)
        result.append(entry)
    return tuple(result)


def tao_check():
    perm = (0, 1, 2, 3, 5, 4)
    for j, k in product(range(6), repeat=2):
        differences = [(row[perm[k]]-row[perm[j]]) % 3 for row in EXPONENTS]
        assert [differences.count(i) for i in range(3)] == (
            [6, 0, 0] if j == k else [2, 2, 2]
        )
    H = 6*sp.eye(5)-sp.ones(5)
    smith = smith_normal_form(H, domain=sp.ZZ)
    assert [abs(smith[i,i]) for i in range(5)] == [1, 6, 6, 6, 6]

    # As in D_p, omit column 5 and take e_i-e_4 as basis of sum zero.
    reduced = [
        [(row[perm[i]]+1) ^ (row[perm[4]]+1) for i in range(4)]
        for row in EXPONENTS[1:]
    ]
    assert reduced == [[2,2,1,1],[3,0,3,1],[2,1,0,2],[3,1,1,0],[0,2,3,2]]
    conjugate = [[mul4(x,x) for x in row] for row in reduced]
    matrix_j = J.tolist()
    vectors = list(product(range(4), repeat=4))
    for matrix, root in ((reduced, 2), (conjugate, 3)):
        assert all(apply4(matrix,apply4(matrix_j,v)) ==
                   tuple(mul4(root,a) for a in apply4(matrix,v)) for v in vectors)
        kernel = {v for v in vectors if apply4(matrix,v) == (0,)*5}
        other_root = mul4(root,root)
        assert kernel == {
            v for v in vectors if apply4(matrix_j,v) == tuple(mul4(other_root,x) for x in v)
        }
        assert len(kernel) == 4**2

    zeta = sp.symbols("zeta")
    restriction = [
        zeta**row[perm[i]]-zeta**row[perm[4]]
        for row in EXPONENTS[1:] for i in range(4)
    ]
    assert all(sp.rem(x,zeta-1,zeta) == 0 for x in restriction)
    print("Tao: Gram 6I-J, Smith 1,6,6,6,6; conjugate F4 kernels each have 16 vectors")
    print("Tao at 3: radical restriction factors through zeta-1")


def torsion_check():
    x, z, u, v = sp.symbols("x z u v")
    d = z-5
    A = -27*d**2*(z+27)*(z+243)
    B = 54*d**3*(z+27)*(z**2-486*z-19683)
    f = x**3+A*x+B
    discriminant = 11664**2*z**3*d**6*(z+27)**2
    assert sp.expand(sp.discriminant(f,x)-discriminant) == 0
    assert sp.Poly(f.subs(z,1),x,modulus=5) == sp.Poly(x**3+x-1,x,modulus=5)
    assert sp.Poly(f.subs(z,1),x,modulus=5).is_irreducible

    x3 = -9*d*(z+27)
    psi3 = 3*x**4+6*A*x**2+12*B*x-A**2
    cubic, remainder = sp.div(psi3,3*(x-x3),x)
    assert remainder == 0
    expected = sp.Poly(x**3-6*x**2-6*x-5,x,modulus=13)
    assert sp.Poly(cubic.subs(z,1),x,modulus=13) == expected and expected.is_irreducible
    # The rational degree-three isogeny to any incident axis has this same kernel.
    # Test the entire projective-line polynomial at the smooth marking s=10 mod 37.
    Ar = -27*d**2*(z+3)*(z+27)
    Br = 54*d**3*(z+27)*(z**2+18*z-27)
    phi_root = 3*x**4+6*Ar*x**2+12*Br*x-Ar**2
    root = 3*d*(z+27)
    residual, rem = sp.div(phi_root, 3*(x-root), x)
    assert rem == 0
    spec = sp.Poly(residual.subs(z,10**2), x, modulus=37)
    assert spec.degree() == 3 and spec.is_irreducible
    coeffs = [int(a) % 37 for a in sp.Poly(phi_root.subs(z,10**2), x).all_coeffs()]
    residue = int(root.subs(z, 10**2)) % 37
    assert coeffs == [3, 0, 26, 24, 10] and residue == 9
    print("Incident root at s=10 mod 37: 3x⁴+26x²+24x+10, sole root 9; complementary cubic irreducible")
    good_shift = (x3+192)/576-3
    assert sp.expand(good_shift-sp.Rational(4,3)+(z+11)**2/64) == 0
    w = 729/z
    twist_squared = 9*(5*z-729)/(z**2*d)
    assert sp.cancel(3*(w-5)*(w+27)/twist_squared-x3) == 0
    print("Torsion: 2-discriminant square on marking cover; simple cubic controls at 5,13")
    print("Torsion: actual reciprocal 3-line and dyadic x-shift identities")

    q, ell, h, kappa, pi = sp.symbols("q ell h kappa pi")
    model = (-h/2)**2+h*(-h/2)-(h*q/2)**3-2*kappa*(h*q/2)**2-ell*h*q/2
    formal = sp.cancel(-8*model/h**3)
    assert sp.cancel(formal-(q**3+4*kappa*q**2/h+4*ell*q/h**2+2/h)) == 0
    scaled = sp.expand(formal.subs({q:pi*q, kappa:pi**2, ell:pi*ell}))
    # Replace the rational constants 2 and 4 by their matching powers of pi.
    terms = [sp.cancel(scaled.coeff(q,j)/pi**3) for j in range(4)]
    assert terms == [2/(h*pi**3),4*ell/(pi*h**2),4*pi/h,1]
    expected_terms = [1/h,ell*pi**5/h**2,pi**7/h,1]
    assert all(
        sp.rem(sp.together(term-expected).as_numer_denom()[0],pi**3-2,pi) == 0
        for term,expected in zip(terms,expected_terms,strict=True)
    )
    assert sp.cancel((5*u**2-729)/(u**2-5)+11).subs(u,7+2*v).cancel() == (
        16*v*(7+v)/(11+7*v+v*v)
    ).cancel()
    # Arithmetic target coordinates x_short=576*x-192, y_short=24^3*y.
    C = (3*192**2+A)/576**2
    D = (-192**3-192*A+B)/576**3
    assert C.subs(z,-11) == -77 and D.subs(z,-11) == 289
    zv = -11+16*v*(7+v)/(11+7*v+v*v)
    U = sp.cancel((((18+3*C+D)/4-19).subs(z,zv))/(2*v))
    assert U.subs(v,0) == -sp.Rational(161,11)
    print("Dyadic model: formal 2-torsion cubic, pi^5 and pi^7 corrections, full-disc parameter")
    # The original constant shift leaves a fourth power with odd coefficient.
    # Check integrality as polynomials in Q=(z+11)/16, whose Q/v is a unit.
    Q = sp.symbols("Q")
    rhs = sp.Poly(sp.expand(((18+3*C+D)/4).subs(z, 16*Q-11)), Q)
    def integral_at_two(poly):
        return all(int(c.q) % 2 for c in poly.all_coeffs())
    def mod_two(poly):
        assert integral_at_two(poly)
        return sp.Poly.from_list([int(c.p) % 2 for c in poly.all_coeffs()], Q, modulus=2)
    assert mod_two(rhs-19) == sp.Poly(Q**4, Q, modulus=2)
    assert not integral_at_two(sp.Poly(sp.cancel((rhs.as_expr()-19)/(2*Q)), Q))
    # With h_* = h0 + Q², h0²=19, the mixed coefficient is -h0 Q.
    half = sp.Poly(sp.cancel((rhs.as_expr()-19-Q**4)/(2*Q)), Q)
    assert integral_at_two(half) and int(half.eval(0).p) % 2
    assert half.eval(0)*sp.Rational(7,11) == -sp.Rational(161,11)
    # Check the other (linear) Weierstrass coefficient along the whole disc.
    delta = sp.Poly(sp.cancel((C+77).subs(z,16*Q-11)/(8*Q)), Q)
    assert integral_at_two(delta)
    print("Dyadic cover: h²−19 = Q⁴ mod 2; (h²−19)/(2Q) is nonintegral")
    print("Shift h0+Q²: (h²−19−Q⁴)/(2Q) integral; corrected U_*(0)=−161/11")
    print("Dyadic linear coefficient: C(16Q−11)+77 is divisible by 8Q")



if __name__ == "__main__":
    tao_check()
    torsion_check()
