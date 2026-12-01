"""Evaluate the seed's local unit equations in its tame seven-division field."""
import json
from itertools import product

from sage.all import GF, PolynomialRing, PowerSeriesRing, QQ, QuadraticField, matrix

from fricke_cycle_pair import parameter, velu_quotient


DEPTHS = (1, 13, 19, 25, 31)
PRECISION = 48


def evaluate_unit(unit):
    """Five coefficients testing the projected class of an actual field unit."""
    assert unit[0] and unit.prec() >= 32
    t = unit.parent().gen()
    derivative = t * unit.derivative() / unit
    return [derivative[n] for n in DEPTHS]


def local_marking():
    k = GF(49, "s", modulus=PolynomialRing(GF(7), "x").gen()**2-3)
    field = QuadraticField(94, "a")
    curve = velu_quotient(parameter(field.gen()-11)).codomain()
    series = PowerSeriesRing(k, "t", default_prec=PRECISION)
    t = series.gen().add_bigoh(PRECISION)

    def residue(c):
        return sum(k(QQ(d).numerator() % 7) / k(QQ(d).denominator() % 7)
                   * k.gen()**i for i, d in enumerate(field(c)))

    def first_root(predicate):
        return next(k(i)+k(j)*k.gen() for i, j in product(range(7), repeat=2)
                    if predicate(k(i)+k(j)*k.gen()))

    def hensel(poly, seed):
        x = series(seed).add_bigoh(PRECISION)
        for _ in range(6):
            x -= poly(x) / poly.derivative()(x)
        assert poly(x) == 0
        return x

    # t^48=7. Scale the two affine coordinates by t^2 and t^3.
    polys = PolynomialRing(series, "x")
    x = polys.gen()
    div = curve.division_polynomial(7)
    equation = polys(residue(div[0])) + sum(residue(c/7)*t**(48-2*i)*x**i
                                            for i, c in enumerate(div.list()) if i)
    assert equation.degree() == 24
    x0 = first_root(lambda z: z**24 == -residue(div[0]) and z.is_square())
    xp = hensel(equation, x0)
    A, B = residue(curve.a4())*t**4, residue(curve.a6())*t**6
    yp = hensel(x*x-(xp**3+A*xp+B), first_root(lambda z: z*z == x0**3))

    def double(point):
        xx, yy = point
        slope = (3*xx**2+A)/(2*yy)
        nxt = slope**2-2*xx
        return nxt, slope*(xx-nxt)-yy

    points = [(xp, yp)]
    for _ in range(2):
        points.append(double(points[-1]))
    assert double(points[-1]) == points[0]  # 8P=P.
    # Divide Phi_7(1+t^8*x) by 7 before reducing modulo t^48.
    coeffs = [1, 3, 5, 5, 3, 1]
    cyclo = x**6 + sum(c*t**(8*i)*x**i for i,c in enumerate(coeffs))
    zeta = 1+t**8*hensel(cyclo, first_root(lambda z: z**6 == -1))
    scaled_x = sum((zeta**i+zeta**(-i))*point[0] for i,point in enumerate(points,1))
    scaled_y = points[0][1]*points[1][1]*points[2][1]
    return k, t, scaled_x, scaled_y


def certificate():
    k, t, X, Y = local_marking()
    def encode(z):
        return [int(z.polynomial()[i]) for i in (0,1)]
    def encoded_row(unit):
        return [encode(v) for v in evaluate_unit(unit)]

    basis = [1+t**n for n in DEPTHS]
    assert matrix(k, [evaluate_unit(u) for u in basis]).rank() == 5
    for i,u in enumerate(basis):
        for v in basis[:i+1]:
            assert evaluate_unit(u*v) == [a+b for a,b in zip(evaluate_unit(u),evaluate_unit(v))]
        assert not any(evaluate_unit(u**7))
    for n in (37,43,55):
        assert not any(evaluate_unit(1+t**n))

    # Global X and Y have valuations 6 and -9. The constants below are
    # lifted from the residue field by s -> sqrt(94) in the global field.
    xx = X.shift(-2)
    unit = (X**3 * Y**2).shift(-24)
    constant = unit[0]
    correction = (unit - constant)[6]/xx[6]
    remainder = unit - constant - correction*xx
    assert remainder.valuation() == 8
    uniformizer = ((X**3 * Y).shift(-15) / remainder)
    assert uniformizer.valuation() == 1 and uniformizer.prec() >= 32
    marked = [1+uniformizer**n for n in DEPTHS]
    assert matrix(k, [evaluate_unit(u) for u in marked]).rank() == 5
    return {"modulus_exponent": 32, "residue_field": "F7[s]/(s^2-3)",
            "raw_depths": [n for n in range(1,56) if n%6==1 and n%7],
            "finite_depths": [37,43,55], "test_depths": list(DEPTHS),
            "basis_rows": [encoded_row(u) for u in basis],
            "uniformizer": "w=X^3*Y/(X^3*Y^2-c-b*X)",
            "c": encode(constant), "b": encode(correction),
            "marked_inputs": "1+w^n for each test depth",
            "marked_rows": [encoded_row(u) for u in marked]}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
