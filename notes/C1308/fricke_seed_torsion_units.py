"""Verify the local arithmetic for simultaneous inversion on torsion."""
import json

from sage.all import PolynomialRing, QuadraticField, QQ

from fricke_cycle_pair import parameter, velu_quotient


def short_models():
    """Derive the normalized Vélu coefficients and discriminant over Q(z)."""
    z = PolynomialRing(QQ, "z").gen()
    a = -27 * (z + 3) * (z + 27)
    b = 54 * (z + 27) * (z**2 + 18*z - 27)
    kernel = 3 * (z + 27)
    assert kernel**3 + a*kernel + b == 108**2 * (z + 27)
    target_a = -9*a - 30*kernel**2
    target_b = -27*b - 42*a*kernel - 70*kernel**3
    assert target_a == -27 * (z + 27) * (z + 243)
    assert target_b == 54 * (z + 27) * (z**2 - 486*z - 19683)
    discriminant = -16 * (4*target_a**3 + 27*target_b**2)
    assert discriminant == 6**12 * (z + 27)**2 * z**3
    dual_x = -3 * kernel
    assert dual_x**3 + target_a*dual_x + target_b == -432*z**2*(z + 27)
    return target_a, target_b, discriminant, dual_x


def good_frobenius(curve, prime, image_prime):
    """Count a good fibre independently and verify its irreducible Frobenius."""
    residue_field = prime.residue_field()
    p = int(residue_field.characteristic())
    assert prime.residue_class_degree() == 1 and curve.discriminant().valuation(prime) == 0
    coefficient_a, coefficient_b = (residue_field(value) for value in (curve.a4(), curve.a6()))
    square_fibres = [0] * p
    for y in range(p):
        square_fibres[y*y % p] += 1
    a, b = int(coefficient_a), int(coefficient_b)
    n_points = 1 + sum(square_fibres[(x**3 + a*x + b) % p] for x in range(p))
    assert n_points == curve.change_ring(residue_field).cardinality()
    trace = p + 1 - n_points
    discriminant = (trace**2 - 4*p) % image_prime
    assert pow(discriminant, (image_prime - 1)//2, image_prime) == image_prime - 1
    return {
        "prime": p,
        "a_residue": int(residue_field(curve.base_field().gen())),
        "reduced_A_B": [int(coefficient_a), int(coefficient_b)],
        "point_count": n_points,
        "trace": trace,
        "image_prime": image_prime,
        "discriminant_mod_image_prime": discriminant,
    }


def adelic_witnesses(field, a, u, z, curve):
    """Check the good Frobenius, tame transvections and the family congruence."""
    primes = {
        p: next(prime for prime in field.primes_above(p) if prime.residue_field()(a) == root)
        for p, root in ((5, 2), (13, 9), (47, 0), (349, 276))
    }
    assert all((u**2 - 5).valuation(prime) == 0 for prime in primes.values())
    family = {
        "parameter_modulus": 13 * 47 * 349**2,
        "with_fricke_cycle_modulus": 115 * 13 * 47 * 349**2,
        "local_z_residues": {str(p): int(prime.residue_field()(z)) for p, prime in primes.items()},
        "local_u_square_minus_5_residues": {
            str(p): int(prime.residue_field()(u**2 - 5)) for p, prime in primes.items()
        },
        "valuation_z_plus_27_at_47": int((z + 27).valuation(primes[47])),
    }
    assert family["valuation_z_plus_27_at_47"] == 1

    prime = primes[349]
    assert prime.residue_class_degree() == 1
    assert curve.a4().valuation(prime) == curve.a6().valuation(prime) == 0
    valuations = tuple(int(value.valuation(prime)) for value in (
        z, curve.c4(), curve.discriminant(), curve.j_invariant()
    ))
    assert valuations == (1, 0, 3, -3)
    multiplicative = {"prime": 349, "a_residue": 276, "valuation_z_c4_discriminant_j": valuations}
    assert (349 * (349 - 1) * (349 + 1)) % 47 != 0

    frobenius = good_frobenius(curve, primes[13], 47)
    frobenius_mod_7 = good_frobenius(curve, primes[5], 7)
    assert frobenius["point_count"] == 18
    assert frobenius_mod_7["point_count"] == 9
    auxiliary = next(q for q in field.primes_above(49939) if q.residue_field()(a) == 12582)
    split_at_seven = good_frobenius(curve, auxiliary, 47)
    reduced = curve.change_ring(auxiliary.residue_field())
    coordinates = [(6374, 21622), (7323, 5583)]
    P, Q = (reduced(x, y) for x, y in coordinates)
    assert 7*P == reduced(0) and 7*Q == reduced(0) and Q not in [i*P for i in range(7)]
    split_at_seven["independent_seven_torsion"] = coordinates
    return {
        "family": family,
        "multiplicative": multiplicative,
        "frobenius": frobenius,
        "frobenius_mod_7": frobenius_mod_7,
        "seed_split_at_seven_irreducible_at_47": split_at_seven,
    }


def certificate():
    a_poly, b_poly, delta_poly, x_poly = short_models()
    K = QuadraticField(94, "a")
    a = K.gen()
    u = a - 11
    z = parameter(u)
    d = z - 5
    isogeny = velu_quotient(z)
    curve = isogeny.codomain()
    untwisted = (a_poly(z), b_poly(z), delta_poly(z))
    model = (curve.a4(), curve.a6(), curve.discriminant())
    assert model == tuple(d**power * value for power, value in zip((2, 3, 6), untwisted))
    dual_x = d * x_poly(z)
    assert isogeny.dual().kernel_polynomial().roots(multiplicities=False) == [dual_x]
    dual_y_square = dual_x**3 + curve.a4()*dual_x + curve.a6()
    assert dual_y_square == 33*a*u * (12*z*d*64/(u**2 - 5))**2
    assert d*(z + 27) == -11*a*u * (64/(u**2 - 5))**2

    valuations = {}
    for p in (2, 11, 47):
        prime, = K.primes_above(p)
        valuations[str(p)] = {
            "ramification_index": int(prime.ramification_index()),
            "residue_degree": int(prime.residue_class_degree()),
            "model_A_B_discriminant": [int(value.valuation(prime)) for value in model],
            "untwisted_A_B_discriminant": [int(value.valuation(prime)) for value in untwisted],
            "j_invariant": int(curve.j_invariant().valuation(prime)),
            "dual_kernel_square_class": int((33*a*u).valuation(prime)),
        }
    return {
        "field_radicand": 94,
        "valuations_at_unique_primes": valuations,
        "adelic_witnesses": adelic_witnesses(K, a, u, z, curve),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
