"""Independent exact finite replay using the pinned paper's matrix construction."""

from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import subprocess

REV = "36fd39db5374ee1964a9fb2254f9b3b8263d18b5"
PREFIX = "papers/sym5-fano-heights/verification/geometry/"


def blob(name):
    return subprocess.check_output(
        ["git", "cat-file", "blob", REV + ":" + PREFIX + name]
    )


cert = json.loads(blob("eleven_singular.json"))
indices = [
    list(map(int, line.split()))
    for line in Path("minor-indices.txt").read_text().splitlines()
]
assert indices == [cert["row_indices"], cert["column_indices"]]
namespace = {"__name__": "matrix_source", "__file__": str(Path("check.py").resolve())}
exec(compile(blob("eleven_singular.py"), "<pinned geometry>", "exec"), namespace)
namespace["P"] = 29
matrix, quadrics = namespace["matrices"]()


def determinant(a):
    a = [row[:] for row in a]
    d = 1
    for j in range(len(a)):
        k = next(i for i in range(j, len(a)) if a[i][j] % 29)
        if k != j:
            a[j], a[k] = a[k], a[j]
            d = -d
        p = a[j][j] % 29
        d = d * p % 29
        for i in range(j + 1, len(a)):
            f = a[i][j] * pow(p, -1, 29) % 29
            for h in range(j, len(a)):
                a[i][h] = (a[i][h] - f * a[j][h]) % 29
    return d % 29


def rank(a):
    a = [[v % 29 for v in row] for row in a]
    k = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(k, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        f = pow(a[k][j], -1, 29)
        a[k] = [v * f % 29 for v in a[k]]
        for i in range(k + 1, len(a)):
            f = a[i][j]
            a[i] = [(x - f * y) % 29 for x, y in zip(a[i], a[k])]
        k += 1
        if k == len(a):
            break
    return k


minor = [[matrix[i][j] for j in indices[1]] for i in indices[0]]
det = determinant(minor)
assert det
lines = [f"minor,204,{det}"]
# Recover the homogeneous cubics from the exact pinned Jacobian construction.
# Euler's formula divides the derivative sum by degree three.
cubic = {}
for j, q in enumerate(quadrics):
    for e, c in q.items():
        ee = list(e)
        ee[j] += 1
        ee = tuple(ee)
        cubic[ee] = (cubic.get(ee, 0) + c * pow(3, -1, 29)) % 29
units = [tuple(int(i == j) for i in range(5)) for j in range(5)]
coords = [{e: 1} for e in units] + [{e: 28 for e in units}]
p3 = {}
for x in coords:
    for e, c in namespace["multiply"](namespace["multiply"](x, x), x).items():
        p3[e] = (p3.get(e, 0) + c) % 29
g = {
    e: (p3.get(e, 0) - cubic.get(e, 0)) * pow(6, -1, 29) % 29
    for e in set(p3) | set(cubic)
}


def diff(poly, j):
    result = {}
    for e, c in poly.items():
        if e[j]:
            ee = list(e)
            ee[j] -= 1
            result[tuple(ee)] = c * e[j] % 29
    return result


def evaluate(poly, x):
    result = 0
    for e, c in poly.items():
        term = c
        for j in range(5):
            term = term * pow(x[j], e[j], 29) % 29
        result += term
    return result % 29


for family in [6, 10]:
    nodes = (
        [[(-5 if i == j else 1) for j in range(6)] for i in range(6)]
        if family == 6
        else [
            [1 if j in [0, a, b] else -1 for j in range(6)]
            for a, b in itertools.combinations(range(1, 6), 2)
        ]
    )
    f = cubic if family == 6 else p3
    dq = [diff(f, j) for j in range(5)]
    for index, node in enumerate(nodes):
        assert evaluate(f, node) == 0 and all(evaluate(q, node) == 0 for q in dq)
        assert rank([[evaluate(diff(q, j), node) for j in range(5)] for q in dq]) == 4
        smooth = evaluate(g, node)
        assert smooth and node[0] != 0 and node[1] != 0
        lines.append(
            f"node,{family},{index},hessian_rank=4,smoothing={smooth},base_avoided=1"
        )
    for triple in itertools.combinations(nodes, 3):
        assert rank([x[:5] for x in triple]) == 3
    secants = 0
    for i, j in itertools.combinations(range(len(nodes)), 2):
        for lam in range(29):
            assert evaluate(f, [a + lam * b for a, b in zip(nodes[i], nodes[j])]) == 0
        secants += 1
        for control in [0, 1]:
            point = [a + b for a, b in zip(nodes[i], nodes[j])]
            point[0] += control
            point[5] -= control
            residual = evaluate(f, point)
            lines.append(
                f"case,{family},{i},{j},{control},{residual},{int(residual==0)}"
            )
    assert secants == (15 if family == 6 else 45)
    lines.append(f"secants,{family},{secants},no_collinear_triples=1")
assert (15**3 - 3024 * 15 - 26136) % 29 == 0 and (3 * 15**2 - 3024) % 29 == 0
assert 4**2 % 29 == 3 * 15 % 29
lines.append("split_target,double_root=15,slopes=4:25")
for sign in [1, -1]:
    lines.append(
        f"marking,{sign},six_leading={-6*sign%29},ten_leading={6*sign*pow(27,-1,29)%29}"
    )


def val(x):
    x = F(x)
    n, d = x.numerator, x.denominator
    assert n != 0
    v = 0
    while n % 29 == 0:
        n //= 29
        v += 1
    while d % 29 == 0:
        d //= 29
        v -= 1
    return v


z, w, u = F(261), F(81, 29), F(3, 2)
c = 3 * u / z
assert c == F(1, 58) and val(c) == -1 and val(1 / w) == 1
A = -27 * (z - 5) ** 2 * (z + 27) * (z + 243)
B = 54 * (z - 5) ** 3 * (z + 27) * (z * z - 486 * z - 19683)
assert (A / 96**4, B / 96**6) == (-3024, -26136)
jz = (z + 243) ** 3 * (z + 27) / z**3
jw = (w + 243) ** 3 * (w + 27) / w**3
assert (val(z), val(w), val(jz), val(jw)) == (1, -1, -3, -1)
assert (-2 * val(jz), -2 * val(jw)) == (6, 2)
lines.append(
    "traits,v29z=1,v29w=-1,v29c=-1,minimal_root_chart=1/w,v29jEz=-3,v29jEw=-1,s_periods=6:2,short_scale=96"
)
ra = -27 * (w - 5) ** 2 * (w + 3) * (w + 27) / w**4
rb = 54 * (w - 5) ** 3 * (w + 27) * (w * w + 18 * w - 27) / w**6
rd = -16 * (4 * ra**3 + 27 * rb**2)


def residue29(x):
    return x.numerator * pow(x.denominator, -1, 29) % 29


assert (residue29(ra), residue29(rb), val(rd)) == (2, 25, 3)
lines.append("root_infinity_model,A_mod29=2,B_mod29=25,v29Delta=3,scale=w")
for name, x in [("jEz", jz), ("jEw", jw)]:
    lines.append(f"rational,{name},{x.numerator},{x.denominator}")
assert "\n".join(lines) + "\n" == Path("native.txt").read_text()
print(
    "PASS: F29 minor, node Hessians/smoothing, 15/45 secants, based-line avoidance, split target and rational traits"
)
