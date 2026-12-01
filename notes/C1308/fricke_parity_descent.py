"""Check the local parity tests and the descended seven-torsion line field."""
import json
from itertools import product

from sage.all import GF, NumberField, PolynomialRing, QQ, QuadraticField, ZZ, pari

from fricke_cycle_pair import fricke_map, parameter, velu_quotient
from fricke_descent_signs import example


def reductions_at_seven():
    x = PolynomialRing(GF(7), "x").gen()
    field = GF(49, "a", modulus=x**2 - 3)
    a = field.gen()
    counts = {}
    seen = set()
    for t in [*range(7), None]:
        fraction = -1 if t is None else (1 + t*a) / (1 - t*a)
        u = (-11 + a)*fraction
        assert u**8 == field(27)
        seen.add(u)
        curve = velu_quotient(parameter(u)).codomain()
        A, B = curve.a4(), curve.a6()
        squares = {y*y for y in field if y}
        n = 1
        for x in field:
            rhs = x**3 + A*x + B
            n += 1 if not rhs else 2 * (rhs in squares)
        assert n == curve.cardinality()
        counts[str(t) if t is not None else "infinity"] = n
    assert len(seen) == 8
    return counts


def norm_modulo_eight():
    # Pairs are coefficients of 1 and sqrt(94).
    def multiply(x, y):
        a, b = x
        c, d = y
        return ((a*c + 94*b*d) % 8, (a*d + b*c) % 8)

    squares = {multiply(z, z) for z in product(range(8), repeat=2)}
    target = (-1034 % 8, 121 % 8)
    n_times_squares = {multiply((95, -1), z) for z in squares}
    candidates = {((target[0] + c) % 8, (target[1] + d) % 8)
                  for c, d in n_times_squares}
    assert squares.isdisjoint(candidates)
    return {"target": target, "squares": sorted(squares),
            "target_plus_n_times_squares": sorted(candidates)}


def trace_at_31(t):
    p = 31
    field = GF(p)
    a = field(1)
    assert a*a == field(94)
    u = (-11 + a)*(1 + t*a)/(1 - t*a)
    trace = int(velu_quotient(parameter(u)).codomain().trace_of_frobenius())
    trace_fifth = trace**5 - 4*p*trace**3 + 3*p**2*trace
    return [trace, (trace_fifth * pow(p, -2, 7)) % 7]


def seed_line_field():
    field = QuadraticField(94, "a")
    u = -11 + field.gen()
    v = u.galois_conjugate()
    source, conjugate = [velu_quotient(parameter(t)) for t in (u, v)]
    curve = source.codomain()
    transport = fricke_map(v, conjugate, source).x_rational_map()
    polys = PolynomialRing(field, "x")
    algebra = polys.quotient(polys(curve.division_polynomial(7)).monic(), "X")

    def evaluate(rational_map, x):
        return polys(rational_map.numerator())(x) / polys(rational_map.denominator())(x)

    line_sum = algebra(0)
    for i in (1, 2, 3):
        x = evaluate(curve.scalar_multiplication(i).x_rational_map(), algebra.gen())
        line_sum += x + evaluate(transport, x)
    raw = line_sum.minpoly()
    assert raw.degree() == 8 and all(c in QQ for c in raw)
    rational_polys = PolynomialRing(QQ, "x")
    raw = rational_polys(raw.list())
    reduced, image = pari(raw).polredbest(1)
    assert pari(raw).subst("x", image) == 0
    reduced = rational_polys(reduced)
    assert reduced.is_irreducible()
    octic = NumberField(reduced, "b")
    bad = (2, 7, 11, 47, 349)
    return {"polynomial_ascending": [int(c) for c in reduced],
            "discriminant": int(octic.discriminant()),
            "discriminant_factors": [[int(p), int(e)] for p, e in
                                     abs(ZZ(octic.discriminant())).factor()],
            "signature": list(map(int, octic.signature())),
            "local_e_f": {p: sorted([int(q.ramification_index()),
                                     int(q.residue_class_degree())]
                                    for q in octic.primes_above(p)) for p in bad}}


if __name__ == "__main__":
    sign_data = example(115)
    assert sign_data["global_sym5_sign"] == 1
    traces = {t: trace_at_31(t) for t in (115, -230)}
    assert traces[115][1] != traces[-230][1]
    print(json.dumps({"point_counts_over_F49": reductions_at_seven(),
                      "dyadic_seed_norm_obstruction": norm_modulo_eight(),
                      "ordinary_positive_fibre": sign_data,
                      "traces_at_31": traces, "seed_line_field": seed_line_field()},
                     indent=2, sort_keys=True))
