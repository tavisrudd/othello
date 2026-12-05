"""Replay the actual source polynomial prefixes with exact rational arithmetic."""

import ast
from fractions import Fraction as F
import json
from math import comb
from pathlib import Path
import sys
from algebra import Arb, Poly, Q, series

ROOT = Path(__file__).resolve().parent


def tree(name):
    return ast.parse((ROOT.parent / "green" / name).read_text())


def function(name, fn):
    return next(
        n for n in tree(name).body if isinstance(n, ast.FunctionDef) and n.name == fn
    )


def execute(nodes, env):
    exec(
        compile(
            ast.Module(body=nodes, type_ignores=[]),
            "<pinned polynomial source>",
            "exec",
        ),
        env,
    )


def assigned(node, name):
    return isinstance(node, ast.Assign) and any(
        isinstance(t, ast.Name) and t.id == name for t in node.targets
    )


env = {
    "acb": Q.cast,
    "arb": Arb,
    "acb_poly": Poly,
    "series": series,
    "comb": comb,
    "Fraction": F,
}
for node in tree("periods.py").body:
    if isinstance(node, ast.Assign) and any(
        isinstance(t, ast.Name)
        and t.id in ("SCALE", "BRANCH_LEADING", "BRANCH_VALUE", "SOURCE_COEFFICIENTS")
        for t in node.targets
    ):
        execute([node], env)
execute(
    [
        function("periods.py", "candidate"),
        function("periods.py", "cup"),
        function("infinity.py", "moving_connection"),
        function("infinity.py", "evaluate_columns"),
    ],
    env,
)
coeffs = env["candidate"]()
assert coeffs[-1] == Q(1)
env["coeffs"] = coeffs
# The moving symmetric columns have inverse-binomial cup, whereas the
# flat-coordinate cup in periods.py has binomial coefficients.
cup_checks = []
for p, q, r, w in [(F(1), F(2), F(1), F(3)), (F(2), F(1), F(0), F(1))]:
    columns = env["evaluate_columns"](p, q, r, w)
    delta = p * w - q * r
    for i in range(6):
        for j in range(6):
            actual = env["cup"](columns[i], columns[j])
            expected = (-1) ** i * delta**5 / F(comb(5, i)) if i + j == 5 else 0
            assert actual == expected
    cup_checks.append(
        {
            "period_determinant": str(delta),
            "slot_23_cup": str(env["cup"](columns[2], columns[3])),
        }
    )


def chart(kind):
    local = dict(env)
    body = (
        function("cusp.py", "gauge").body
        if kind == "type_II_plus"
        else function("infinity.py", "regular_system").body
    )
    stop = next(i for i, node in enumerate(body) if assigned(node, "G"))
    execute(body[: stop + 1], local)
    D = local["D"] if kind == "type_II_plus" else local["den"]
    a, b, c = (local[k] for k in ("a", "b", "c"))
    forcing = (
        local["source"]
        if kind == "type_II_plus"
        else local["f"] * local["T"] * local["L"]
    )
    t = local["r"] if kind == "type_II_plus" else local["s"]
    G = local["G"]
    moving = local["moving_connection"]
    nums = [
        D * (t * g.derivative() - 5 * g) + t * h
        for g, h in zip(G, moving(G, a, b, c), strict=True)
    ]
    nums[0] += forcing
    assert all(not q[k] for q in nums for k in range(6))
    assert all(local["g5"][i] == Q() for i in range(1, 6))
    assert all(local["g3"][i] == Q() for i in range(2, 6))
    assert all(local["g1"][i] == Q() for i in range(3, 6))
    assert local["B"][0] == Q()
    b1 = local["B"][1].rational()
    f0 = local["F"][0].rational()
    g12 = local["g1"][2].rational()
    assert g12 == F(4, 3) * f0 * b1 * b1
    gauge = [Poly({k - 5: v for k, v in g.data.items()}) for g in G]
    # Use polynomial numerators, so no series truncation can affect this identity.
    covariant = [
        D * g.derivative() + h
        for g, h in zip(gauge, moving(gauge, a, b, c), strict=True)
    ]
    cup = sum(
        ((-1) ** i / F(comb(5, i))) * gauge[i] * covariant[5 - i] for i in range(6)
    )
    expected = F(3, 10) * g12 * g12 * Poly({-2: 1}) * b
    assert cup.same(expected)
    residue = F(1024) * F(3, 10) * g12 * g12 * b1
    assert residue == (-87480 if kind == "type_II_plus" else -135000)
    # Corrupt exactly the last polar coefficient; the original equation must fail.
    corrupted = G[:]
    corrupted[2] = corrupted[2] + Poly({4: 1})
    control = [
        D * (t * g.derivative() - 5 * g) + t * h
        for g, h in zip(corrupted, moving(corrupted, a, b, c), strict=True)
    ]
    control[0] += forcing
    assert any(q[k] for q in control for k in range(6))
    record = {
        "chart": kind,
        "b1": str(b1),
        "F0": str(f0),
        "g1_slot2": str(g12),
        "g5": [str(x.rational()) for x in local["g5"]],
        "g3": [str(x.rational()) for x in local["g3"]],
        "g1": [str(x.rational()) for x in local["g1"]],
        "connection_series": {
            k: [str(local[k][j].rational()) for j in range(5)] for k in ("A", "B")
        },
        "source_series": [str(local["F"][j].rational()) for j in range(5)],
        "polar_coefficients_zero": list(range(6)),
        "cup_identity": "Q_alg(g,D dg+Conn(g)) = (3/10) g1[2]^2 t^-2 b(t)",
        "two_pi_i_residue": str(residue),
        "D0": {"rational": str(D[0].a), "sqrt27": str(D[0].b)},
        "b_numerator_t1": {"rational": str(b[1].a), "sqrt27": str(b[1].b)},
        "forcing_numerator_t0": {
            "rational": str(forcing[0].a),
            "sqrt27": str(forcing[0].b),
        },
    }
    return record, local, D, nums, control


records = []
internals = []
for name in ("type_II_plus", "infinity"):
    rec, *parts = chart(name)
    records.append(rec)
    internals.append(parts)
assert F(records[0]["b1"]) == F(-15625, 39204)
assert F(records[0]["F0"]) == F(770301940419, 6103515625)
assert F(records[0]["g1_slot2"]) == F(2673, 100)
# Reflection uses u=-(sqrt(27)+r^6), du=-6r^5 dr. Both signs cancel.
# Check the actual regularized numerator polynomials by substituting the
# reflected coordinate in their construction, not by negating a residue.
local = internals[0][0]
r = local["r"]
rho = Q(0, 1)
u_minus = -(rho + r**6)
v = u_minus * u_minus - 27
T = 22 + v
L = -594 + 5 * v
M = 32 * (2 * rho + r**6)
D = T * L * M
aminus = (-Q(1) / 6) * (-u_minus) * (L * r**6 * M + 15 * T * r**6 * M + 64 * T * L)
a0 = D + 6 * aminus
aminus = Poly(a0.coeffs()[1:])
bminus = (Q(env["SCALE"] ** 2) / 3) * r * (-u_minus)
cminus = (
    6
    * r**3
    * (
        (-Q(27 * 704**2) / (3 * env["SCALE"] ** 4))
        * (Q(env["SCALE"] ** 2) / 18)
        * M
        * (L + 243 * T)
        * (-u_minus)
    )
)
pp = sum(c * (u_minus**2 / 27) ** i for i, c in enumerate(coeffs))
fminus = (
    (6 * Q(env["BRANCH_LEADING"]) * 27**5 / Q(env["SCALE"]) ** 5)
    * (-u_minus)
    * pp
    * T
    * L
)
for reflected, positive in [
    (D, local["D"]),
    (aminus, local["a"]),
    (bminus, local["b"]),
    (cminus, local["c"]),
    (fminus, local["source"]),
]:
    assert reflected.same(positive)
# Rational logarithm coefficients: pullback degree six at either type-II point;
# infinity residue of d log(u^2-a) is -2. This is local residue algebra only.
type_ii = F(records[0]["two_pi_i_residue"]) / 6
infinity = F(records[1]["two_pi_i_residue"])
other = (-infinity - 2 * type_ii) / 2
assert (type_ii, other, infinity) == (-14580, 82080, -135000)
assert -2 * (type_ii + other) == infinity
# The infinity supplement becomes the same two paired logarithms, plus
# the coordinate logarithm cancelling -135000 log|s|.
assert -2 * type_ii - 2 * other == infinity
supplement = function("infinity.py", "log_supplement").body[0]
expected_supplement = (
    ast.parse(
        "def supplement(s):\n return -14580*abs(1-27*s**2).log()+82080*abs(1-5*s**2).log()"
    )
    .body[0]
    .body[0]
)
assert ast.dump(supplement, include_attributes=False) == ast.dump(
    expected_supplement, include_attributes=False
)
printed = (ROOT.parent.parent / "sections/green-continuation.tex").read_text()
assert r"-6\cdot14580/(2\pi i)" in printed
assert r"-135000/(2\pi i)" in printed
assert r"-14580\log|1-27s^2|+82080\log|1-5s^2|" in printed
normalizations = {
    "scope": "Arithmetic on the manuscript inputs only; candidate isolation belongs to the existing lattice certificate",
    "inputs": {
        "height_to_frame": "-7680",
        "log_coefficient": "82080",
        "reciprocal_degree": "243",
        "finite_height": "496/45",
        "candidate_cusp_height": "69984",
    },
    "tate_valuation": {"formula": "-7680*82080", "value": str(-7680 * other)},
    "reciprocal_scalar": {
        "formula": "-7680*(82080/243+496/45)",
        "value": str(-7680 * (other / 243 + F(496, 45))),
    },
    "candidate_cusp_exponent": {"formula": "7680*69984", "value": str(F(7680) * 69984)},
}
assert normalizations["tate_valuation"]["value"] == "-630374400"
assert normalizations["reciprocal_scalar"]["value"] == "-2678784"
assert normalizations["candidate_cusp_exponent"]["value"] == "537477120"
result = {
    "normalization_conversions": normalizations,
    "schema": "diagonal-gauge-algebra-v1",
    "source_coefficients_z": list(env["SOURCE_COEFFICIENTS"]),
    "source_coefficients_X": [
        str((coeffs[i] * env["BRANCH_LEADING"] * 27 ** (5 - i)).rational())
        for i in range(6)
    ],
    "SCALE": env["SCALE"],
    "BRANCH_LEADING": env["BRANCH_LEADING"],
    "BRANCH_VALUE": env["BRANCH_VALUE"],
    "normalized_source_coefficients_X_over_27": [str(x.rational()) for x in coeffs],
    "cup_basis_checks": cup_checks,
    "charts": records,
    "reflection": {
        "coordinate": "u=-(sqrt(27)+r^6)",
        "polynomial_numerators_identical": True,
        "cover_residue": "-87480",
        "base_residue": "-14580",
    },
    "log_residue_numerators": {
        "type_II_plus": "-14580",
        "type_II_minus": "-14580",
        "u_plus_sqrt5": "82080",
        "u_minus_sqrt5": "82080",
        "s_zero": "-135000",
    },
    "scope": "Exact local polynomial, gauge and residue algebra; no analytic estimates, geometric identification or global Haar comparison",
}


def finite_rank(a, p, rho):
    a = [[x.mod(p, rho) for x in row] for row in a]
    pivot = 0
    for col in range(len(a[0])):
        row = next((r for r in range(pivot, len(a)) if a[r][col]), None)
        if row is None:
            continue
        a[pivot], a[row] = a[row], a[pivot]
        inverse = pow(a[pivot][col], -1, p)
        a[pivot] = [x * inverse % p for x in a[pivot]]
        for k in range(pivot + 1, len(a)):
            factor = a[k][col]
            a[k] = [(x - factor * y) % p for x, y in zip(a[k], a[pivot], strict=True)]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


if sys.argv[1:] == ["--finite"]:
    for p in (23, 47):
        rho = next(x for x in range(1, p) if x * x % p == 27 % p)
        for number, index in ((0, 0), (1, 0), (2, 1)):
            local, D, nums, control = internals[index]
            for bad, polys in enumerate((nums, control)):
                rank = finite_rank(
                    [[poly[k] for k in range(6)] for poly in polys], p, rho
                )
                b = local["B"][1]
                f = local["F"][0]
                g = local["g1"][2] + bad
                residue = Q(F(1536, 5)) * g * g * b
                print(
                    p,
                    number,
                    bad,
                    rank,
                    b.mod(p, rho),
                    f.mod(p, rho),
                    residue.mod(p, rho),
                )
else:
    assert not sys.argv[1:]
    print(json.dumps(result, indent=2, sort_keys=True))
