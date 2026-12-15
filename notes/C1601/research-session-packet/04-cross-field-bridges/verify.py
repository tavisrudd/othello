from collections import Counter
from functools import reduce
from itertools import combinations, product
from math import comb, factorial
import json

import numpy as np
import sympy as sp


def icosahedral_checks():
    points = tuple(range(5)) + (None,)
    permutations = set()
    for a, b, c, d in product(range(5), repeat=4):
        if (a * d - b * c) % 5 != 1:
            continue
        values = []
        for x in points:
            numerator, denominator = (a, c) if x is None else (a * x + b, c * x + d)
            y = None if denominator % 5 == 0 else numerator * pow(denominator % 5, -1, 5) % 5
            values.append(points.index(y))
        permutations.add(tuple(values))
    assert len(permutations) == 60
    cycle_types = Counter()
    for permutation in permutations:
        remaining, lengths = set(range(6)), []
        while remaining:
            start = next(iter(remaining))
            x, length = start, 0
            while x in remaining:
                remaining.remove(x)
                length += 1
                x = permutation[x]
            lengths.append(length)
        cycle_types[tuple(sorted(lengths))] += 1
    assert cycle_types == {(1,) * 6: 1, (1, 1, 2, 2): 15, (3, 3): 20, (1, 5): 24}
    invariant_coefficients = [0] * 7
    for cycles, multiplicity in cycle_types.items():
        coefficients = [1] + [0] * 6
        for length in cycles:
            for degree in range(length, 7):
                coefficients[degree] += coefficients[degree - length]
        for degree in range(7):
            invariant_coefficients[degree] += multiplicity * (coefficients[degree] - (coefficients[degree - 1] if degree else 0))
    assert all(value % 60 == 0 for value in invariant_coefficients)
    invariant_coefficients = [value // 60 for value in invariant_coefficients]
    assert invariant_coefficients == [1, 0, 1, 2, 2, 4, 7]
    symmetric = [1] + [0] * 6
    for degree in range(2, 7):
        for total in range(degree, 7):
            symmetric[total] += symmetric[total - degree]
    assert symmetric[6] == 4

    variables = sp.symbols("x0:5")
    x = sp.Matrix([*variables, -sum(variables)])
    p2, p4 = sum(value**2 for value in x), sum(value**4 for value in x)
    projection = sp.eye(6) - sp.ones(6) / 6
    diagonal = sp.diag(*(value**2 - p2 / 6 for value in x))
    residual = x * x.T - p2 * projection / 5 - sp.Rational(3, 2) * projection * diagonal * projection
    assert sp.expand(sum(value**2 for value in residual) - sp.Rational(3, 2) * (sp.Rational(7, 10) * p2**2 - p4)) == 0
    assert sp.expand(sum((x[i]**2 - x[j]**2)**2 for i, j in combinations(range(6), 2)) - (6 * p4 - p2**2)) == 0
    for values, ratio in [([5, -1, -1, -1, -1, -1], sp.Rational(7, 10)), ([1, 1, 1, -1, -1, -1], sp.Rational(1, 6))]:
        assert sp.Rational(sum(value**4 for value in values), sum(value**2 for value in values)**2) == ratio

    triples = set(combinations(range(6), 3))
    orbit = {tuple(sorted(permutation[i] for i in (0, 1, 2))) for permutation in permutations}
    assert len(orbit) == len(triples - orbit) == 10
    cubic = sum(sp.prod(x[i] for i in triple) for triple in orbit) - sum(sp.prod(x[i] for i in triple) for triple in triples - orbit)
    swapped = cubic.xreplace({variables[0]: variables[1], variables[1]: variables[0]})
    assert sp.expand(cubic**2 - swapped**2) != 0
    conference = sp.zeros(6)
    for i in range(5):
        conference[i, 5] = conference[5, i] = 1
        for j in range(5):
            if i != j:
                conference[i, j] = 1 if (i - j) % 5 in (1, 4) else -1
    assert conference**2 == 5 * sp.eye(6)
    triangle = sum(conference[i, j] * conference[j, k] * conference[k, i] * x[i] * x[j] * x[k] for i, j, k in combinations(range(6), 3))
    diagonal_x = sp.diag(*x)
    h = (diagonal_x - conference * diagonal_x * conference / 5) / 2
    h2 = (h * h).applyfunc(sp.expand)
    h3 = (h2 * h).applyfunc(sp.expand)
    assert sp.expand(sp.trace(h2) / 6 - p2 / 10) == 0
    assert sp.expand(sum(value**2 for value in h2) / 6 - p2**2 / 150 - p4 / 30) == 0
    assert sp.expand(sum(value**2 for value in h3) / 6 + 3 * p2**3 / 2000 - 3 * p2 * p4 / 200 - triangle**2 / 500) == 0
    assert conference * h + h * conference == sp.zeros(6)
    return {"group_order": 60, "molien_degrees_0_to_6": invariant_coefficients, "symmetric_degree_6": 4, "quartic_sos": "symbolically exact", "conference_square": "not S6 invariant", "golden_hamiltonian_moments": "degrees 2, 4, 6 symbolically exact"}


def cubature_check():
    n, degree, weight = 8, 2, 4
    atoms = tuple(frozenset(indices) for indices in combinations(range(n), weight))
    monomials = tuple(frozenset(indices) for size in range(degree + 1) for indices in combinations(range(n), size))
    features = sp.Matrix([[int(monomial <= atom) for atom in atoms] for monomial in monomials])
    masses = sp.Matrix([sp.Rational(1, len(atoms))] * len(atoms))
    target = features * masses
    active = list(range(len(atoms)))
    while len(active) > len(monomials):
        direction = features[:, active].nullspace()[0]
        step = min(masses[index] / direction[j] for j, index in enumerate(active) if direction[j] > 0)
        for j, index in enumerate(active):
            masses[index] -= step * direction[j]
        active = [index for index in active if masses[index] != 0]
    assert features * masses == target
    assert sum(masses) == 1 and min(masses) >= 0
    assert all(len(atoms[index]) == weight for index in active)
    return {"initial_atoms": len(atoms), "remaining_atoms": len(active), "feature_bound": len(monomials), "preservation": "exact rational"}


def convolve(left, right):
    result = Counter()
    for i, a in left.items():
        for j, b in right.items():
            result[i + j] += a * b
    return dict(result)


def homometry_check():
    first, second = (0, 1, 4, 10, 12, 17), (0, 1, 8, 11, 13, 17)
    assert Counter(a - b for a in first for b in first) == Counter(a - b for a in second for b in second)
    assert first != second and tuple(sorted(17 - a for a in first)) != second
    laws = [{2 * value: sp.Rational(1, 6) for value in support} for support in (first, second)]
    degree = 5
    bases = [{j: sp.Rational(comb(degree, j), 2 ** (degree - 1)) for j in range(degree + 1) if j % 2 == parity} for parity in range(2)]
    pairs = [[convolve(base, law) for base in bases] for law in laws]
    for pair in pairs:
        for parity, law in enumerate(pair):
            assert sum(law.values()) == 1 and all(j % 2 == parity for j in law)
        differences = [sum(mass * j**r for j, mass in pair[0].items()) - sum(mass * j**r for j, mass in pair[1].items()) for r in range(degree + 1)]
        assert differences[:degree] == [0] * degree and differences[degree] != 0
    for parity in range(2):
        autocorrelations = [convolve(pair[parity], {-j: mass for j, mass in pair[parity].items()}) for pair in pairs]
        assert autocorrelations[0] == autocorrelations[1]
        assert pairs[0][parity] != pairs[1][parity]
    return {"homometric_atoms": 6, "matched_moment_degrees": list(range(degree)), "distance_witness_degree": degree, "charge_maximum": degree + 34, "survival_identity": "exact autocorrelation equality"}


def jet_check():
    z, x = sp.diag(1, -1), sp.Matrix([[0, 1], [1, 0]])
    identity = sp.eye(2)
    bell = sp.Matrix([1, 0, 0, 1]) / sp.sqrt(2)
    moments = []
    for second in (z, x):
        h = sp.kronecker_product(z, identity) + sp.kronecker_product(identity, second)
        moments.append((bell.T * h**2 * bell)[0])
        for degree in range(7):
            jet = sum((sp.kronecker_product(z**r, second**(degree - r)) / (factorial(r) * factorial(degree - r)) for r in range(degree + 1)), sp.zeros(4))
            assert sp.simplify((bell.T * jet * bell)[0] - (bell.T * h**degree * bell)[0] / factorial(degree)) == 0
    assert moments == [4, 2]
    return {"operator_jet_degrees_checked": 7, "orientation_counterexample_second_moments": moments}


def leakage_checks():
    rng = np.random.default_rng(4087)
    identity = np.eye(2, dtype=complex)
    paulis = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    v = np.zeros((16, 2), dtype=complex)
    v[[3, 12], 0] = 1 / np.sqrt(2)
    v[[0, 15], 1] = 1 / np.sqrt(2)
    p = v @ v.conj().T
    gate = reduce(np.kron, [np.diag(np.exp(-1j * np.pi * np.array([1, -1]) / 4))] * 4)
    for _ in range(50):
        factors = []
        for _ in range(4):
            coefficients = rng.normal(size=3)
            radius = np.linalg.norm(coefficients)
            factors.append(np.cos(radius) * identity - 1j * np.sin(radius) * np.einsum("i,ijk->jk", coefficients / radius, paulis))
        unitary = reduce(np.kron, factors)
        leakage = 1 - np.linalg.norm(v.conj().T @ unitary @ v, "fro")**2 / 2
        commutator = p @ unitary - unitary @ p
        assert abs(leakage - np.linalg.norm(commutator, "fro")**2 / 4) < 1e-12
        transformed = gate @ unitary @ gate
        assert abs(leakage - (1 - np.linalg.norm(v.conj().T @ transformed @ v, "fro")**2 / 2)) < 1e-12

    for _ in range(100):
        energies = rng.normal(size=9)
        masses = rng.dirichlet(np.ones(9))
        energies = (energies - masses @ energies) * rng.uniform(0.01, 1)
        moments = [masses @ energies**r for r in range(7)]
        survival = abs(masses @ np.exp(1j * energies))**2
        lower = max(0, np.sqrt(moments[2] + (moments[4] - moments[2]**2) / 4) - np.sqrt(moments[6]) / 6)**2
        assert 1 - survival + 1e-12 >= lower
    return {"commutator_and_translation_checks": 50, "sixth_moment_taylor_checks": 100}


def css_existence_check():
    bounds = {str(q): sp.Rational(2, q**39) * sum(comb(120, weight) * (q - 1)**weight for weight in range(1, 7)) for q in (2, 3)}
    assert all(0 < bound < 1 for bound in bounds.values())
    n = sp.symbols("n", positive=True)
    ratio = (9 * n + 45 * n * (n - 1) + 15 * n * (n - 1) * (n - 2)) / n**3
    assert sp.simplify(ratio - (15 - 6 / n**2)) == 0
    return {"sites": 120, "logical_coordinates_per_field": 40, "union_bounds": {q: float(bound) for q, bound in bounds.items()}, "sixth_ratio": "15 - 6/n^2"}


def main():
    results = {"icosahedral": icosahedral_checks(), "cubature": cubature_check(), "homometry": homometry_check(), "composition": jet_check(), "leakage": leakage_checks(), "css_existence": css_existence_check()}
    print(json.dumps(results, indent=2, default=str))


if __name__ == "__main__":
    main()
