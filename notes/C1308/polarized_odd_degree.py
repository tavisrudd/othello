"""Exact lattice mass certificate and prime-level gluing counts for the twist."""

import json
from itertools import combinations, product
from math import factorial

from sage.all import (
    EllipticCurve, QQ, ZZ, block_diagonal_matrix, identity_matrix, matrix, pari,
)
from sage.quadratic_forms.genera.genus import Genus, genera


def division_data():
    curves = [EllipticCurve(QQ, [-189, -999]), EllipticCurve(QQ, [-9, 9])]
    assert any(phi.codomain().is_isomorphic(curves[1])
               for phi in curves[0].isogenies_prime_degree(3))
    data = []
    for curve in curves:
        factors = curve.division_polynomial(3).factor()
        assert [(f.degree(), e) for f, e in factors] == [(1, 1), (3, 1)]
        data.append({"j": int(curve.j_invariant()),
                     "monic_3_division_factors": [
                         [int(a) for a in f.monic().list()] for f, _ in factors]})
    assert curves[0].division_polynomial(2, two_torsion_multiplicity=2).is_irreducible()
    return data


def candidate_classes():
    root = matrix(ZZ, [[2, -1], [-1, 2]])
    classes = []
    for h in range(3):
        for j in range(6 - 2*h):
            i = 5 - j - 2*h
            blocks = ([identity_matrix(ZZ, 1)] * i + [matrix(ZZ, [[3]])] * j
                      + [root] * h)
            gram = block_diagonal_matrix(blocks)
            assert gram.elementary_divisors() == [1]*(5-j-h) + [3]*(j+h)
            order = 2**(i+j) * factorial(i) * factorial(j) * 12**h * factorial(h)
            assert int(pari(gram).qfauto()[0]) == order
            assert int(pari(gram).qfminim(1)[0]) == 2*i
            classes.append((j+h, Genus(gram), (i, j, h), order))
    return classes


def lattice_masses():
    candidates = candidate_classes()
    rows = []
    seen = set()
    for k in range(6):
        for genus in genera((5, 0), 3**k, max_scale=3):
            members = sorted((counts, order) for exponent, g, counts, order in candidates
                             if exponent == k and g == genus)
            assert members
            assert len({counts[0] for counts, _ in members}) == len(members)
            assert sum(QQ(1)/order for _, order in members) == genus.mass()
            for counts, _ in members:
                assert counts not in seen
                seen.add(counts)
            rows.append({"exponent": k, "mass": str(genus.mass()),
                         "classes": [{"one_three_A2": list(counts), "isometries": order}
                                     for counts, order in members]})
    assert len(rows) == 10 and len(seen) == len(candidates) == 12
    return sorted(rows, key=lambda row: (row["exponent"], row["mass"]))


def subspaces_with_dual(n):
    for rank in range(n+1):
        for pivots in combinations(range(n), rank):
            free = [j for j in range(n) if j not in pivots]
            entries = [(i, j) for i, p in enumerate(pivots) for j in free if j > p]
            for coefficients in product(range(3), repeat=len(entries)):
                basis = [[int(j == p) for j in range(n)] for p in pivots]
                for (i, j), value in zip(entries, coefficients):
                    basis[i][j] = value
                dual = []
                for f in free:
                    v = [int(j == f) for j in range(n)]
                    for i, p in enumerate(pivots):
                        v[p] = -basis[i][f] % 3
                    dual.append(v)
                yield basis, dual


def isotropic_projection(basis, coords):
    return all(sum(v[j]*w[j] for j in coords) % 3 == 0
               for i, v in enumerate(basis) for w in basis[i:])


def prime_level():
    counts = [dict() for _ in range(6)]
    space_count = 0
    for basis, dual in subspaces_with_dual(5):
        space_count += 1
        for m, row in enumerate(counts):
            if not (isotropic_projection(basis, range(m, 5))
                    and isotropic_projection(dual, range(m))):
                continue
            split = sum(all(v[i] == 0 for v in basis) or all(v[i] == 0 for v in dual)
                        for i in range(5))
            assert split >= 1
            row[split] = row.get(split, 0) + 1
    assert space_count == 2664
    assert [sum(row.values()) for row in counts] == [81, 25, 5, 5, 25, 81]
    return [{"copies_of_T": m, "kernels_by_number_of_split_coordinates": row}
            for m, row in enumerate(counts)]


if __name__ == "__main__":
    print(json.dumps({"schema": 1, "curves": division_data(),
                      "lattice_genera": lattice_masses(),
                      "level_three": prime_level()}, sort_keys=True, indent=2))
