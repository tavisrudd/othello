"""Build and square the two tame 47-type projectors on ordered projective lines."""

import argparse
import hashlib
import json
from itertools import permutations
from pathlib import Path

from sage.all import GF, PolynomialRing

HERE = Path(__file__).resolve().parent
P = 47
INF = P
BASE = (INF, 0)
DENOMINATOR = P * (P + 1)
# Values of zeta_12^j + zeta_12^(-j) in the basis (1, sqrt(3)).
COSINES = [(2, 0), (0, 1), (1, 0), (0, 0), (-1, 0), (0, -1),
           (-2, 0), (0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)]


def section(pair):
    """Columns sending infinity and zero to the two given lines."""
    a, b = pair
    return (1 if a == INF else a, 1 if b == INF else b,
            int(a != INF), int(b != INF))


def action(matrix, x):
    a, b, c, d = matrix
    numerator, denominator = (a, c) if x == INF else (a*x+b, c*x+d)
    return numerator * pow(denominator, -1, P) % P if denominator % P else INF


def tame_projector():
    raw = (HERE / 'fricke_seed_heegner_phases.json').read_bytes()
    data = json.loads(raw)['local_characters']['47']
    base = GF(P)
    modulus = PolynomialRing(base, 'x')(data['residue_polynomial_increasing'])
    field = base.extension(modulus, 'u')
    generator = field(data['residue_generator'])
    assert generator.multiplicative_order() == P**2-1
    elliptic = {}
    for j in range(1, P+1):
        root = generator**j
        ratio = int(root.trace()**2 / root.norm())
        a, b = COSINES[j % 12]
        assert elliptic.setdefault(ratio, (-a, -b)) == (-a, -b)

    def character(matrix):
        a, b, c, d = matrix
        trace, det = (a+d) % P, (a*d-b*c) % P
        discr = (trace**2-4*det) % P
        if discr == 0:
            scalar = b % P == c % P == 0 and (a-d) % P == 0
            return (P-1 if scalar else -1, 0)
        if pow(discr, (P-1)//2, P) == 1:
            return (0, 0)
        return elliptic[trace**2 * pow(det, -1, P) % P]

    pairs = list(permutations(range(P+1), 2))
    column = {}
    records = []
    for pair in pairs:
        if pair in column:
            continue
        a, b, c, d = section(pair)
        values = [character((a*i, b, c*i, d)) for i in range(1, P)]
        coeffs = tuple(map(sum, zip(*values)))
        orbit = {tuple(action((i, 0, 0, 1), x) for x in pair) for i in range(1, P)}
        for element in orbit:
            column[element] = coeffs
        records.append({'pair': list(pair), 'size': len(orbit), 'numerator': list(coeffs)})

    assert len(column) == DENOMINATOR and len(records) == 51
    assert column[BASE] == (46, 0)
    assert all(column[y, x] == (-a, -b) for (x, y), (a, b) in column.items())
    inverses = {}
    for pair in pairs:
        a, b, c, d = section(pair)
        inverses[pair] = [action((d, -b, -c, a), z) for z in range(P+1)]
    # Equivariance reduces a full matrix product to these 51 entries.
    for row in records:
        x1, x2 = row['pair']
        same_a = same_b = cross_a = cross_b = 0
        for y, (u, v) in column.items():
            s = inverses[y]
            a, b = column[s[x1], s[x2]]
            same_a += a*u + 3*b*v
            same_b += a*v + b*u
            cross_a += a*u - 3*b*v
            cross_b += b*u - a*v
        assert (same_a, same_b) == tuple(DENOMINATOR*z for z in row['numerator'])
        assert (cross_a, cross_b) == (0, 0)
    assert all(sum(column[x, y][i] for y in range(P+1) if x != y) == 0
               for x in range(P+1) for i in range(2))
    # The trace on a Frobenius-stable midpoint equals the finite type character there.
    assert character((0, -349, 1, 0)) == (0, 0)
    return {
        'phase_input_sha256': hashlib.sha256(raw).hexdigest(),
        'positive_negative_embedding_exponents': data['selected_mu_generator_exponents_mod_12'],
        'column_convention': 'base (infinity,0); infinity=47; T-orbits under simultaneous scaling',
        'numerator_basis': ['1', 'sqrt(3)'], 'exponent_for_displayed_column': 1,
        'other_column': 'negate the sqrt(3) coefficient', 'denominator': DENOMINATOR,
        'rank_per_type': 46, 'orbit_rows': records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    raw = (json.dumps(tame_projector(), indent=2, sort_keys=True) + '\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('47-type projector certificate differs from replay')
        print('47-type projectors verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
