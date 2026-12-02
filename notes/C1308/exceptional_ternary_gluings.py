"""Classify the exceptional ternary gluings and sieve cubic intermediate Jacobians."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path

import numpy as np
from sage.all import GF, ZZ, block_matrix, identity_matrix, matrix

from isogeny_class_polarizations import (
    F2, GALOIS, I, fixed_odd, gram_list, isometries, quotient_basis,
)

F3 = GF(3)


def action_on_radical(g, basis):
    """Induced column action in the coordinates of a row basis."""
    n = basis.nrows()
    if n == 0:
        return matrix(basis.base_ring(), 0, 0)
    pivots = basis.pivots()
    assert basis.matrix_from_columns(pivots).is_one()
    return (basis * g.change_ring(basis.base_ring()).T).matrix_from_columns(pivots).T


def subspaces(n, r):
    for pivots in combinations(range(n), r):
        free = [(i, j) for i, p in enumerate(pivots) for j in range(p + 1, n)
                if j not in pivots]
        for entries in product(range(3), repeat=len(free)):
            rows = np.zeros((r, n), dtype=np.int64)
            rows[range(r), list(pivots)] = 1
            for (i, j), value in zip(free, entries):
                rows[i, j] = value
            yield rows


def ternary_tensors(pairing):
    """Encode the glue by the symmetric tensor of its inverse form."""
    n = len(pairing)
    tensors = {}
    for r in (1, 2):
        if 2 * r > n:
            continue
        positions = list(combinations_with_replacement(range(r), 2))
        forms = []
        for entries in product(range(3), repeat=len(positions)):
            form = np.zeros((r, r), dtype=np.int64)
            for (i, j), v in zip(positions, entries):
                form[i, j] = form[j, i] = v
            det = form[0, 0] if r == 1 else form[0, 0]*form[1, 1]-form[1, 0]**2
            if det % 3:
                forms.append(form)
        for rows in subspaces(n, r):
            if np.any(rows @ pairing @ rows.T % 3):
                continue
            for form in forms:
                m = rows.T @ form @ rows % 3
                assert not np.any(m @ pairing @ m % 3)
                key = tuple(m.ravel().tolist())
                assert key not in tensors
                tensors[key] = r
    return tensors


def group_array(elements, n):
    return np.array(sorted(elements), dtype=np.int64).reshape(len(elements), n, n)


def odd_characteristics(d, binary, graph):
    a, pairing = quotient_basis(d, binary, graph)
    inv = a.inverse()
    actions = [inv * block_matrix([[g[i,j]*I for j in range(2)] for i in range(2)]) * a
               for g in GALOIS]
    assert all(int(g.denominator()) % 2 == 1 for g in actions)
    assert (actions[0]**2 + actions[0] + 1).change_ring(F2).is_zero()
    return fixed_odd(pairing, actions)


def sieve_lattice(d, binary_rows):
    binary = d.change_ring(F2).right_kernel().basis_matrix()
    ternary = d.change_ring(F3).right_kernel().basis_matrix()
    n = ternary.nrows()
    if not binary_rows or n < 2:
        return []
    lift = ternary.change_ring(ZZ)
    pairing = matrix(ZZ, lift * d * lift.T / 3).change_ring(F3)
    assert pairing.is_invertible()
    b = np.array(pairing.list(), dtype=np.int64).reshape(n, n)
    tensors = ternary_tensors(b)
    if not tensors:
        return []
    group = []
    for g in isometries(d):
        h = action_on_radical(g, binary)
        h3 = tuple(map(int, action_on_radical(g, ternary).list()))
        p = None
        if g != I and g != -I and g*g == I and (I-g).change_ring(F2).is_zero():
            p = action_on_radical(matrix(ZZ, (I-g)/2), binary)
        group.append((h, h3, p))
    rows = []
    for binary_row in binary_rows:
        graph = matrix(F2, binary.nrows(), binary.nrows(), binary_row["gluing"])
        odd = odd_characteristics(d, binary, graph)
        assert len(odd) <= 1
        stabilizer, splitters = set(), set()
        for h, h3, p in group:
            if h*graph == graph*h:
                stabilizer.add(h3)
                if p is not None and p*graph == graph*p:
                    splitters.add(h3)
        assert bool(splitters) == binary_row["split"]
        group3 = group_array(stabilizer, n)
        decompositions = group_array(splitters, n)
        remaining = set(tensors)
        census = Counter()
        survivors = []
        while remaining:
            key = min(remaining)
            m = np.array(key, dtype=np.int64).reshape(n, n)
            orbit = group3 @ m @ group3.transpose(0, 2, 1) % 3
            orbit_keys = {tuple(a.ravel().tolist()) for a in orbit}
            assert orbit_keys <= remaining and len(group3) % len(orbit_keys) == 0
            remaining.difference_update(orbit_keys)
            fixed = (decompositions @ m @ decompositions.transpose(0, 2, 1) - m) % 3
            split = bool(np.any(np.all(fixed == 0, axis=(1, 2))))
            status = "split" if split else "theta_excluded" if not odd else "survives"
            census[status] += 1
            if status == "survives":
                survivors.append(dict(tensor=list(key), rank=tensors[key],
                                      orbit_size=len(orbit_keys)))
        rows.append(dict(binary_graph=binary_row["gluing"], labelled=len(tensors),
                         fixed_odd=odd, counts=dict(sorted(census.items())), survivors=survivors))
    return rows


def main():
    base = json.loads(Path(__file__).with_name("isogeny_class_polarizations.json").read_text())
    p = 521
    roots = [x for x in range(p) if (x**3-68229*x+6852141) % p == 0]
    assert roots == [155,175,191] and p % 12 == 5
    assert all(pow((x-y) % p, (p-1)//2, p) == 1 for x,y in combinations(roots,2))
    totals = Counter()
    rows = []
    base_count = 0
    for index, (d, rational) in enumerate(zip(gram_list(), base["lattices"], strict=True)):
        assert rational["gram_index"] == index
        base_count += len(rational["orbits"])
        additions = sieve_lattice(d, rational["orbits"])
        for row in additions:
            totals.update(row["counts"])
        if additions:
            rows.append(dict(gram_index=index, determinant=int(d.det()), graphs=additions))
    assert index == 73 and base_count == 80
    print(json.dumps(dict(schema=1, lattice_count=index+1, retained_rational_classes=base_count,
                          new_orbits=dict(sorted(totals.items())), split_four_prime=p,
                          two_division_roots=roots, lattices=rows), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
