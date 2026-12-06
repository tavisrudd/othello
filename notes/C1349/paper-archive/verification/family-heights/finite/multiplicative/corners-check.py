"""Independent exact checks, using the pinned corner checker for 45 incidences."""

from fractions import Fraction as F
from functools import reduce
from itertools import combinations, permutations, product
from math import gcd, prod
from pathlib import Path
import json, sys

source = json.loads(Path(sys.argv[1]).read_text())
boxes = source["marked_partial_boxes"]
assert len(boxes) == 45
native = Path("corners-native.txt").read_text().splitlines()
for index, b in enumerate(boxes):
    assert b["pair_index"] == 1 and b["local_two_box_degree"] == 4
    a, c = b["signs"]
    assert f"corner,{index},signs={a}:{c},saturation=1,intermediate=2" in native
    u, v = [[int(bool(mask & (1 << k))) for k in range(5)] for mask in b["node_masks"]]
    origin, _, opposite, _ = b["vertices"]
    for a, c in product([-1, 1], repeat=2):
        mismatch = sum(
            (origin[k] + 2 * a * u[k] + 2 * c * v[k] - opposite[k]) % 6 != 0
            for k in range(5)
        )
        assert f"case,{index},{a},{c},{mismatch},{int(mismatch==0)}" in native


def matchings(v):
    if not v:
        return [[]]
    return [
        [(v[0], v[j])] + tail
        for j in range(1, len(v))
        for tail in matchings([x for k, x in enumerate(v) if k not in [0, j]])
    ]


def rank(rows):
    a = [[v % 29 for v in row] for row in rows]
    k = 0
    for j in range(6):
        pivot = next((i for i in range(k, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        inverse = pow(a[k][j], -1, 29)
        a[k] = [v * inverse % 29 for v in a[k]]
        for i in range(k + 1, len(a)):
            f = a[i][j]
            a[i] = [(x - f * y) % 29 for x, y in zip(a[i], a[k])]
        k += 1
        if k == len(a):
            break
    return k


planes = matchings(list(range(6)))
assert len(planes) == 15
for index, plane in enumerate(planes):
    generators = []
    for coeff in [(-2, 1, 0), (-4, 0, 1)]:
        v = [0] * 6
        for k, (a, b) in enumerate(plane):
            v[a], v[b] = coeff[k], -coeff[k]
        generators.append(v)
    assert rank(generators) == 2
    for a, b in combinations(range(1, 6), 2):
        assert rank(generators + [[1 if k in [0, a, b] else -1 for k in range(6)]]) == 3
    for j, other in enumerate(planes):
        if j != index:
            assert not all(all(g[a] + g[b] == 0 for a, b in other) for g in generators)
    for lam in range(29):
        assert sum((x + lam * y) ** 3 for x, y in zip(*generators)) % 29 == 0
    assert (
        f"plane29,{index},line_rank=2,node_avoided=10,other_planes_excluded=14"
        in native
    )
for signs in product([-1, 1], repeat=3):
    v = sum(s * w for s, w in zip(signs, [1, 2, 4]))
    assert v and v % 11 and v % 29


def det(a):
    n = len(a)
    return sum(
        (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        * prod(a[i][p[i]] for i in range(n))
        for p in permutations(range(n))
    )


columns = [[6, 0, 0, 0, 0], [0, 6, 0, 0, 0], [-2, -2, -2, 0, 0], [2, 2, 0, 2, 0]]
indices = [
    reduce(
        gcd,
        (
            abs(det([[columns[j][i] // d for j in range(4)] for i in rows]))
            for rows in combinations(range(5), 4)
        ),
    )
    for d in [1, 2]
]
assert indices == [144, 9] and F(144 * 9, 3) == 432
uk = [6356992, 14319616, 13910016, 6455296, 1392640]
total = sum(2**k * u for k, u in enumerate(uk, 1))
assert total == 329121792
one_pair = F(total, 4 * 243)
assert one_pair == F(1015808, 3)
ordinary_log = -one_pair / 4
ordinary_height = -ordinary_log / 7680
assert ordinary_height == F(496, 45)
family_mean = -F(7680 * 82080, 243)
relative = -ordinary_log
assert relative == F(253952, 3)
vertex = family_mean - relative
assert vertex == -2678784 and family_mean / 7680 == -F(3040, 9)
assert vertex / 7680 == family_mean / 7680 - ordinary_height
u, z, w, c = F(3, 2), F(261), F(81, 29), F(1, 58)
assert w / c == 243 / u == 162 and c * z == 3 * u and 96 % 29 != 0
reciprocal_scale = 3 * (27 / u) / w
assert reciprocal_scale * w == 81 / u == 54
assert 18**2 % 29 == 5 and 27 * pow(18, -1, 29) % 29 == 16 and 7**2 % 11 == 5
assert (
    27 * 7 * pow(24, -1, 11) % 11 == 1
    and 27 * 18 * pow(96, -1, 29) % 29 == 25
    and 1215 * pow(96**2, -1, 29) % 29 == 15
)
A0 = -27 * 25 * 27 * 243
B0 = 54 * (-5) ** 3 * 27 * (-19683)
assert 1215**3 + A0 * 1215 + B0 == 0 and 3 * 1215**2 + A0 == 0
assert 3 * 1215 == 27**2 * 5
A, B = F(-3024), F(-26136)
a = -3 * B / (2 * A)
assert a == F(-363, 28) and a.numerator * pow(a.denominator, -1, 29) % 29 == 15
q = a * a + A / 3
n, d = q.numerator, q.denominator
assert n != 0
valuation = 0
while n % 29 == 0:
    n //= 29
    valuation += 1
assert valuation == 3 and d % 29
report = {
    "corners": 45,
    "intermediate_corners": 90,
    "labelled_planes29": 15,
    "wrap_indices": indices,
    "jump": 432,
    "U_k": uk,
    "U_total": total,
    "one_pair_mean": str(one_pair),
    "ordinary_log_mean": str(ordinary_log),
    "ordinary_height": ["0", "0", str(ordinary_height)],
    "family_height": ["0", "0", str(family_mean / 7680)],
    "family_BB_valuation_mean": str(family_mean),
    "relative_BB_mean": str(relative),
    "family_BB_vertex": str(vertex),
    "BB_identity": -2678784,
    "w_over_c": 162,
    "folding_abscissa": "28x+363",
    "scope": "Finite checks and arithmetic on imported formulas only",
}
print(json.dumps(report, indent=2, sort_keys=True))
