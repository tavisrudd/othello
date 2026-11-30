"""Local and Galois data for rational traces on the minus-nineteen twist."""
import json
from collections import Counter

from sage.all import EllipticCurve, GF, PolynomialRing, QQ
from sage.schemes.elliptic_curves.mod_poly import classical_modular_polynomial


def residue_coordinates(element):
    coordinates = element.polynomial().list()
    return [int(coordinates[i]) if i < len(coordinates) else 0 for i in range(2)]


def pencil(z):
    for name, linear, quadratic, denominator in [
        ("root", z + 3, z*z + 18*z - 27, z),
        ("quotient", z + 243, z*z - 486*z - 19683, z**3),
    ]:
        a = -27*(z-5)**2*(z+27)*linear
        b = 54*(z-5)**3*(z+27)*quadratic
        yield name, (z+27)*linear**3, denominator, a, b


def pencil_checks():
    ring = PolynomialRing(QQ, 'z')
    z = ring.gen()
    J = PolynomialRing(QQ, 'J').gen()
    v = PolynomialRing(J.parent(), 'v').gen()
    for name, numerator, denominator, a, b in pencil(z):
        exponent = 1 if name == 'root' else 3
        assert -16*(4*a**3 + 27*b**2) == 6**12*z**exponent*(z+27)**2*(z-5)**6
        assert (1728*4*a**3)*denominator == (4*a**3 + 27*b**2)*numerator
        eq = numerator(v) - J*denominator(v)
        discriminant = eq.discriminant()
        assert discriminant == -27*J**2*(J-1728)**2 * (1 if name == 'root' else 3**36)


def ordinary_fibre(curve):
    red = curve.reduction(19)
    assert red.trace_of_frobenius() == -4
    roots = sorted(int(r) for r, _ in red.division_polynomial(2).roots())
    assert len(roots) == 3
    over_q = [sorted(int(h.degree()) for h, _ in curve.division_polynomial(n).factor())
              for n in (2, 3)]
    assert over_q == [[3], [1, 3]]
    neighbours = curve.isogenies_prime_degree(3)
    assert len(neighbours) == 1
    return {'j': int(curve.j_invariant()), 'j_mod_19': int(red.j_invariant()),
            'trace_at_19': -4, 'two_torsion_x_mod_19': roots,
            'division_factor_degrees_over_Q': over_q,
            'rational_3_neighbour_j': int(neighbours[0].codomain().j_invariant())}


def outgoing_kernels(curve, field, exit_j):
    local = curve.change_ring(field)
    start = local.j_invariant()
    assert curve.ap(359) == 0 and start not in (0, field(1728), exit_j)
    factors = local.division_polynomial(19).factor()
    assert len(factors) == 20
    targets = []
    for h, multiplicity in factors:
        assert multiplicity == 1 and h.degree() == 9
        isogeny = local.isogeny(h.monic())
        assert isogeny.degree() == 19
        targets.append(isogeny.codomain().j_invariant())
    counts = Counter(targets)
    # Multiplicities in the modular polynomial count the same cyclic kernels.
    y = PolynomialRing(field, 'y').gen()
    assert counts == dict(classical_modular_polynomial(19)(start, y).roots())
    assert counts[start] == 2 and counts[exit_j] == 1
    return {'j': int(curve.j_invariant()), 'j_mod_359': int(start),
            'self_kernels': counts[start], 'exit_kernels': counts[exit_j]}


def exit_fibres(field, exit_j):
    z = PolynomialRing(field, 'z').gen()
    _, numerator, denominator, a, b = list(pencil(z))[1]
    roots = (numerator - exit_j*denominator).roots()
    assert len(roots) == 4 and all(e == 1 for _, e in roots)
    rows = []
    for t, _ in roots:
        curve = EllipticCurve(field, [a(t), b(t)])
        assert curve.j_invariant() == exit_j and curve.trace_of_frobenius() == 718
        point = curve.lift_x(field.zero())
        assert 358*point == curve(0) and 360*point != curve(0)
        # Use the lexicographically smaller y to fix the sign of this witness.
        ys = min(residue_coordinates(point[1]), residue_coordinates(-point[1]))
        rows.append({'z': residue_coordinates(t), 'trace': 718, 'witness_x': 0, 'witness_y': ys})
    return sorted(rows, key=lambda row: row['z'])


def main():
    pencil_checks()
    curves = [EllipticCurve(QQ, [-189, -999]), EllipticCurve(QQ, [-9, 9])]
    assert curves[0].conductor() == 324 and not curves[0].has_cm()
    exceptions = curves[0].galois_representation().non_surjective()
    assert exceptions == [2, 3]
    ordinary = [ordinary_fibre(curve) for curve in curves]
    assert [row['j_mod_19'] for row in ordinary] == [5, 15]
    assert [row['rational_3_neighbour_j'] for row in ordinary] == [6912, 790272]
    assert all((x*x-x+4) % 9 for x in range(9))
    t = PolynomialRing(GF(359), 't').gen()
    field = GF(359**2, name='v', modulus=t*t-t+7)
    exit_j = 73*field.gen() + 313
    result = {'possible_nonsurjective_primes': list(map(int, exceptions)),
              'ordinary_reductions': ordinary, 'quadratic_field_modulus': [7, -1, 1],
              'exit_j': residue_coordinates(exit_j),
              'degree_19_kernels': [outgoing_kernels(curve, field, exit_j) for curve in curves],
              'quotient_pencil_over_exit': exit_fibres(field, exit_j)}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
