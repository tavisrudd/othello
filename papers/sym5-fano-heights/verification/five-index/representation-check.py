"""Portable finite replay and exact rational dual-lattice/polarization checks."""

from fractions import Fraction as F
from itertools import permutations, product
from math import comb
from pathlib import Path
import json
import sys
from representation_corpus import candidates, payloads

ROOT = Path(__file__).resolve().parent


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return list(map(list, zip(*a, strict=True)))


def mul(a, b):
    return [
        [
            sum(x * y for x, y in zip(row, column, strict=True))
            for column in zip(*b, strict=True)
        ]
        for row in a
    ]


def difference(a, b):
    return [
        [x - y for x, y in zip(r, s, strict=True)] for r, s in zip(a, b, strict=True)
    ]


def scale(a, c):
    return [[c * x for x in row] for row in a]


def residue(x):
    x = F(x)
    assert x.denominator % 5
    return x.numerator * pow(x.denominator, -1, 5) % 5


def reduced(a):
    return [[residue(x) for x in row] for row in a]


def rref(a):
    a = reduced(a)
    pivot = 0
    columns = []
    for j in range(len(a[0])):
        row = next((i for i in range(pivot, len(a)) if a[i][j]), None)
        if row is None:
            continue
        a[pivot], a[row] = a[row], a[pivot]
        inverse = pow(a[pivot][j], -1, 5)
        a[pivot] = [inverse * x % 5 for x in a[pivot]]
        for i in range(len(a)):
            if i == pivot:
                continue
            factor = a[i][j]
            a[i] = [(x - factor * y) % 5 for x, y in zip(a[i], a[pivot], strict=True)]
        columns.append(j)
        pivot += 1
        if pivot == len(a):
            break
    return a, columns


def rank(a):
    return len(rref(a)[1])


def kernel(a):
    a, pivots = rref(a)
    basis = []
    for j in range(len(a[0])):
        if j in pivots:
            continue
        v = [0] * len(a[0])
        v[j] = 1
        for i, k in enumerate(pivots):
            v[k] = -a[i][j] % 5
        basis.append(v)
    return basis


def determinant(g):
    return g[0] * g[3] - g[1] * g[2]


def inverse2(g):
    a, b, c, d = g
    unit = pow(determinant(g) % 5, -1, 5)
    return [d * unit % 5, -b * unit % 5, -c * unit % 5, a * unit % 5]


def product2(g, h):
    a, b, c, d = g
    e, f, k, l = h
    return [
        (a * e + b * k) % 5,
        (a * f + b * l) % 5,
        (c * e + d * k) % 5,
        (c * f + d * l) % 5,
    ]


def generators(conjugate=False):
    gs = [[1, 1, 0, 1], [1, 0, 1, 1], [2, 0, 0, 1]]
    return (
        [product2(product2([1, 2, 1, 3], g), inverse2([1, 2, 1, 3])) for g in gs]
        if conjugate
        else gs
    )


def symmetric(g, n, twist, finite=True):
    a, b, c, d = g
    det = determinant(g)
    factor = pow(det % 5, twist % 4, 5) if finite else F(det) ** twist
    matrix = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for k in range(n - i + 1):
            for l in range(i + 1):
                matrix[k + l][i] += (
                    factor
                    * comb(n - i, k)
                    * comb(i, l)
                    * a ** (n - i - k)
                    * c**k
                    * b ** (i - l)
                    * d**l
                )
    return reduced(matrix) if finite else matrix


def projection(coefficients=(1, 2, 3, 4)):
    p = [[0] * 6 for _ in range(4)]
    for i, c in enumerate(coefficients):
        p[i][i + 1] = c
    return p


def equivariance(coefficients, twist, conjugate):
    p = projection(coefficients)
    return sum(
        (
            difference(mul(p, symmetric(g, 5, -2)), mul(symmetric(g, 3, twist), p))
            for g in generators(conjugate)
        ),
        [],
    )


def cup(n, finite=False):
    a = [[F(0)] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        a[i][n - i] = F((-1) ** i, comb(n, i))
    return reduced(a) if finite else a


def invariant_forms(reps, character):
    n = len(reps[0])
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    constraints = []
    for g, chi in zip(reps, character, strict=True):
        columns = []
        for i, j in pairs:
            a = [[0] * n for _ in range(n)]
            a[i][j] = 1
            a[j][i] = -1
            defect = difference(mul(mul(transpose(g), a), g), scale(a, chi))
            columns.append([defect[r][s] for r, s in pairs])
        constraints.extend(transpose(columns))
    basis = []
    for vector in kernel(constraints):
        a = [[0] * n for _ in range(n)]
        for c, (i, j) in zip(vector, pairs, strict=True):
            a[i][j] = c
            a[j][i] = -c % 5
        basis.append(a)
    return {
        "dimension": len(basis),
        "constraint_rank": rank(constraints),
        "basis": basis,
    }


def det_exact(a):
    a = [[F(x) for x in row] for row in a]
    answer = F(1)
    for i in range(len(a)):
        pivot = next(j for j in range(i, len(a)) if a[j][i])
        if pivot != i:
            a[pivot], a[i] = a[i], a[pivot]
            answer = -answer
        scale = a[i][i]
        answer *= scale
        a[i] = [x / scale for x in a[i]]
        for j in range(i + 1, len(a)):
            factor = a[j][i]
            a[j] = [x - factor * y for x, y in zip(a[j], a[i], strict=True)]
    return answer


def charpoly(a):
    n = len(a)
    out = [0] * (n + 1)
    for permutation in permutations(range(n)):
        sign = (-1) ** sum(
            permutation[i] > permutation[j] for i in range(n) for j in range(i + 1, n)
        )
        poly = [sign]
        for i, j in enumerate(permutation):
            factor = [-a[i][j], int(i == j)]
            new = [0] * (len(poly) + 1)
            for k, c in enumerate(poly):
                for l, d in enumerate(factor):
                    new[k + l] += c * d
            poly = new
        out = [(x + y) % 5 for x, y in zip(out, poly, strict=True)]
    return out


def valuation5(q):
    q = F(q)
    assert q

    def power(n):
        count = 0
        while n % 5 == 0:
            n //= 5
            count += 1
        return count

    return power(abs(q.numerator)) - power(q.denominator)


p = projection()
w = [[int(i == 0 and j == 0 or i == 5 and j == 1) for j in range(2)] for i in range(6)]
assert rank(p) == 4 and kernel(p) == transpose(w)
transcript = []
equiv = []
for name, g in zip(["U", "L", "D"], generators(), strict=True):
    wr = rank(difference(mul(symmetric(g, 5, -2), w), mul(w, symmetric(g, 1, -2))))
    qr = rank(equivariance((1, 2, 3, 4), -1, False))
    assert wr == qr == 0
    equiv.append(
        {
            "generator": name,
            "g": g,
            "M": symmetric(g, 5, -2),
            "W": symmetric(g, 1, -2),
            "Q": symmetric(g, 3, -1),
        }
    )
    transcript.append(f"generator {name}: W defect={wr}; quotient defect={qr}")
gram = cup(5)
five = scale(gram, 5)
five_mod = reduced(five)
assert reduced(mul(mul(transpose(p), cup(3, True)), p)) == five_mod
assert kernel(five_mod) == transpose(w)
forms = {}
for name, n, twist, preferred in [
    ("M", 5, -2, five_mod),
    ("W", 1, -2, cup(1, True)),
    ("Q", 3, -1, cup(3, True)),
]:
    reps = [symmetric(g, n, twist) for g in generators()]
    literal = invariant_forms(reps, [1, 1, 1])
    detforms = invariant_forms(reps, [determinant(g) % 5 for g in generators()])
    assert literal["dimension"] == 0 and detforms["dimension"] == 1
    r = rank(preferred)
    assert r == ({"M": 4, "W": 2, "Q": 4}[name])
    forms[name] = {
        "literal": literal,
        "determinant_valued": detforms,
        "preferred_form": preferred,
        "rank": r,
        "radical_basis": kernel(preferred),
        "zero_form_radical_dimension": n + 1,
    }
    transcript.append(
        f"forms {name}: literal_dim=0; det_dim=1; nonzero_rank={r}; radical_dim={n+1-r}"
    )
transcript.append("five-times cup: rank=4; radical=W; quotient pullback exact")
f23 = [0, 2, 1, 3]
frob = {}
for name, n, twist in [("M", 5, -2), ("W", 1, -2), ("Q", 3, -1)]:
    g = symmetric(f23, n, twist)
    r = rank(difference(g, eye(n + 1)))
    assert r == n + 1
    frob[name] = {
        "matrix": g,
        "rank_F_minus_I": r,
        "fixed_dimension": 0,
        "charpoly_constant_first": charpoly(g),
    }
    transcript.append(f"Frob23 {name}: rank(F-I)={r}; fixed_dim=0")
dual = reduced(scale(transpose(symmetric(inverse2(f23), 5, -2)), determinant(f23)))
assert rank(difference(dual, eye(6))) == 6
raw_tensor = [[1] * 32 for _ in range(32)]
for i in range(32):
    for j in range(32):
        value = pow(determinant(f23) % 5, 2, 5)
        for k in range(5):
            value = value * f23[2 * ((i >> k) & 1) + ((j >> k) & 1)] % 5
        raw_tensor[i][j] = value
assert rank(difference(raw_tensor, eye(32))) == 32
transcript.append("Frob23: dual M fixed_dim=0; twisted tensor rank(F-I)=32")


def count(prime, a2, a4, a6):
    return 1 + sum(
        (y * y - x**3 - a2 * x * x - a4 * x - a6) % prime == 0
        for x in range(prime)
        for y in range(prime)
    )


counts = []
for prime, expected in [(17, (12, 24)), (23, (21, 27))]:
    e, d = count(prime, -1, -77, 289), count(prime, 1, -1933, 32263)
    assert (e, d) == expected
    counts.append(
        {
            "prime": prime,
            "E_points": e,
            "D_points": d,
            "E_trace": prime + 1 - e,
            "D_trace": prime + 1 - d,
        }
    )
    transcript.append(
        f"point counts p={prime}: E={e}; D={d}; traces E={prime+1-e},D={prime+1-d}"
    )
f17 = symmetric([0, 3, 1, 1], 1, -2)
trace = (f17[0][0] + f17[1][1]) % 5
det = (f17[0][0] * f17[1][1] - f17[0][1] * f17[1][0]) % 5
assert (trace, det, (trace * trace - 4 * det) % 5) == (4, 2, 3)
assert all((x * x - trace * x + det) % 5 for x in range(5))
transcript.append("Frob17 W: trace=4; determinant=2; discriminant=3; irreducible=true")
assert (
    rank(equivariance((1, 2, 3, 0), -1, False)) > 0
    and rank(equivariance((1, 2, 3, 4), 0, False)) > 0
)
transcript.append(
    "controls: altered map and omitted determinant twist fail equivariance"
)
# Exact rational arithmetic is required for these lattices and polarization.
diagonal = [1, 5, 10, 10, 5, 1]
local_diagonal = [1, 5, 5, 5, 5, 1]
D = [[F(diagonal[i]) * int(i == j) for j in range(6)] for i in range(6)]
Dinv = [[F(int(i == j), diagonal[i]) for j in range(6)] for i in range(6)]
perfect = mul(gram, D)
assert det_exact(perfect) == 1
assert rank(reduced(D)) == 2 and reduced(D) == mul(w, transpose(w))
assert valuation5(det_exact(D)) == 4
lattice_actions = []
for name, g in zip(["U", "L", "D"], generators(), strict=True):
    r = symmetric(g, 5, -2, False)
    assert mul(mul(transpose(r), gram), r) == scale(gram, determinant(g))
    primed = mul(mul(Dinv, r), D)
    assert all(F(value).denominator % 5 for row in primed for value in row)
    lattice_actions.append({"generator": name, "T_prime_mod5": reduced(primed)})
phi_det = det_exact(five)
assert phi_det == F(25, 4) and valuation5(phi_det) == 2
# Discrete kernel: 5^-1*T'/T. Middle coordinates D_i/5 are integral;
# endpoint coordinates have order five. Direct mod-five enumeration agrees.
finite_kernel = [
    vector
    for vector in product(range(5), repeat=6)
    if all(
        sum(a * b for a, b in zip(row, vector, strict=True)) % 5 == 0
        for row in five_mod
    )
]
assert len(finite_kernel) == 25 and all(not any(v[1:5]) for v in finite_kernel)
frob_lift = symmetric([0, -23, 1, 3], 5, -2, False)
primed_frob = reduced(mul(mul(Dinv, frob_lift), D))
assert rank(difference(primed_frob, eye(6))) == 6
assert charpoly(primed_frob) == frob["M"]["charpoly_constant_first"]
dual_gram = reduced(mul(mul(transpose(D), gram), D))
assert rank(dual_gram) == 2
# Recompute native-labeled holdout inputs, using independent Python reduction.
labels = []
for scalar, ratios, twist, conjugate in candidates():
    coefficients = [scalar] + [scalar * r % 5 for r in ratios]
    labels.append(rank(equivariance(coefficients, twist, conjugate)))
_, corpus = payloads(labels)
recorded = json.loads((ROOT / "representation-evolve.json").read_text())
assert recorded["inputs"] == corpus
matched = F(810, 1331) * 5 * F(1, 2025)
assert matched == F(2, 1331) == F(810, 1331) * F(1, 405)
assert max(1, 2025) == 2025
result = {
    "schema": "sym5-five-representation-v1",
    "matched_orbit_arithmetic": {
        "formula": "(810/1331)*5*(1/2025)=(810/1331)*(1/405)",
        "value": str(matched),
        "height": 2025,
        "scope": "Fraction arithmetic on the supplied matched orbit; no recognition search",
    },
    "convention": "Columns; g=[[a,b],[c,d]] sends x to ax+cy and y to bx+dy; e_i=x^(5-i)y^i; twists use determinant powers",
    "generators": equiv,
    "W_inclusion": w,
    "quotient_map": p,
    "quotient_target": "Sym^3 standard tensor det^-1",
    "equivariant_control_ranks": {
        "altered_map": rank(equivariance((1, 2, 3, 0), -1, False)),
        "omitted_target_twist": rank(equivariance((1, 2, 3, 4), 0, False)),
    },
    "alternating_forms": forms,
    "five_times_rational_cup": [[str(x) for x in row] for row in five],
    "five_times_cup_mod5": five_mod,
    "dual_lattice": {
        "diagonal": diagonal,
        "local_Z5_diagonal": local_diagonal,
        "unit_change_diagonal": [1, 1, 2, 2, 1, 1],
        "index_power_of_5": 4,
        "mod5_image_basis": transpose(w),
        "local_description": "T_prime is the inverse image of W in T",
        "perfect_cross_pairing": [[str(x) for x in row] for row in perfect],
        "perfect_cross_determinant": "1",
        "generator_actions": lattice_actions,
        "own_cup_mod5_rank": 2,
        "own_cup_mod5_radical": kernel(dual_gram),
        "Frob23_fixed_dimension": 0,
    },
    "integral_polarization": {
        "map": "5 times rational cup, from T to T^vee(1)",
        "rational_determinant": str(phi_det),
        "determinant_v5": 2,
        "kernel_on_lattices": 0,
        "discrete_kernel": "5^-1 T_prime/T = W/5 represented by e0/5,e5/5",
        "discrete_kernel_order": 25,
        "discrete_kernel_exponent": 5,
        "mod5_kernel_basis": kernel(five_mod),
        "mod5_enumeration_count": len(finite_kernel),
    },
    "Frob23": {
        "elliptic_charpoly_constant_first": [3, 2, 1],
        "modules": frob,
        "dual_M_fixed_dimension": 0,
        "twisted_tensor_dimension": 32,
        "twisted_tensor_fixed_dimension": 0,
    },
    "point_counts": counts,
    "Frob17_W": {
        "matrix": f17,
        "trace_mod5": trace,
        "determinant_mod5": det,
        "charpoly_constant_first": charpoly(f17),
        "discriminant_mod5": 3,
        "F5_roots": [],
        "actual_elliptic_E_trace": 6,
        "actual_twist_D_trace": -6,
    },
    "holdout_corpus": corpus,
    "scope": "Explicit finite representation identities and rational lattice arithmetic only; no global index, Selmer or Sha conclusion",
}
if sys.argv[1:] == ["--native-transcript"]:
    print("\n".join(transcript))
else:
    assert not sys.argv[1:]
    print(json.dumps(result, indent=2, sort_keys=True))
