"""Minimize the native ternary cover at its finite places."""

import argparse
from hashlib import sha256
from itertools import product
from pathlib import Path

from sage.all import EllipticCurve, PolynomialRing, diagonal_matrix
from sage.all import identity_matrix, matrix, vector
from sage.schemes.toric.weierstrass import WeierstrassForm

from fricke_seed_three_cover import cover_model
from fricke_seed_product_order import canonical_json


HERE = Path(__file__).resolve().parent


def coefficients(element):
    return [str(c) for c in element.list()]


def jacobian(form):
    field = form.base_ring()
    short = WeierstrassForm(form, variables=form.parent().gens())
    return EllipticCurve(field, short)


def content(form, prime):
    return min(c.valuation(prime) for c in form.coefficients())


def alignment(form, prime):
    """Lift the singular point or line with a globally unimodular matrix."""
    field = form.base_ring()
    residue = prime.residue_field()
    assert prime.residue_class_degree() == 1
    ring = PolynomialRing(residue, names=form.parent().variable_names())
    reduced = ring({monomial: residue(c) for monomial, c in form.dict().items()})
    gradient = [reduced.derivative(variable) for variable in ring.gens()]
    points = []
    for i in range(3):
        for tail in product(list(residue), repeat=2-i):
            point = (residue(0),)*i + (residue(1),) + tail
            if not reduced(*point) and not any(g(*point) for g in gradient):
                points.append(point)
    singular = matrix(residue, points)
    dimension = singular.rank()
    standard = identity_matrix(field, 3).rows()
    if dimension == 1:
        point = vector(field, [int(c) for c in points[0]])
        pivot = next(i for i in range(3) if point[i])
        assert point[pivot] == 1
        other = [standard[i] for i in range(3) if i != pivot]
        return "point", matrix(field, [point, *other]).transpose()

    assert dimension == 2 and len(points) == residue.cardinality()+1
    normal, = singular.right_kernel().basis()
    pivot = next(i for i in range(3) if normal[i])
    normal = [int(c/normal[pivot]) for c in normal]
    line = [standard[i]-normal[i]*standard[pivot] for i in range(3) if i != pivot]
    return "line", matrix(field, [*line, standard[pivot]]).transpose()


def minimize():
    """Return the minimized form, its map to original coordinates and replay data."""
    target, _, d, slope, constant, _, _, alpha, _, _ = cover_model()
    field = target.base_field()
    assert field.class_number(proof=True) == 1
    assert field.pari_bnf(proof=True).bnfcertify() == 1
    ring = PolynomialRing(field, names=("u", "v", "w"))
    u, v, w = ring.gens()
    variables = vector(ring, ring.gens())
    real, imaginary = alpha.list()
    norm_term = slope*(u*u-d*v*v)*w + constant*w**3
    original = real*(3*u*u*v+d*v**3) + imaginary*(u**3+3*d*u*v*v) - norm_term
    assert field.ideal(original.coefficients()) == field.ideal(1)
    trivial = 3*u*u*v + d*v**3 - norm_term
    elliptic = jacobian(trivial)
    # A cube root of alpha of relative norm one changes the binary coordinates
    # with determinant one over an algebraic closure. Check both invariants too.
    assert jacobian(original).ainvs() == elliptic.ainvs()
    source = EllipticCurve(field, [c.galois_conjugate() for c in target.ainvs()])
    assert elliptic.is_isomorphic(source)

    model = original
    transform = identity_matrix(field, 3)
    scale = field(1)
    steps = []
    initial_discriminant = elliptic.discriminant()
    for prime, valuation in field.ideal(initial_discriminant).factor():
        minimal_valuation = source.local_data(prime).discriminant_valuation()
        level, remainder = divmod(valuation-minimal_valuation, 12)
        assert level >= 0 and remainder == 0
        if not level:
            continue
        uniformizer = prime.gens_reduced()[0]
        assert field.ideal(uniformizer) == prime
        p = int(prime.smallest_integer())
        a_residue = int(prime.residue_field()(field.gen()))
        record = {"p": p, "sqrt94_residue": a_residue, "initial_level": int(level), "steps": []}
        while level:
            extra = content(model, prime)
            attempts = 0
            while extra == 0:
                attempts += 1
                assert attempts <= 4
                kind, change = alignment(model, prime)
                assert abs(change.det()) == 1
                if kind == "point":
                    change *= diagonal_matrix(field, [1/uniformizer, 1, 1])
                    factor = uniformizer
                else:
                    change *= diagonal_matrix(field, [1, 1, uniformizer])
                    factor = 1/uniformizer
                assert (factor*change.det()).valuation(prime) == 0
                model = factor*model(*(change*variables))
                transform *= change
                scale *= factor
                extra = content(model, prime)
                assert extra >= 0
                record["steps"].append([kind, int(extra)])
            assert 0 < extra <= level
            level -= extra
            model /= uniformizer**extra
            scale /= uniformizer**extra
        steps.append(record)

    assert model == scale*original(*(transform*variables))
    assert field.ideal(model.coefficients()).is_integral()
    final = jacobian(model)
    assert final.discriminant() == initial_discriminant*(scale*transform.det())**12
    assert field.ideal(final.discriminant()) == field.ideal(source.discriminant())
    return model, transform, scale, steps, initial_discriminant, final.discriminant()


def compute():
    model, transform, scale, steps, initial, final = minimize()
    assert steps == [
        {"p": 3, "sqrt94_residue": 2, "initial_level": 2, "steps": [["point", 1], ["point", 1]]},
        {"p": 3, "sqrt94_residue": 1, "initial_level": 1, "steps": [["line", 0], ["line", 1]]},
    ]
    model_terms = [[list(m), coefficients(c)] for m, c in sorted(model.dict().items())]
    return {
        "schema": 1,
        "cover_source_sha256": sha256((HERE / "fricke_seed_three_cover.py").read_bytes()).hexdigest(),
        "initial_discriminant_norm_abs": str(abs(initial.norm())),
        "final_discriminant_norm_abs": str(abs(final.norm())),
        "minimized_model_sha256": sha256(canonical_json(model_terms)).hexdigest(),
        "original_coordinates_from_minimized": [[coefficients(c) for c in row] for row in transform],
        "equation_scale": coefficients(scale),
        "level_reductions": steps,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = canonical_json(compute())
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Finite cover minimization differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
