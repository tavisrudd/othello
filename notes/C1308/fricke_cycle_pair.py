"""Check the Fricke isogeny and the two local specializations over Q(sqrt(94))."""
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing, QuadraticField, matrix


def parameter(u):
    return (5 * u**2 - 729) / (u**2 - 5)


def velu_quotient(z):
    field = z.parent()
    d = z - 5
    root = EllipticCurve(field, [
        -27 * d**2 * (z + 3) * (z + 27),
        54 * d**3 * (z + 27) * (z**2 + 18 * z - 27),
    ])
    x = PolynomialRing(field, "x").gen()
    return root.isogeny(x - 3 * d * (z + 27))


def fricke_map(u, quotient, reciprocal_quotient):
    # The reciprocal square root scales coordinates from C_w to B_z.
    v = 27 / u
    scale = 3 * v / parameter(v)
    source = reciprocal_quotient.codomain()
    root = quotient.domain()
    change = next(f for f in source.isomorphisms(root)
                  if f.scaling_factor() == 1 / scale)
    return quotient * change


def local_data(prime, seed):
    field = GF(prime)
    u = field(7)
    assert u**2 + 22 * u + 27 == 0
    z = parameter(u)
    quotient = velu_quotient(z).codomain()
    seed_curve = EllipticCurve(field, seed["minimal_model"])
    assert field(z) == field(-11) and quotient.is_isomorphic(seed_curve)
    trace = int(quotient.trace_of_frobenius())
    return {"prime": prime, "u": int(u), "z": int(z), "elliptic_trace": trace}


def twisted_symmetric_fifth_determinant(prime, trace):
    field = GF(7)
    companion = matrix(field, [[0, -prime], [1, trace]])
    x, y = PolynomialRing(field, names=("x", "y")).gens()
    a, b, c, d = companion.list()
    basis = [x ** (5 - i) * y ** i for i in range(6)]
    images = [(a*x + c*y) ** (5 - i) * (b*x + d*y) ** i for i in range(6)]
    symmetric_fifth = matrix(field, [[f.monomial_coefficient(m) for m in basis]
                                      for f in images])
    return int((1 - symmetric_fifth / field(prime)**2).det())


def main():
    seed = json.loads(Path(__file__).with_name("rational_pair_97.json").read_text())
    field = QuadraticField(94, "b")
    u = -11 + field.gen()
    v = u.galois_conjugate()
    assert u * v == 27 and parameter(u) * parameter(v) == 729
    quotient = velu_quotient(parameter(u))
    conjugate = velu_quotient(parameter(v))
    target = quotient.codomain()
    forward = fricke_map(u, quotient, conjugate)
    backward = fricke_map(v, conjugate, quotient)
    triple = target.scalar_multiplication(3)
    composition = forward * backward
    assert composition.x_rational_map() == triple.x_rational_map()
    assert composition.scaling_factor() == triple.scaling_factor() == 3

    local = [local_data(p, seed) for p in (5, 23)]
    assert [row["elliptic_trace"] for row in local] == [-3, 3]
    assert seed["ell"] == 7 and seed["row_at_23"][0] is None
    field23 = GF(23)
    reduced = velu_quotient(parameter(field23(7))).codomain()
    point = reduced(seed["row_at_23"][1])
    assert point.order() == 7

    determinant = twisted_symmetric_fifth_determinant(5, local[0]["elliptic_trace"])
    assert determinant == 1 and not GF(7)(3).is_square()
    residue = GF(49, "h")
    norm_fibre = [a for a in residue if a**8 == residue(27)]
    assert len(norm_fibre) == 8
    for a in norm_fibre:
        reduction = velu_quotient(parameter(a)).codomain()
        assert reduction.discriminant() != 0

    result = {
        "good_residues_above_7": len(norm_fibre),
        "u_minimal_polynomial": [27, 22, 1],
        "field_radicand": 94,
        "conjugate_composition": int(composition.scaling_factor()),
        "normalized_square_on_symmetric_fifth": (3**5) // (9**2),
        "local_comparisons": local,
        "det_one_minus_frob5_mod_7": determinant,
        "order_of_B_graph_at_23": int(point.order()),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
