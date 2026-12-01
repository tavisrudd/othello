"""Verify the unit-trace cubic and the compact-place obstruction in the mirror field."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import AA, CyclotomicField, PolynomialRing, QQ, ZZ, gcd, pari

from fricke_seed_product_order import BAD_PRIMES, canonical_json, supported_discriminant


HERE = Path(__file__).resolve().parent


def check_trace_equations():
    """Check the symmetric identities over a function field and a cyclic sextic."""
    field = PolynomialRing(QQ, names=("u", "v")).fraction_field()
    u, v = field.gens()
    points = [u, v, 1 / (u * v)]
    h = sum(points)
    conjugate = sum(1 / point for point in points)
    a, b = h + conjugate, h * conjugate
    traces = [point + 1/point for point in points]

    def discriminant(roots):
        return ((roots[0] - roots[1]) * (roots[0] - roots[2]) * (roots[1] - roots[2]))**2

    assert discriminant(points) == (b + 6*a + 9)**2 - 4*(a + 3)**3
    assert discriminant(traces) == (h - conjugate)**2 * discriminant(points)
    # Dividing each Cayley coordinate by delta reduces the trace formula to delta=1.
    cayley = [(point + 1)/(point - 1) for point in points]
    trace_x = sum(cayley)
    norm_x = cayley[0] * cayley[1] * cayley[2]
    assert (h - 3) * (norm_x + trace_x) == 4 * (1 - trace_x)
    for point in points:
        x = point + 1 / point
        assert x**3 - a*x**2 + (a + b - 3)*x == a**2 - 2*a - 2*b + 2
        assert point * (x**2 - 1 - h*x + conjugate) == x + 1 - h
    # An independent integral example has g(X)=X^3+X^2-2X-1.
    z = CyclotomicField(7).gen()
    trace = z + z**2 + z**4
    x = z + 1/z
    assert trace**2 + trace + 2 == 0
    assert x**3 + x**2 - 2*x - 1 == 0
    assert (x + 1 - trace) / (x**2 - 1 - trace*x - 1 - trace) == z


def compute():
    names = ["fricke_seed_marked_field", "fricke_seed_mirror_field", "fricke_parity_descent"]
    inputs = {name: (HERE / (name + ".json")).read_bytes() for name in names}
    data = {name: json.loads(value) for name, value in inputs.items()}
    mirror = data["fricke_seed_mirror_field"]["result"]["models"]["quadratic"]
    octic = data["fricke_parity_descent"]["seed_line_field"]["polynomial_ascending"]
    z = pari("z")
    base, h, sqrt94, scale = pari.polcompositum(pari.Polrev(octic, "z"), z*z-94, 1)[0]
    assert base == pari.Polrev(data["fricke_seed_marked_field"]["base_polynomial"], "z")
    assert pari.Mod(z, base) == sqrt94 + scale*h
    conjugate_z = -sqrt94 + scale*h

    def conjugate(element):
        return element.lift().subst("z", conjugate_z)

    assert conjugate(h) == h and conjugate(sqrt94) == -sqrt94
    quad = [pari.Mod(pari.Polrev([pari(x) for x in row], "z"), base)
            for row in mirror["relative_nonleading_coefficients"]]
    constant, linear = quad
    d = linear**2 - 4*constant
    norm_d = d * conjugate(d)
    assert conjugate(norm_d) == norm_d
    base_field = pari.nfinit([base, BAD_PRIMES])
    supported_discriminant(base_field)
    coords = [ZZ(value) for value in base_field.nfalgtobasis(norm_d)]
    content = gcd(coords)
    denominator_bound = (content // content.squarefree_part()).isqrt()
    assert content == 2 * denominator_bound**2 and denominator_bound == 924

    polynomials = PolynomialRing(QQ, "z")
    roots = sorted(polynomials(base).roots(AA, multiplicities=False))
    assert len(roots) == 4
    embeddings = []
    for root in roots:
        partner = polynomials(conjugate_z.lift())(root)
        value = polynomials(d.lift())(root)
        paired_value = polynomials(norm_d.lift())(root)
        if value < 0:
            assert polynomials(d.lift())(partner) < 0
            assert paired_value > (36 * denominator_bound)**2
        embeddings.append({"base_root_floor": int(root.floor()),
                           "conjugate_root_index": roots.index(partner),
                           "discriminant_floor": int(value.floor()),
                           "relative_norm_discriminant_floor": int(paired_value.floor())})
    assert sum(row["discriminant_floor"] < 0 for row in embeddings) == 2
    check_trace_equations()
    return {"schema": 1, "input_sha256": {k: sha256(v).hexdigest() for k, v in inputs.items()},
            "relative_norm_content": int(content), "maximum_rational_norm_denominator":
            int(denominator_bound), "real_embeddings": embeddings,
            "symbolic_trace_identities": True, "cyclotomic_unit_control": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = canonical_json(compute())
    if args.check:
        if result != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Torus unit-trace certificate differs from replay")
    else:
        print(result.decode(), end="")


if __name__ == "__main__":
    main()
