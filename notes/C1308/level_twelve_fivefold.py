"""A stable gluing and an exact indecomposability certificate for its polarization."""

import json
from itertools import combinations_with_replacement
from math import isqrt, prod

from sage.all import (
    GF, QQ, ZZ, block_diagonal_matrix, block_matrix, diagonal_matrix,
    identity_matrix, matrix, pari, vector, zero_matrix,
)


def row_lattice(rows):
    values = matrix(QQ, rows)
    denominator = values.denominator()
    basis = matrix(ZZ, denominator * values).hermite_form(include_zero_rows=False)
    return basis / denominator


def elliptic_action(operator, row):
    return vector(ZZ, (operator * matrix(ZZ, 2, 5, list(row))).list())


def glued_lattice(code):
    base = identity_matrix(ZZ, 10)
    identity = identity_matrix(ZZ, 2)
    omega = matrix(ZZ, [[0, 1], [1, 1]])
    blocks = [identity, identity, omega, omega, 0*identity]
    lifts = matrix(ZZ, [[block[s, h] for s in range(2) for block in blocks]
                        for h in range(2)])
    axes = identity_matrix(ZZ, 5)
    zero = zero_matrix(ZZ, 5)
    pairing = block_matrix([[zero, axes], [-axes, zero]])

    mod_two = (lifts * pairing).change_ring(GF(2))
    annihilator = mod_two.right_kernel().basis_matrix().change_ring(ZZ)
    four = list(lifts.rows()) + list((2 * annihilator).rows())
    local = row_lattice(four + list((4*base).rows()))
    assert local.det() == 4**5
    assert all(a % 4 == 0 for a in (local * pairing * local.T).list())
    units = [omega]
    for entry in range(4):
        unit = matrix(ZZ, 2, 2, [int(k == entry) for k in range(4)])
        units.append(identity + 2*unit)
    for unit in units:
        assert unit.det() % 2 == 1
        assert all((elliptic_action(unit, v)*local.inverse()).denominator() == 1
                   for v in local.rows())

    assert code * code.T == 0
    three = []
    for half, space in enumerate([code.right_kernel().basis_matrix(), code]):
        for v in space.rows():
            three.append(vector(ZZ, [int(v[i]) if h == half else 0
                                     for h in range(2) for i in range(5)]))

    # Columns are a basis of 12 times the Tate/period lattice of the quotient.
    basis = row_lattice(list((12*base).rows())
                        + [3*v for v in four] + [4*v for v in three]).T
    form = matrix(ZZ, basis.T * pairing * basis / 12)
    assert basis.det() == 12**5 and form.is_alternating() and form.det() == 1
    return basis


def symmetric_gram(basis):
    pairs = list(combinations_with_replacement(range(5), 2))
    inverse = basis.inverse()
    congruences = []
    for i, j in pairs:
        entry = zero_matrix(ZZ, 5)
        entry[i, j] = entry[j, i] = 1
        operator = block_diagonal_matrix([entry, entry])
        congruences.append((inverse * operator * basis / 12).list())
    # The dual of the rows imposes every integrality condition, including N integral.
    dual = row_lattice(list(identity_matrix(ZZ, 15).rows())
                       + list(matrix(QQ, congruences).T.rows()))
    numerators = dual.inverse().T
    metric = diagonal_matrix([1 if i == j else 2 for i, j in pairs])
    gram = matrix(ZZ, numerators * metric * numerators.T / 144)
    return gram, numerators, pairs


def short_box(gram, bound):
    change = matrix(ZZ, pari(gram).qflllgram())
    assert abs(change.det()) == 1
    reduced = change.T * gram * change
    # Dual Cauchy-Schwarz bounds each integer coefficient separately.
    radii = [isqrt(int((bound*t).floor())) for t in reduced.inverse().diagonal()]
    active = [i for i, r in enumerate(radii) if r]
    small = [[int(reduced[i, j]) for j in active] for i in active]
    hits, checked = 0, 0

    def visit(coords, partial):
        nonlocal hits, checked
        i = len(coords)
        if i == len(active):
            checked += 1
            hits += int(0 < partial <= bound)
            return
        cross = 2*sum(small[i][j]*v for j, v in enumerate(coords))
        r = radii[active[i]]
        for x in range(-r, r+1):
            visit(coords + [x], partial + x*(cross + small[i][i]*x))

    visit([], 0)
    assert checked == prod(2*r+1 for r in radii) and hits == 0
    return {"bound": bound, "box_points": checked, "nonzero_hits": hits}


def codes():
    lines = [v for v in GF(3)**5 if any(v) and next(a for a in v if a) == 1 and v*v == 0]
    yield matrix(GF(3), 0, 5)
    seen = set()
    for i, u in enumerate(lines):
        yield matrix(GF(3), [u])
        for v in lines[:i]:
            if u*v:
                continue
            plane = matrix(GF(3), [u, v]).echelon_form()
            key = tuple(plane.list())
            if key not in seen:
                seen.add(key)
                yield plane
    assert len(lines) == len(seen) == 40


def split_rank(gram, numerators, pairs):
    for v in pari(gram).qfminim(2)[2]:
        coords = vector(QQ, v) * numerators / 12
        operator = zero_matrix(QQ, 5)
        for (i, j), value in zip(pairs, coords):
            operator[i, j] = operator[j, i] = value
        if operator**2 == operator or operator**2 == -operator:
            return int(operator.rank())
    return 0


def characteristic_counts(basis):
    identity = identity_matrix(ZZ, 5)
    zero = zero_matrix(ZZ, 5)
    J = block_matrix([[zero, identity], [-identity, zero]])
    F = matrix(GF(2), basis.T * J * basis / 12)
    sign = diagonal_matrix([-1, 1, -1, 1, -1])
    word = vector(QQ, [1, 0, 1, 0, 1])
    reflection = QQ(2)/3 * word.column()*word.row() + diagonal_matrix([-1,-1,-1,1,-1])
    automorphisms = []
    for D in (sign, reflection):
        assert D.T * D == identity
        action = basis.inverse() * block_diagonal_matrix([D, D]) * basis
        assert action.denominator() == 1
        automorphisms.append(matrix(GF(2), action))
    conjugation = basis.inverse() * block_diagonal_matrix([identity, -identity]) * basis
    assert conjugation.denominator() % 2 == 1
    conjugation = matrix(GF(2), conjugation)

    terms = [(1 << i) | (1 << j) for i in range(10) for j in range(i+1,10) if F[i,j]]
    values = [sum((x & t) == t for t in terms) % 2 for x in range(1024)]
    ones = [sum(q ^ ((v & x).bit_count() % 2) for x, q in enumerate(values))
            for v in range(1024)]
    assert ones.count(528) == 496 and ones.count(496) == 528

    def count(actions):
        equations = []
        for A in actions:
            assert A.T*F*A == F
            for i in range(10):
                image = sum(int(v) << j for j, v in enumerate(A.column(i)))
                equations.append((image ^ (1 << i), values[image]))
        fixed = [v for v in range(1024)
                 if all((v & mask).bit_count() % 2 == value for mask, value in equations)]
        return {"all": len(fixed), "odd": sum(ones[v] == 528 for v in fixed)}

    return {"two_automorphisms": count(automorphisms), "conjugation": count([conjugation]),
            "joint": count(automorphisms + [conjugation])}


def main():
    word = matrix(GF(3), [[1, 0, 1, 0, 1]])
    basis = glued_lattice(word)
    gram, _, _ = symmetric_gram(basis)
    counts = [int(pari(gram).qfminim(i)[0]) for i in range(1, 6)]
    assert counts == [0, 0, 0, 0, 8]
    characteristics = characteristic_counts(basis)
    assert characteristics == {"two_automorphisms": {"all": 16, "odd": 4},
                               "conjugation": {"all": 64, "odd": 32},
                               "joint": {"all": 4, "odd": 0}}

    sweep = [{"kernels": 0, "split": 0, "in_witness_orbit": 0} for _ in range(3)]
    for code in codes():
        data = sweep[code.nrows()]
        data["kernels"] += 1
        support = {i for i in range(5) if any(code.column(i))}
        orbit = (code.nrows() == 1 and 4 in support and len(support & {0,1}) == 1
                 and len(support & {2,3}) == 1)
        rank = split_rank(*symmetric_gram(glued_lattice(code)))
        assert bool(rank) != orbit
        data["split"] += int(bool(rank))
        data["in_witness_orbit"] += int(orbit)
    assert [(s["kernels"], s["in_witness_orbit"]) for s in sweep] == [(1,0),(40,16),(40,0)]
    certificate = {"schema": 1, "four_torsion_blocks": ["I", "I", "omega", "omega", "0"],
                   "omega": [[0, 1], [1, 1]], "three_torsion_word": [1, 0, 1, 0, 1],
                   "kernel_order": int(basis.det()), "trace_gram_determinant": int(gram.det()),
                   "trace_norm_counts_through_1_to_5": counts,
                   "independent_short_vector_check": short_box(gram, 2),
                   "fixed_theta_characteristics": characteristics,
                   "level_three_sweep_by_code_dimension": sweep}
    print(json.dumps(certificate, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
