"""Classify the rational local kernels and screen scalar level twelve on T^5."""

from collections import Counter
from itertools import permutations
import json

from sage.all import (
    GF, QQ, ZZ, PolynomialRing, block_diagonal_matrix, block_matrix, diagonal_matrix, identity_matrix,
    matrix, pari, vector, zero_matrix,
)
from level_twelve_fivefold import codes, elliptic_action, row_lattice, split_rank, symmetric_gram

F2 = GF(2)
I = identity_matrix(ZZ, 5)
J = block_matrix([[0*I, I], [-I, 0*I]])
BASE = identity_matrix(ZZ, 10)
O = matrix(ZZ, [[0, 1], [1, 1]])
I2 = identity_matrix(ZZ, 2)
GALOIS = [O] + [I2 + 2*matrix(ZZ, 2, 2, [int(k == j) for k in range(4)])
                for j in range(4)]


def word_basis(words):
    rows = []
    for word in words:
        rows.extend([[word[i][s, h] for s in range(2) for i in range(5)] for h in range(2)])
    return matrix(ZZ, len(rows), 10, rows)


def word_types():
    z = 0*I2
    p = [I2, I2, z, z, z]
    return [("zero", []), ("one_pair", [p]), ("four_equal", [[I2]*4+[z]]),
            ("four_mixed", [[I2,I2,O,O,z]]), ("two_pairs", [p,[z,z,I2,I2,z]])]


def four_lifts(w):
    if not w.nrows():
        return [2*BASE]
    r = w.nrows()
    residues = w.change_ring(F2)
    tests = (w*J).change_ring(F2)
    pivots = tests.pivots()
    annihilator = tests.right_kernel().basis_matrix().change_ring(ZZ)
    transforms = []
    for g in GALOIS:
        image = matrix(F2, [elliptic_action(g, v) for v in w.rows()])
        transforms.append(residues.solve_left(image).change_ring(ZZ))

    def lifted(values):
        t = matrix(ZZ, w)
        for i in range(r):
            for j, col in enumerate(pivots):
                t[i, col] += 2*ZZ(values[r*i+j])
        return t

    def syndrome(values):
        t = lifted(values)
        pair = t*J*t.T
        conditions = [pair[i,j]//2 for i in range(r) for j in range(i)]
        for g, transform in zip(GALOIS, transforms):
            image = matrix(ZZ, [elliptic_action(g, v) for v in t.rows()])
            error = matrix(ZZ, (image-transform*t)/2)
            conditions.extend((error*J*w.T).list())
        return vector(F2, conditions)

    changes = identity_matrix(F2, r*r)
    rhs = syndrome([0]*(r*r))
    linear = matrix(F2, [syndrome(v)-rhs for v in changes.rows()]).T
    origin = linear.solve_right(rhs)
    kernels = []
    for v in linear.right_kernel():
        x = origin+v
        assert not any(syndrome(x))
        t = lifted(x)
        local = row_lattice(list(t.rows()) + list((2*annihilator).rows()) + list((4*BASE).rows()))
        assert local.det() == 4**5 and all(a%4 == 0 for a in (local*J*local.T).list())
        inverse = local.inverse()
        assert all((elliptic_action(g, u)*inverse).denominator() == 1
                   for g in GALOIS for u in local.rows())
        kernels.append(matrix(ZZ, local))
    return kernels


def local_orbits(w, lifts):
    spaces = set()
    normalizer = []
    residues = w.change_ring(F2).row_space()
    for perm in permutations(range(5)):
        cols = list(perm) + [5+i for i in perm]
        permuted = w.matrix_from_columns(cols).change_ring(F2).row_space()
        spaces.add(tuple(permuted.basis_matrix().list()))
        if permuted == residues:
            normalizer.append(cols)
    assert len(spaces)*len(normalizer) == 120
    signs = [diagonal_matrix(ZZ, [-1 if j%5 == i else 1 for j in range(10)]) for i in range(5)]
    by_key = {tuple(h.list()): h for h in lifts}
    assert len(by_key) == len(lifts)
    residual = set(by_key)
    orbits = []
    while residual:
        key = min(residual)
        orbit, active = {key}, [key]
        while active:
            h = by_key[active.pop()]
            translates = [h.matrix_from_columns(cols) for cols in normalizer] + [h*s for s in signs]
            for transformed in translates:
                other = tuple(transformed.hermite_form().list())
                assert other in by_key
                if other not in orbit:
                    orbit.add(other)
                    active.append(other)
        residual.difference_update(orbit)
        orbits.append((by_key[key], len(orbit)))
    return len(spaces), orbits


def combined_basis(four, code):
    if code.nrows():
        assert code*code.T == 0
    z = [0]*5
    three = [vector(ZZ, list(v)+z) for v in code.right_kernel().basis_matrix().rows()]
    three.extend(vector(ZZ, z+list(v)) for v in code.rows())
    basis = row_lattice(list((3*four).rows()) + [4*v for v in three] + list((12*BASE).rows())).T
    assert basis.det() == 12**5
    return basis


def polarized_automorphisms(basis):
    inverse = basis.inverse()
    constraints = []
    for k in range(25):
        entry = zero_matrix(ZZ, 5)
        entry[k//5, k%5] = 1
        operator = block_diagonal_matrix([entry, entry])
        constraints.append((inverse*operator*basis/12).list())
    dual = row_lattice(list(identity_matrix(ZZ, 25).rows()) + list(matrix(QQ, constraints).T.rows()))
    endos = dual.inverse().T/12
    gram = matrix(ZZ, endos*endos.T)
    actions = []
    for v in pari(gram).qfminim(5)[2]:
        D = matrix(QQ, 5, 5, vector(QQ, v)*endos)
        if D.T*D == I:
            action = inverse*block_diagonal_matrix([D,D])*basis
            assert action.denominator() == 1
            actions.append(action.change_ring(F2))
    assert actions
    return actions


def mask(v):
    return sum(int(x)<<i for i, x in enumerate(v))


def odd_characteristics(basis, actions):
    form = (basis.T*J*basis/12).change_ring(F2)
    terms = [(1<<i)|(1<<j) for i in range(10) for j in range(i) if form[i,j]]
    q = [sum((x&t)==t for t in terms)%2 for x in range(1024)]
    signs = [1-2*y for y in q]
    length = 1
    while length < 1024:
        for k in range(0, 1024, 2*length):
            for j in range(k, k+length):
                a,b = signs[j], signs[j+length]
                signs[j], signs[j+length] = a+b, a-b
        length *= 2
    assert signs.count(-32) == 496 and signs.count(32) == 528
    equations = set()
    for action in actions:
        assert action.T*form*action == form
        for j in range(10):
            image = mask(action.column(j))
            equations.add((image^(1<<j), q[image]))
    return [v for v in range(1024) if signs[v] == -32
            and all((v&t).bit_count()%2 == b for t,b in equations)]


def run_orbit(local, all_codes):
    results = Counter()
    survivors = []
    for code in all_codes:
        basis = combined_basis(local, code)
        if split_rank(*symmetric_gram(basis)):
            results["split"] += 1
            continue
        actions = polarized_automorphisms(basis)
        c = basis.inverse()*block_diagonal_matrix([I, -I])*basis
        assert c.denominator()%2 == 1
        odd = odd_characteristics(basis, actions+[c.change_ring(F2)])
        if odd:
            survivors.append((list(map(int, code.list())),len(odd),2*len(actions)))
        results["real_odd" if odd else "excluded"] += 1
    return dict(results), survivors


def certificate():
    polynomial = PolynomialRing(ZZ, "x")
    x = polynomial.gen()
    f = x**3-68229*x+6852141
    root = ZZ(f.discriminant()).sqrt()
    assert f.change_ring(GF(5)).is_irreducible() and root == 1666737
    assert root.squarefree_part() == 57
    all_codes = list(codes())
    assert len(all_codes) == 81
    rows = []
    totals = Counter()
    for name, words in word_types():
        w = word_basis(words)
        lifts = four_lifts(w)
        assert len(lifts) == 2**(len(words)**2)
        n, orbits = local_orbits(w, lifts)
        for idx, (h, k) in enumerate(orbits):
            results, survivors = run_orbit(h, all_codes)
            assert not survivors and sum(results.values()) == 81
            rows.append({"word_type": name, "lift_orbit": idx, "word_spaces": n,
                         "lifts_per_word_in_orbit": k, "local_kernels": n*k,
                         "local_row_basis": [[int(a) for a in r] for r in h.rows()],
                         "three_kernel_outcomes": results})
            for label, count in results.items():
                totals[label] += n*k*count
    assert len(rows) == 7 and sum(r["local_kernels"] for r in rows) == 331
    assert totals == {"split": 23931, "excluded": 2880}
    return {"schema": 1, "four_division_field_degree": 48,
            "positive_vandermonde": int(root), "square_class": 57,
            "three_kernels_per_four_kernel": 81, "orbits": rows,
            "labelled_outcomes": dict(totals)}


if __name__ == "__main__":
    print(json.dumps(certificate(), sort_keys=True, indent=2))
