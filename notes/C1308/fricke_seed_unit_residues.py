"""Compute local coordinates in the marked field's exact maximal-order basis.

The exported basis is intentionally external to the repository.  This kernel
constructs q from the certified saturation witnesses, verifies that 1, sqrt(94)
form a residue-field basis and that q has the expected single-prime filtration,
and expresses supplied integral maximal-order coordinate vectors modulo 7.
It constructs a tame eigenparameter t by averaging under an explicit cyclic
automorphism.  It tests the tame inertia component modulo seventh powers and t^32. This
equals the theta vanishing test for integral inputs and F7 combinations:
the two extensions of the inertia character are coefficient conjugates. It
does not cover arbitrary F49-linear combinations, global virtual-unit status,
the moment condition, or a characteristic-zero lift.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import GF, QQ, ZZ, PolynomialRing, matrix, pari, vector
from fricke_seed_product_order import BASE_DEGREE, DEGREE, field_data

HERE = Path(__file__).resolve().parent


def run(basis_path, vectors):
    marked = json.loads((HERE / 'fricke_seed_marked_field.json').read_text())
    certificate = json.loads((HERE / 'fricke_seed_maximal_order.json').read_text())
    raw = basis_path.read_bytes()
    if sha256(raw).hexdigest() != certificate['basis_sha256']:
        raise ValueError('maximal-order basis hash mismatch')
    basis = matrix(QQ, [[QQ(x) for x in row] for row in json.loads(raw)])
    assert basis.dimensions() == (DEGREE, DEGREE)
    pari.allocatemem(100_000_000, 700_000_000, silent=True)
    _, _, base, orders, _, _ = field_data(marked)
    witnesses = certificate['saturation']['7']['subfield_coordinates']
    factors = [[sum(ZZ(c)*row[j] for c, row in zip(coords, order))
                for j in range(len(order[0]))]
               for coords, order in zip(witnesses, orders)]
    q = [a*b/7 for a in factors[0] for b in factors[1]]
    roots = base(94).sqrt(all=True)
    assert len(roots) == 2
    a = roots[0]
    assert a*a == 94
    # Coefficients are ordered as y^i x^j z^k, with i<2 and j<3.
    R = PolynomialRing(base, 'x')
    cubic = R([base(row) for row in marked['cubic_over_KH']] + [1])
    C = R.quotient(cubic, 'xbar')
    S = PolynomialRing(C, 'y')
    quadratic = S([C(base(row) if row else 0) for row in marked['quadratic_over_KH']] + [1])
    T = S.quotient(quadratic, 'ybar')

    def element(row):
        return T([C(row[i*3:(i+1)*3]) for i in range(2)])

    def coords(value):
        return vector(QQ, [c for y in value.lift().padded_list(2)
                           for x in y.lift().padded_list(3)
                           for c in list(x.vector())])

    q_element = element(q)
    a_element = T(a)
    # Exact matrix conversion proves the elements are integral before reduction.
    inverse = basis.inverse()
    q_matrix = matrix(QQ, [coords(element([base(row[j:j+16])
                         for j in range(0, DEGREE, 16)]) * q_element) * inverse
                         for row in basis.rows()])
    a_matrix = matrix(QQ, [coords(element([base(row[j:j+16])
                         for j in range(0, DEGREE, 16)]) * a_element) * inverse
                         for row in basis.rows()])
    assert q_matrix.denominator() == a_matrix.denominator() == 1
    finite = GF(7)
    q_matrix, a_matrix = q_matrix.change_ring(finite), a_matrix.change_ring(finite)
    one_power = vector(QQ, [1] + [0]*(DEGREE-1)) * inverse
    assert one_power.denominator() == 1
    one = one_power.change_ring(finite)
    rows = []
    current = one
    for _ in range(48):
        rows.extend((current, current*a_matrix))
        current *= q_matrix
    assert not current
    coordinates = matrix(finite, rows)
    assert coordinates.rank() == DEGREE
    assert a_matrix*a_matrix == finite(94)*matrix.identity(finite, DEGREE)
    # The relative cubic is cyclic: its discriminant is a square in KH.
    disc_roots = base(cubic.discriminant()).sqrt(all=True)
    assert len(disc_roots) == 2
    x = C.gen()
    other_x = (-C(cubic[2]) - x + C(disc_roots[0]) / C(cubic.derivative()(x))) / 2
    assert cubic(other_x) == 0 and other_x != x
    y = T.gen()
    other_y = -y - T(C(quadratic[1]))
    assert quadratic(other_y) == 0

    def apply_g(value):
        parts = value.lift().padded_list(2)
        return sum(T(C(part.lift()(other_x))) * other_y**i
                   for i, part in enumerate(parts))

    # Calculate the tame eigenparameter in the entire residue algebra O/7.
    orbit = []
    value = q_element
    for _ in range(6):
        row = coords(value) * inverse
        assert row.denominator() == 1
        orbit.append(row.change_ring(finite))
        value = apply_g(value)
    assert value == q_element
    linear = orbit[1] * coordinates.inverse()
    assert not linear[:2] and any(linear[2:4])
    d = finite.extension(PolynomialRing(finite, 'u')([-finite(94), 0, 1]), 'abar').gen()
    residue_scale = linear[2] + linear[3]*d
    assert residue_scale == 5 and residue_scale**6 == 1 and residue_scale**3 != 1
    # The first two powers of a represent the actual embedded residue field.
    t = vector(finite, DEGREE)
    g_t = vector(finite, DEGREE)
    for j, row in enumerate(orbit):
        coefficient = (residue_scale**(-j)).polynomial().list()
        coefficient += [finite(0)] * (2-len(coefficient))
        factor = coefficient[0]*matrix.identity(finite, DEGREE) + coefficient[1]*a_matrix
        t += (row * factor) / finite(6)
        g_t += (orbit[(j+1) % 6] * factor) / finite(6)
    scale = residue_scale.polynomial().list()
    scale += [finite(0)] * (2-len(scale))
    assert g_t == t * (scale[0]*matrix.identity(finite, DEGREE) + scale[1]*a_matrix)
    # Multiplication in O/7 from the q-adic coefficients: q and a commute.
    t_expansion = t * coordinates.inverse()
    t_matrix = matrix(finite, DEGREE)
    q_power = matrix.identity(finite, DEGREE)
    for j in range(48):
        t_matrix += q_power * (t_expansion[2*j]*matrix.identity(finite, DEGREE)
                               + t_expansion[2*j+1]*a_matrix)
        q_power *= q_matrix
    t_rows = []
    current = one
    for _ in range(48):
        t_rows.extend((current, current*a_matrix))
        current *= t_matrix
    t_coordinates = matrix(finite, t_rows)
    assert t_coordinates.rank() == DEGREE and not current
    series_ring = PolynomialRing(residue_scale.parent(), 'T')
    Tvar = series_ring.gen()
    modulus = Tvar**32
    result = []
    for entries in vectors:
        if len(entries) != DEGREE or any(ZZ(x) != x for x in entries):
            raise ValueError('each input must have 96 integral basis coordinates')
        coeffs = vector(finite, entries) * coordinates.inverse()
        assert coeffs * coordinates == vector(finite, entries)
        tame_coeffs = vector(finite, entries) * t_coordinates.inverse()
        assert tame_coeffs * t_coordinates == vector(finite, entries)
        pairs = [[int(tame_coeffs[2*i]), int(tame_coeffs[2*i+1])] for i in range(48)]
        coefficients = [residue_scale.parent()(pair[0]) + pair[1]*d for pair in pairs[:32]]
        if not coefficients[0]:
            result.append({'unit': False, 't_coefficients': pairs})
            continue
        normalized = [c / coefficients[0] for c in coefficients]
        projection = series_ring.one()
        for j in range(6):
            acted = series_ring([c * residue_scale**(j*n) for n, c in enumerate(normalized)])
            exponent = int(finite(6) * finite(5)**(-j))
            projection = (projection * acted**exponent) % modulus
        # Successively clear each coefficient. Factors at indices divisible by 7
        # are seventh powers, so the first other nonzero index is an obstruction.
        reduced = projection
        obstruction = None
        for n in range(1, 32):
            coefficient = reduced[n]
            if coefficient:
                if n % 7 and obstruction is None:
                    obstruction = n
                reduced = (reduced * (series_ring.one() + coefficient*Tvar**n).inverse_mod(modulus)) % modulus
        assert obstruction is None or obstruction in (1, 13, 19, 25, 31)
        result.append({'unit': True, 't_coefficients': pairs,
                       'inertia_congruence_mod_t32': obstruction is None,
                       'first_obstruction_depth': obstruction})
    return {'schema': 1, 'basis_sha256': certificate['basis_sha256'],
            'sqrt94_choice': [str(c) for c in a.vector()],
            'uniformizer_nilpotence': 48, 'coordinate_rank': DEGREE,
            'marked_field_sha256': sha256((HERE / 'fricke_seed_marked_field.json').read_bytes()).hexdigest(),
            'tame_scale': [int(c) for c in residue_scale.polynomial().list()],
            't_coefficients': result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('basis', type=Path)
    parser.add_argument('vectors', type=Path, nargs='?', help='JSON list of integral coordinate vectors')
    parser.add_argument('--check', action='store_true', help='replay the three-vector certificate')
    args = parser.parse_args()
    if args.check or args.vectors is None:
        inputs = [[1] + [0]*95, [2] + [0]*95, [1] + [0]*69 + [1] + [0]*25]
    else:
        inputs = json.loads(args.vectors.read_text())
    output = json.dumps(run(args.basis, inputs), sort_keys=True, separators=(',', ':')) + '\n'
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_text():
            raise SystemExit('Local coordinate certificate differs from replay')
        print('Local coordinate certificate verified')
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
