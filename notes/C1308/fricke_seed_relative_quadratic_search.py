"""Test norm-one ratios from mixed integral elements of the mirror field."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path

from sage.all import NumberField, PolynomialRing, QQ, QuadraticField, pari, prod

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_product_order import BAD_PRIMES, BASE_DEGREE, canonical_json, supported_discriminant
from fricke_seed_projected_trace import MarkedTrace
from fricke_seed_trace_ideal import analyze_cubic
from fricke_seed_virtual_screen import (
    exact_norm_trace, remove_prime_support, shared_prime_support, signed_orbit_counts,
)


HERE = Path(__file__).resolve().parent
CUBIC_COUNT = 12
QUADRATIC_COUNT = 8
SHIFT = 2


def tangent_norm_tests(base, mirror, line):
    """Check the two coefficient squares proposed by the doubling identity."""
    z = pari("z")
    compositum, _, a, _ = pari.polcompositum(pari.Polrev(line, "z"), z*z-94, 1)[0]
    assert compositum == base
    rationals = PolynomialRing(QQ, "z")
    field = NumberField(rationals(base), "zeta")
    polynomials = PolynomialRing(field, "x")
    raw = polynomials([field([QQ(v) for v in row]) for row in
                       mirror["raw_marked_line_cubic_nonleading_coefficients"]]+[1])
    cubic = field.extension(raw, "xP")
    x = cubic.gen()
    root_a = cubic(field(rationals(a.lift())))
    seed = QuadraticField(94, "a")
    curve = velu_quotient(parameter(seed.gen()-11)).codomain()

    def coefficient(value):
        return cubic(value[0]+root_a*value[1])

    def evaluate(polynomial):
        return sum(coefficient(value)*x**i for i, value in enumerate(polynomial.list()))

    def multiply_x(index):
        mapping = curve.scalar_multiplication(index).x_rational_map()
        return evaluate(mapping.numerator())/evaluate(mapping.denominator())

    f = x**3+coefficient(curve.a4())*x+coefficient(curve.a6())
    derivative = 3*x*x+coefficient(curve.a4())
    twice = multiply_x(2)
    assert derivative**2/(4*f)-2*x == twice
    results = []
    for index in (1, 4):
        other = multiply_x(index)
        candidate = -4*(2*x+other)/7
        assert derivative**2+7*f*candidate == 4*f*(twice-other)
        norm = candidate.absolute_norm()
        results.append({
            "comparison_multiple": index,
            "norm_square": bool(norm.is_square()),
            "norm_positive": bool(norm > 0),
            "norm_bad_prime_valuations": [[p, int(norm.valuation(p))] for p in BAD_PRIMES],
            "norm_sha256": sha256(str(norm).encode()).hexdigest(),
        })
    return results


def exact_ratio_sample(data, models, base, cubic, radicand, a, b):
    encoded = [str((-radicand).lift().polcoef(i, "z")) for i in range(BASE_DEGREE)]
    model = MarkedTrace({
        "base_polynomial": data["base_polynomial"],
        "cubic_over_KH": models["cubic"]["relative_nonleading_coefficients"],
        "quadratic_over_KH": [encoded, []],
    })
    a, b = pari.Mod(a, cubic), pari.Mod(b, cubic)

    def cubic_action(value):
        return pari.Mod(value, cubic).lift().subst("y", model.orbit_x[1])

    n = a*a-radicand*b*b
    v = ((a*a+radicand*b*b)/n, 2*a*b/n)
    assert v[0]**2-radicand*v[1]**2 == 1
    u = model.multiply(v, (cubic_action(v[0]), -cubic_action(v[1])))
    assert u[0]**2-radicand*u[1]**2 == 1
    qu = tuple(map(cubic_action, u))
    qqu = tuple(map(cubic_action, qu))
    assert model.multiply(u, model.multiply(qu, qqu)) == (1, 0)
    difference = b*cubic_action(a)-a*cubic_action(b)
    assert 2*u[0]-2 == 4*radicand*difference*difference/(n*cubic_action(n))
    trace = analyze_cubic(base, (2*u[0]).charpoly("x"))
    return {key: trace[key] for key in ("s_integral", "smith_outside_s_bits",
                                        "smith_outside_s_sha256")}


def compute(data, mirror, line):
    z, y = map(pari, ("z", "y"))
    base = pari.Polrev(data["base_polynomial"], "z")
    models = mirror["models"]

    def load(name):
        relative = pari.Polrev([
            pari.Mod(pari.Polrev([pari(v) for v in row], "z"), base)
            for row in models[name]["relative_nonleading_coefficients"]
        ]+[1], "y")
        absolute = pari.Polrev(models[name]["absolute_polynomial_ascending"], "z")
        nf = pari.nfinit([absolute, BAD_PRIMES])
        supported_discriminant(nf)
        root = pari.Mod(y, relative)
        assert absolute.subst("z", root) == 0
        return relative, [pari.Mod(v.lift().subst("z", root), relative).lift()
                          for v in nf.nf_get_zk()]

    cubic, x_basis = load("cubic")
    quadratic, y_basis = load("quadratic")
    radicand = quadratic.polcoef(1, "y")**2-4*quadratic.polcoef(0, "y")
    x_options = [(i, v) for i, v in enumerate(x_basis) if v.poldegree("y") > 0][:CUBIC_COUNT]
    y_unique = {}
    for i, value in enumerate(y_basis):
        coefficient = value.polcoef(1, "y")
        if coefficient:
            y_unique.setdefault(min(str(coefficient), str(-coefficient)), (i, coefficient))
    y_options = list(y_unique.values())[:QUADRATIC_COUNT]
    assert len(x_options) == CUBIC_COUNT and len(y_options) == QUADRATIC_COUNT

    bad_product = prod(BAD_PRIMES)
    mapped = {}
    groups = defaultdict(list)
    unresolved = []
    digest = sha256()
    best = None
    for i, a in x_options:
        for j, b in y_options:
            for shift in range(-SHIFT, SHIFT+1):
                key = (i, j, shift)
                shifted = a+shift
                norm, derivative = exact_norm_trace(shifted, b, -radicand, pari(0), cubic)
                clean = remove_prime_support(abs(norm), bad_product*derivative)
                if clean.nth_root(7, truncate_mode=True)[1]:
                    unresolved.append(key)
                candidate = (int(clean.nbits()), key)
                if best is None or candidate < best:
                    best = candidate
                digest.update(canonical_json([key, str(norm), str(derivative), str(clean)]))
                groups[abs(norm)].append((key, clean))
                mapped[key] = (shifted, b)

    def orbit_row(key):
        a, b = mapped[key]
        return tuple([pari.Mod(a.polcoef(i, "y"), base) for i in range(3)]
                     + [pari.Mod(v, base) for v in (b, 0, 0)])

    exception_groups = signed_orbit_counts(
        {norm: (None, terms) for norm, terms in groups.items()},
        orbit_row, base, cubic, -radicand, pari(0), line,
    )
    private_bits = []
    unresolved_groups = []
    for terms, shared in zip(groups.values(), shared_prime_support(list(groups))):
        for key, clean in terms:
            private = remove_prime_support(clean, shared)
            private_bits.append(int(private.nbits()))
            if private.nth_root(7, truncate_mode=True)[1]:
                unresolved_groups.append(key)

    sample = exact_ratio_sample(data, models, base, cubic, radicand, *mapped[best[1]])
    return {
        "cubic_basis_indices": [i for i, _ in x_options],
        "quadratic_basis_indices": [i for i, _ in y_options],
        "shift_interval": [-SHIFT, SHIFT],
        "candidate_count": len(mapped),
        "unresolved_simple_root_checks": unresolved,
        "absolute_norm_groups": len(groups),
        "groups_with_multiple_signed_orbits": exception_groups,
        "unresolved_private_shift_terms": unresolved_groups,
        "private_cofactor_bit_range": [min(private_bits), max(private_bits)],
        "ordered_norm_trace_residual_sha256": digest.hexdigest(),
        "smallest_simple_root_cofactor_bits_and_terms": best,
        "exact_norm_one_ratio_sample": sample,
        "tangent_identity_square_tests": tangent_norm_tests(base, mirror, line),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()
    marked = (HERE / "fricke_seed_marked_field.json").read_bytes()
    mirror = (HERE / "fricke_seed_mirror_field.json").read_bytes()
    parity = (HERE / "fricke_parity_descent.json").read_bytes()
    data = json.loads(mirror)
    assert data["marked_field_sha256"] == sha256(marked).hexdigest()
    assert data["line_field_source_sha256"] == sha256(parity).hexdigest()
    line = json.loads(parity)["seed_line_field"]["polynomial_ascending"]
    pari.allocatemem(64_000_000, 700_000_000, silent=True)
    output = canonical_json({
        "schema": 1, "fixed_support_primes": BAD_PRIMES,
        "marked_field_sha256": sha256(marked).hexdigest(),
        "mirror_field_sha256": sha256(mirror).hexdigest(),
        "line_field_source_sha256": sha256(parity).hexdigest(),
        "result": compute(json.loads(marked), data["result"], line),
    })
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Relative quadratic search certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
