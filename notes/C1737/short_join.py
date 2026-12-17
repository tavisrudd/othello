"""Reduce the simultaneous congruence lattice before the binary search."""

import subprocess

from flint import fmpz_mat, nmod_mat

from simultaneous import json, systems

odd = [pow(2, 19 * i, 29) for i in range(14)] + [0] * 14
even = [0] * 14 + [pow(2, 38 * i, 29) for i in range(14)]


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def lattice(axis, A, scale):
    # A maps even coefficients to the required odd residues.
    basis = [[71 * int(i == j) for j in range(28)] for i in range(14)]
    for i in range(14):
        basis.append(
            [int(A[j, i]) * scale % 71 for j in range(14)]
            + [scale * int(i == j) for j in range(14)]
        )
    j = next(i for i, b in enumerate(basis) if dot(axis[0], b) % 13)
    pivot = basis[j]
    denom = pow(dot(axis[0], pivot), -1, 13)
    for i, b in enumerate(basis):
        c = dot(axis[0], b) * denom % 13 if i != j else -12
        basis[i] = [x - c * y for x, y in zip(b, pivot, strict=True)]
    mat = fmpz_mat(basis).lll(gram="exact")
    assert abs(mat.det()) == 13 * (71 * scale) ** 14
    vectors = [list(map(int, r)) for r in mat.tolist()]
    for b in vectors:
        assert all(x % scale == 0 for x in b[14:])
        assert not dot(axis[0], b) % 13
        assert all(
            (dot(map(int, row), b[14:]) - b[i]) % 71 == 0
            for i, row in enumerate(A.tolist())
        )
    return sorted(vectors, key=lambda b: (dot(b, b), b))[:14]


def query(axis, basis):
    def forbid(row, p):
        return {
            "modulus": p,
            "offset": 0,
            "equal": False,
            "weights": [dot(row, b) % p for b in basis],
        }

    return {
        "costs": [[0, dot(b, b)] for b in basis],
        "rules": [forbid(odd, 29), forbid(even, 29), forbid(axis[-1], 169)]
        + [forbid(row, 13) for row in axis[1:-1]],
    }


def prepare(scale=1):
    axis = next(systems(13, True, True))
    targets = {}
    for key, mat in systems(71, True, True):
        a = nmod_mat([r[:14] for r in mat.tolist()], 71)
        z = nmod_mat([r[14:] for r in mat.tolist()], 71)
        A = a.solve(-z)
        v = tuple(int(A[i, 0]) for i in range(14))
        targets[v] = A
    assert len(targets) == 56 and all(
        targets[tuple(-x % 71 for x in v)] == -a for v, a in targets.items()
    )
    bases = [
        lattice(axis, targets[v], scale)
        for v in sorted(targets)
        if v < tuple(-x % 71 for x in v)
    ]
    assert len(bases) == 28
    return axis, bases, [query(axis, b) for b in bases]


def choose(tool, scale=1):
    axis, bases, cases = prepare(scale)
    answers = json.loads(
        subprocess.check_output(
            [tool, "residue-join"], input=json.dumps(cases).encode()
        )
    )
    rows = []
    for basis, ((cost, m), active) in zip(bases, answers, strict=True):
        x = [sum(y for i, y in enumerate(col) if m >> i & 1) for col in zip(*basis)]
        assert dot(odd, x) % 29 and dot(even, x) % 29
        assert dot(axis[0], x) % 13 == 0 and dot(axis[-1], x) % 169
        assert all(dot(r, x) % 13 for r in axis[1:-1])
        rows.append(x)
    return answers, rows
