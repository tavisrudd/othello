"""Matched second 29-adic leading-pair search (B(u)=C(u^2)=0, B(u^3)C(u^4)!=0)."""

import json
import subprocess
import sys
from math import prod
from pathlib import Path

from flint import fmpz_mat, nmod_mat

from detector import old, read
from paths import digest, shared
from sat_join import batches
from saturate import two
from short_join import dot, even, odd
from simultaneous import crt, fmpz, systems
from tri import strip

odd3 = [pow(2, 57 * i, 29) for i in range(14)] + [0] * 14
even4 = [0] * 14 + [pow(2, 76 * i, 29) for i in range(14)]

CONFIGS = [
    ("plain_s1", 1, False),
    ("plain_s2", 2, False),
    ("sat_s1", 1, True),
    ("sat_s2", 2, True),
]


def impose(basis, row, p):
    j = next(i for i, b in enumerate(basis) if dot(row, b) % p)
    pivot = basis[j]
    denom = pow(dot(row, pivot), -1, p)
    return [
        [
            x - (dot(row, b) * denom % p if i != j else -(p - 1)) * y
            for x, y in zip(b, pivot, strict=True)
        ]
        for i, b in enumerate(basis)
    ]


def lattice29(axis, A, scale, kernel=None):
    basis = [[71 * int(i == j) for j in range(28)] for i in range(14)]
    for i in range(14):
        basis.append(
            [int(A[j, i]) * scale % 71 for j in range(14)]
            + [scale * int(i == j) for j in range(14)]
        )
    if kernel is not None:
        basis = [[2 * x for x in b] for b in basis]
        for i, k in enumerate(kernel):
            basis[i + 11] = [71 * x for x in k] + [0] * 14
    basis = impose(impose(impose(basis, axis[0], 13), odd, 29), even, 29)
    mat = fmpz_mat(basis).lll(gram="exact")
    assert abs(mat.det()) == 29**2 * 13 * (71 * scale) ** 14 * (
        2**25 if kernel is not None else 1
    )
    vectors = [list(map(int, r)) for r in mat.tolist()]
    for b in vectors:
        if kernel is not None:
            assert all(x % (2 * scale) == 0 for x in b[14:])
            assert all(
                (x - dot(b[11:14], col)) % 2 == 0
                for x, col in zip(b[:14], zip(*kernel), strict=True)
            )
        assert all(x % scale == 0 for x in b[14:])
        assert not dot(axis[0], b) % 13
        assert not dot(odd, b) % 29 and not dot(even, b) % 29
        assert all(
            (dot(map(int, row), b[14:]) - b[i]) % 71 == 0
            for i, row in enumerate(A.tolist())
        )
    return sorted(vectors, key=lambda b: (dot(b, b), b))[:14]


def query29(axis, basis):
    def forbid(row, p):
        return {
            "modulus": p,
            "offset": 0,
            "equal": False,
            "weights": [dot(row, b) % p for b in basis],
        }

    return {
        "costs": [[0, dot(b, b)] for b in basis],
        "rules": [forbid(odd3, 29), forbid(even4, 29), forbid(axis[-1], 169)]
        + [forbid(row, 13) for row in axis[1:-1]],
    }


def prepare29(scale=1, kernel=None):
    axis = next(systems(13, True, True))
    targets = {}
    for _, mat in systems(71, True, True):
        a = nmod_mat([r[:14] for r in mat.tolist()], 71)
        z = nmod_mat([r[14:] for r in mat.tolist()], 71)
        A = a.solve(-z)
        v = tuple(int(A[i, 0]) for i in range(14))
        targets[v] = A
    assert len(targets) == 56 and all(
        targets[tuple(-x % 71 for x in v)] == -a for v, a in targets.items()
    )
    bases = [
        lattice29(axis, targets[v], scale, kernel)
        for v in sorted(targets)
        if v < tuple(-x % 71 for x in v)
    ]
    assert len(bases) == 28
    return axis, bases, [query29(axis, b) for b in bases]


def choose29(tool, scale=1, kernel=None):
    axis, bases, cases = prepare29(scale, kernel)
    if kernel is not None:
        cases = [
            dict(
                case,
                rules=case["rules"]
                + [
                    {
                        "modulus": 2,
                        "offset": 0,
                        "equal": False,
                        "weights": [b[j] % 2 for b in basis],
                    }
                ],
            )
            for case, basis in zip(cases, bases, strict=True)
            for j in range(11, 14)
        ]
    answers = json.loads(
        subprocess.check_output(
            [tool, "residue-join"], input=json.dumps(cases).encode()
        )
    )
    if kernel is not None:
        answers = [
            min((a for a in answers[i : i + 3] if a[0] is not None), key=lambda a: a[0])
            for i in range(0, len(answers), 3)
        ]
    rows = []
    for basis, ((_, m), _) in zip(bases, answers, strict=True):
        x = [sum(y for i, y in enumerate(col) if m >> i & 1) for col in zip(*basis)]
        assert not dot(odd, x) % 29 and not dot(even, x) % 29
        assert dot(odd3, x) % 29 and dot(even4, x) % 29
        assert dot(axis[0], x) % 13 == 0 and dot(axis[-1], x) % 169
        assert all(dot(r, x) % 13 for r in axis[1:-1])
        assert kernel is None or any(y % 2 for y in x[11:14])
        rows.append(x)
    return answers, rows


def all_prior(F):
    from flint import fmpz_poly as Z

    prior = old(F)
    for g, _, check, *_ in json.loads(Path("detector.json").read_text()):
        h = Z(g)
        n = h.resultant(F % h)
        assert digest(n) == check
        prior *= abs(n)
    for vals in batches(None):
        prior *= abs(prod(vals[::2]))
    sat = json.loads(Path("sat.json").read_text())
    for group in sat["groups"]:
        vals = crt([r["lift"] for r in group], True)
        for r, n in zip(group, vals[::2], strict=True):
            assert digest(abs(n)) == r["norm"]
        prior *= abs(prod(vals[::2]))
    return prior


def build(tool, F):
    ker = two()["kernel"]
    prior = all_prior(F)
    groups = {}
    for name, scale, use_sat in CONFIGS:
        k = ker if use_sat else None
        ans, rows = choose29(tool, scale, k)
        vals = crt(rows, True)
        ns = [abs(n) for n in vals[::2]]
        assert len(ns) == len(set(ns)) == 28
        out = []
        for b, ((cost, mask), active), n, d, common in zip(
            rows, ans, ns, vals[1::2], shared(ns), strict=True
        ):
            o3 = dot(b, odd3) % 29
            e4 = dot(b, even4) % 29
            assert o3 and e4 and not dot(b, odd) % 29 and not dot(b, even) % 29
            assert n % 13 == 0 and n % 169 and d % 13
            assert n % 71**14 == 0 and n % 71**15 and n % 971
            assert n % 29**113 == 0 and n % 29**114
            v2 = (int(n) & -int(n)).bit_length() - 1
            assert v2 >= (840 if use_sat else 0) + (scale - 1) * 560
            bad = 2 * 11 * 13 * 29 * 71 * 971 * common * d * prior.gcd(n)
            w = strip(n, bad)
            assert w.root(29) ** 29 != w
            out.append(
                {
                    "lift": b,
                    "odd3": o3,
                    "even4": e4,
                    "cost": cost,
                    "mask": mask,
                    "active": active,
                    "norm": digest(n),
                    "derivative": digest(d),
                    "bits": n.bit_length(),
                    "two": v2,
                    "private": digest(w),
                    "private_bits": w.bit_length(),
                }
            )
        groups[name] = out
        prior *= prod(ns)
    return json.dumps(groups, sort_keys=True, separators=(",", ":")) + "\n"


if __name__ == "__main__":
    output = build(sys.argv[1], read(sys.argv[2]))
    if sys.argv[3:] == ["--check"]:
        assert output == Path("pair2.json").read_text()
        print("Verified all four second-pair search batches")
    else:
        print(output, end="")
