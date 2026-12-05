"""Differentiate the marked cubic and recover the binary smoothing at seven."""

import sys
from pathlib import Path

from sympy import Poly, cancel, expand, groebner, symbols


def main(native_path):
    t, p = symbols("t p")
    a, b, x, y, w = symbols("a b x y w")
    cubic = (
        t*(a**3 + a*a*b - 2*a*b*b - b**3) - 3*a*b*(a+b)
        + (3*a-t*b)*x*x + (t*a+(t+3)*b)*y*y + 2*t*x*y*w
        - ((t+3)*a+3*b)*w*w
    )
    basis = groebner([t*t-3*t-9], t, p, modulus=7)

    def reduce(expression):
        return basis.reduce(expand(expression))[1]

    # The coefficient field has 49 elements, so a^-1 = a^47 if a != 0.
    def inverse(value):
        result = 1
        for _ in range(47):
            result = reduce(result*value)
        assert reduce(result*value) == 1
        return result

    i = 3*(2*t-3)
    assert reduce(i*i+1) == 0
    u, v, denominator = i*(1-p*p), 2*i*p, 1+p*p
    u2 = u*u
    d2 = denominator*denominator
    m_inv = inverse(t*t+3*t+9)
    t_inv = inverse(t)
    point = [
        (-3*u2-(t+3)*d2)*m_inv,
        ((t+3)*u2+t*d2)*m_inv,
        u*denominator*t_inv,
        v*denominator*t_inv,
        -u*v*t_inv,
    ]
    substitution = dict(zip((a, b, x, y, w), map(reduce, point), strict=True))
    assert reduce(cubic.subs(substitution)) == 0
    assert all(reduce(cubic.diff(var).subs(substitution)) == 0 for var in substitution)
    z_derivative = reduce(-12*(t+6)*t_inv**3)
    differentiated = reduce(cubic.diff(t).subs(substitution) * inverse(z_derivative))
    expected = (
        (3-2*t)*(p**12+1) - 66*(p**10+p**2)
        + (66*t-99)*(p**8+p**4) + 132*p**6
    )
    ratio = reduce(Poly(differentiated, p).LC() * inverse(3-2*t))
    assert ratio and reduce(differentiated - ratio*expected) == 0
    print(f"partial_z F restricted to the quartic equals ({ratio}) G_12 mod 7")

    coefficient_lines = [line.split()[1:] for line in native_path.read_text().splitlines()
                         if line.startswith("G ")]
    for conjugate, line in zip((t, 3-t), coefficient_lines, strict=True):
        binary = Poly(reduce(expected.subs(t, conjugate)), p)
        for degree, encoded in enumerate(map(int, line)):
            assert reduce(binary.nth(degree) - (encoded % 7 + t*(encoded // 7))) == 0
    print("both native G_12 coefficient lists match the direct derivative up to a unit")

    # The normalized incidence elliptic quotient uses v as its cubic abscissa.
    # A monic coordinate change multiplies its Weierstrass discriminant by a unit.
    lead = reduce((4-t)*pow(288, -1, 7))
    cubic_discriminant = reduce((34-7*t)*pow(1679616, -1, 7))
    coefficients = [
        lead, reduce((51-10*t)*pow(864, -1, 7)),
        reduce((15-t)*pow(864, -1, 7)), -lead,
    ]
    a, b, c, d = coefficients
    direct_discriminant = reduce(b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d)
    assert direct_discriminant == cubic_discriminant == -1 and lead
    elliptic_discriminant = reduce(16*lead**2*cubic_discriminant)
    assert elliptic_discriminant
    print(f"normalized incidence cubic discriminant {cubic_discriminant}; "
          f"monic elliptic quotient discriminant {elliptic_discriminant} mod 7")

    # The reciprocal Macaulay marking is t=(6b-3)/(14-b), with b=2-t at seven.
    b = 2-t
    assert reduce(b*b-b+3) == 0
    assert reduce(t*(14-b)-(6*b-3)) == 0
    branch = t*t-3*t-9
    assert cancel((1+6/t)**2-5 + 4*branch/t**2) == 0
    u = symbols("u")
    z_of_u = (5*u*u-729)/(u*u-5)
    assert cancel(729/z_of_u-5+u*u*(z_of_u-5)/z_of_u) == 0
    print("reciprocal marking t=2-b at seven; w-5 has order two along u=0")

    # At the mixed target, w=729/z and (z-5)(w-5)=u² times a unit.
    z = 3
    assert 729*pow(z, -1, 7) % 7 == 5
    epsilon_ratio = -(z-5)*pow(z, -1, 7) % 7  # epsilon_w²/u²
    twist_ratio = 9*pow(z*z*epsilon_ratio, -1, 7) % 7  # c²/epsilon_w²
    base_discriminant = z**3*pow((z+27)**4, -1, 7) % 7
    assert (epsilon_ratio, twist_ratio, base_discriminant) == (3, 5, 3)
    print("mixed target z=3,w=5 mod 7: epsilon_w²/u²=3, c²/epsilon_w²=5, target discriminant=3")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
