"""Compare a trace cubic with the prescribed mirror cubic inside the base field."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import pari

from fricke_seed_product_order import BAD_PRIMES, canonical_json, supported_discriminant


HERE = Path(__file__).resolve().parent
X = pari("x")


def depressed(poly):
    a, b, c = [poly.polcoef(i) for i in (2, 1, 0)]
    return b - a*a/3, c - a*b/3 + 2*a**3/27


def root_counts(nf, fixed, other):
    """Return both orientation counts, or no counts for a singular/nonsquare input."""
    disc_fixed = pari.poldisc(fixed)
    disc_other = pari.poldisc(other)
    if not disc_other:
        return []
    square_roots = nf.nfroots(X**2 - disc_fixed*disc_other)
    if not len(square_roots):
        return []
    product_root = square_roots[0]
    p, q = depressed(fixed)
    b, c = depressed(other)
    # A real embedding and a nonzero square discriminant imply p,b are nonzero.
    assert p and b and product_root**2 == disc_fixed*disc_other
    counts = []
    for sign in (1, -1):
        resolvent = X**3 - 3*p*b*X - (27*q*c + sign*product_root)/2
        roots = nf.nfroots(resolvent)
        assert all(resolvent.subst("x", root) == 0 for root in roots)
        counts.append(len(roots))
    return sorted(counts)


def torus_trace_control(theta, radicand, fixed):
    """Construct a trace from a point with both relative norms one."""
    quadratic = X**2 - radicand
    delta = pari.Mod(X, quadratic)
    cubic = theta.mod()
    ratio = (theta + delta)/(theta - delta)
    # Divide the cube by its relative norm. Both factors have quadratic norm one.
    unit = ratio**3 * fixed.subst("x", delta)/fixed.subst("x", -delta)
    h0, h1 = [pari.trace(pari.Mod(unit.lift().polcoef(i, "x"), cubic)) for i in (0, 1)]
    assert h1
    a, b = 2*h0, h0**2 - radicand*h1**2
    trace_poly = X**3 - a*X**2 + (a+b-3)*X - (a*a-2*a-2*b+2)
    x_coordinate = (unit + 1/unit).lift()
    assert x_coordinate.poldegree("x") == 0
    x_coordinate = pari.Mod(x_coordinate.polcoef(0, "x"), cubic)
    assert trace_poly.subst("x", x_coordinate) == 0
    return trace_poly, a, b


def compute():
    files = ["fricke_seed_marked_field.json", "fricke_seed_mirror_field.json"]
    inputs = [(HERE / name).read_bytes() for name in files]
    marked, mirror = map(json.loads, inputs)
    assert mirror["marked_field_sha256"] == sha256(inputs[0]).hexdigest()
    base = pari.Polrev(marked["base_polynomial"], "z")
    nf = pari.nfinit([base, BAD_PRIMES])
    supported_discriminant(nf)
    assert nf.nf_get_sign()[0] > 0
    coeffs = [pari.Mod(pari.Polrev([pari(entry) for entry in row], "z"), base)
              for row in mirror["result"]["models"]["cubic"]["relative_nonleading_coefficients"]]
    fixed = pari.Polrev(coeffs + [1], "x")
    assert not len(nf.nfroots(fixed)) and len(nf.nfroots(X**2 - pari.poldisc(fixed))) == 2
    theta = pari.Mod(pari("y"), fixed.subst("x", pari("y")))
    changed = pari.charpoly(theta**2 + theta, "x")
    assert not len(nf.nfroots(changed))
    # The real cyclotomic cubic is inert at 17; our prescribed cubic splits
    # at the two previously identified degree-one places there.
    independent = X**3 + X**2 - 2*X - 1
    assert not len(nf.nfroots(independent)) and pari.poldisc(independent) == 49
    quad = [pari.Mod(pari.Polrev([pari(entry) for entry in row], "z"), base)
            for row in mirror["result"]["models"]["quadratic"]["relative_nonleading_coefficients"]]
    trace_poly, trace_sum, trace_norm = torus_trace_control(theta, quad[1]**2/4 - quad[0], fixed)
    integral = all(pari.denominator(nf.nfalgtobasis(value)) == 1 for value in (trace_sum, trace_norm))
    controls = {
        "mirror_torus_trace": trace_poly,
        "prescribed_generator": fixed,
        "changed_generator": changed,
        "independent_cyclotomic_cubic": independent,
        "split_cubic": X**3 - X,
        "singular_cubic": X**3,
        "nonsquare_discriminant": X**3 - 2,
    }
    counts = {name: root_counts(nf, fixed, poly) for name, poly in controls.items()}
    for name in ("prescribed_generator", "changed_generator", "mirror_torus_trace"):
        assert counts[name][0] == 0 and counts[name][1] > 0
    assert counts["independent_cyclotomic_cubic"] == counts["split_cubic"] == [0, 0]
    assert counts["singular_cubic"] == counts["nonsquare_discriminant"] == []
    return {"base_degree": int(base.poldegree()), "distinct_roots_per_resolvent": counts,
            "mirror_torus_control_has_integral_trace": bool(integral),
            "input_sha256": {n: sha256(data).hexdigest() for n, data in zip(files, inputs)}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = canonical_json(compute())
    if args.check:
        if data != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Cubic matching certificate differs from replay")
    else:
        print(data.decode(), end="")


if __name__ == "__main__":
    main()
