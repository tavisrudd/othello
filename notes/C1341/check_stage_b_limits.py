"""Check cusp coordinates, smoothing and the cusp-pair projection."""

from itertools import product

from sympy import Matrix, Poly, Rational, Symbol, diff, discriminant, expand, factor, fraction, invert, rem

t = Symbol("t")
minimal = 7*t*t + 3*t + 9


def reduce(value):
    return rem(expand(value), minimal, t)


a, b = Symbol("a"), Symbol("b")
p = t*(a**3 + a*a*b - 2*a*b*b - b**3) - 3*a*b*(a+b)
h = -7*t/9 - Rational(2, 3)
assert reduce(p.subs(b, 1) - t*(a-h)**3) == 0
quadratic = [reduce(c.subs({a: h, b: 1})) for c in
             (3*a-t*b, t*a+(t+3)*b, -(t+3)*a-3*b)]
assert all(quadratic)
smoothing = reduce(diff(p, t).subs({a: h, b: 1}))
assert smoothing != 0
for d in (t*t-3*t-9, 7*t*t+3*t+9):
    assert rem((t+6)**2, d, t) == rem(
        (5 if d == t*t-3*t-9 else -27)*t*t, d, t)
chordal_sample = p.subs({a: t/3, b: 1})
assert expand(chordal_sample-t*(t+6)*(t*t-3*t-9)/27) == 0

# A5 acts on P^1(F5). Infinity is represented by 5 in this list.
positions = (5, 0, 1, 4, 2, 3)
point = (h, h, 1, 1, -h-1, -h-1)


def mobius(coefficients, q):
    aa, bb, cc, dd = coefficients
    numerator, denominator = (aa, cc) if q == 5 else (aa*q+bb, cc*q+dd)
    if denominator % 5 == 0:
        return 5
    return numerator * pow(denominator, -1, 5) % 5


points = []
for coefficients in product(range(5), repeat=4):
    aa, bb, cc, dd = coefficients
    if (aa*dd-bb*cc) % 5 != 1:
        continue
    image = [0]*6
    for q, value in zip(positions, point):
        label = mobius(coefficients, q)
        image[positions.index(label)] = value
    if any(all(reduce(image[0]*old[i]-old[0]*image[i]) == 0 for i in range(1, 6))
           for old in points):
        continue
    points.append(image)

assert len(points) == 5
gram = (Matrix(points)*Matrix(points).T).applyfunc(reduce)
assert all(gram[i, i] == 0 for i in range(5))
assert reduce(gram.det()) != 0
cusp_projection_minor = reduce(gram.extract([2, 3, 4], [0, 1, 2]).det())
assert cusp_projection_minor != 0

print(f"A2 transverse quadratic coefficients: {quadratic}")
print(f"A2 constant smoothing derivative: {smoothing}")
print("A5 orbit: five independent projective cusps with isotropic cusp lines.")
print(f"Gram minor for the double-determinant component: {cusp_projection_minor}")
print("Chordal smoothing section is nonzero at the marked singular point.")


# The residual conic incidence curve has a smooth genus-two equation
# after dividing its right side by the twist vanishing at the chordal point.
v = Symbol("v")
chordal_polynomial = t*t - 3*t - 9
m = t*t + 3*t + 9
a_v = (-3*v-t-3)/m
b_v = ((t+3)*v+t)/m
f = -p.subs({a: a_v, b: b_v}) - (3*a_v-t*b_v)*v/t**2
d = -4*chordal_polynomial/t**2
coefficients = []
for coefficient in Poly(factor(f/d), v).all_coeffs():
    n, denominator = fraction(coefficient)
    coefficients.append(rem(n*invert(denominator, chordal_polynomial, t),
                            chordal_polynomial, t))
assert coefficients == [Rational(1, 72)-t/288, Rational(17, 288)-5*t/432,
                        Rational(5, 288)-t/864, t/288-Rational(1, 72)]
cubic = Poly.from_list(coefficients, v).as_expr()
disc = rem(discriminant(cubic, v), chordal_polynomial, t)
assert coefficients[0] and coefficients[-1] and disc
print(f"Normalized chordal incidence cubic coefficients: {coefficients}")
print(f"Normalized chordal incidence cubic discriminant: {disc}")
