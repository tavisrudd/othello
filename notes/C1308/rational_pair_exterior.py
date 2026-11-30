"""Recover the 176c2 graph evaluations from mixed two-forms and fixed-line logs."""
import json
from fractions import Fraction
from itertools import combinations, product
from math import prod
from pathlib import Path

from sage.all import GF, identity_matrix, matrix, vector

PAIRS = list(combinations(range(5), 2))
TRIPLES = list(combinations(range(5), 3))
IDENTITY = tuple(range(6))


def compose(a, b):
    return tuple(a[i] for i in b)


def inverse(g):
    return tuple(g.index(i) for i in IDENTITY)


def marking_group():
    """Act on the six marked positions by fractional linear transformations."""
    labels = (None, 0, 1, 4, 2, 3)
    group = set()
    for a, b, c, d in product(range(5), repeat=4):
        if (a*d - b*c) % 5 != 1:
            continue
        permutation = []
        for point in labels:
            num, den = (a, c) if point is None else (a*point + b, c*point + d)
            image = num*pow(den, -1, 5) % 5 if den % 5 else None
            permutation.append(labels.index(image))
        group.add(tuple(permutation))
    assert len(group) == 60
    return sorted(group)


def central_coefficient(g, h, field):
    perm = compose(inverse(g), h)
    fixed = sum(i == j for i, j in enumerate(perm))
    return int(perm == IDENTITY) - (1 + 5*(fixed - 1))/field(60)


def observed_rows(group, classes, field):
    """Recover each star by relabeling the five edges at a class representative."""
    sums = {IDENTITY: [0]*5}
    for row in classes:
        representative = tuple(row['permutation'])
        logs = row['logs'] + [0]
        for g in group:
            back = inverse(g)
            index = compose(g, compose(representative, back))
            values = [field(logs[back[i]] - logs[back[5]]) for i in range(5)]
            assert sums.setdefault(index, values) == values
    return matrix(field, [sums[g] for g in group])


def exterior_probe(g, p, gram_inverse):
    """Prepend each x_i to the divided exterior square of the mixed two-form."""
    back = inverse(g)
    action = matrix(gram_inverse.base_ring(), 5, 5, lambda i, j: int(back[j] == i) - int(back[5] == i))
    mixed = p*gram_inverse*action.T + action*gram_inverse
    # Moving the first y past the second x negates the corresponding minor.
    square = {(ab, cd): -mixed.matrix_from_rows_and_columns(ab, cd).det()
              for ab in PAIRS for cd in PAIRS}
    row = []
    for i in range(5):
        for triple in TRIPLES:
            pair = tuple(j for j in triple if j != i)
            for cd in PAIRS:
                row.append(0 if i not in triple else (-1)**triple.index(i)*square[pair, cd])
    return row


def shuffle(triple, pair):
    if set(triple).intersection(pair):
        return 0
    return (-1)**sum(i > j for i in triple for j in pair)


def local_logs(p, markings, reference_key, ell=7):
    field = GF(ell)
    group = marking_group()
    central = matrix(field, [[central_coefficient(g, h, field) for h in group] for g in group])
    gram_inverse = (identity_matrix(field, 5) + matrix(field, 5, 5, [1]*25)).inverse()
    probes = matrix(field, [exterior_probe(g, p, gram_inverse) for g in group])
    # Flatten the marking and terminal-edge indices, retaining all 100 cup coordinates.
    exterior = matrix(field, 300, 100, (central*probes).list())
    graph = vector(field, [field(p-1)**2/10*shuffle(triple, pair)
                           for triple in TRIPLES for pair in PAIRS])
    dual = exterior.transpose().solve_right(graph)
    assert dual*exterior == graph
    results = []
    for marking in markings:
        observations = vector(field, (central*observed_rows(group, marking['classes'], field)).list())
        assert exterior*exterior.solve_right(observations) == observations
        value = int(8*dual.dot_product(observations))
        assert value == marking[reference_key]
        results.append({'s': marking['s'], f'root_log_mod_{ell}': value})
    return {'p': p, 'rank_on_100_coordinates': int(exterior.rank()), 'markings': results}


def torsion_test():
    p = 5
    points = 1 + sum((y*y - (x**3 - x*x - 77*x + 289)) % p == 0
                     for x, y in product(range(p), repeat=2))
    trace = 1 + p - points
    # Compute alpha^n + beta^n using the elliptic Frobenius polynomial.
    powers = [2, trace]
    for _ in range(2, 6):
        powers.append(trace*powers[-1] - p*powers[-2])
    # The eigenvalue paired with p^(i-2) alpha^(5-2i) has product p with it.
    determinant = prod(1 + p - Fraction(p)**(i-2)*powers[5-2*i] for i in range(3))
    residue = determinant.numerator*pow(determinant.denominator, -1, 7) % 7
    assert residue == 1
    return {'p': p, 'trace': trace, 'determinant': str(determinant), 'mod_7': residue}


def main():
    path = Path(__file__).resolve().parent
    at23 = json.loads((path / 'twist_fixed_lines.json').read_text())
    at97 = json.loads((path / 'rational_pair_97.json').read_text())
    first = [m for m in at23['tests'] if m['p'] == 23]
    assert sorted(m['s'] for m in first) == [-9, -3, 3, 9]
    assert sorted(m['s'] for m in at97['markings']) == [-38, 38]
    rows = [local_logs(23, first, 'shadow_log_mod_ell'),
            local_logs(97, at97['markings'], 'root_log_mod_7')]
    print(json.dumps({'torsion_test': torsion_test(), 'graph_checks': rows}, indent=2))


if __name__ == '__main__':
    main()
