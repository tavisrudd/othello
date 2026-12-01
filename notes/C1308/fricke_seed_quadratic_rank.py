"""Certify the 3-isogeny descent on the native twist over Q(sqrt(94))."""

import argparse
import json
from pathlib import Path

from sage.all import EllipticCurve, NumberField, PolynomialRing, QuadraticField, kronecker, prod

from fricke_cycle_pair import fricke_map, parameter, velu_quotient
from fricke_descent_signs import example as seed_local_sign_data


def elliptic_root_numbers():
    # The degree-one Gauss rows belong to the elliptic factor itself.
    seed = seed_local_sign_data(0)
    places = seed["local_data_over_K"]
    assert set(places) == {2, 11, 47, 349}
    assert all(row[-1] for row in places[349])
    level = seed["weight_two_level"]
    assert level == 2**8 * 11**2 * 47**2 * 349
    seed_signs = {
        "infinity": -1,
        "2": seed["dyadic_gauss_signs"][0],
        "7": 1,
        "11": int(kronecker(-1, 11)),
        "47": seed["gauss_signs_at_47"][0],
        "349": -1,
    }
    twist_signs = dict(seed_signs)
    for prime, exponent in [(2, 8), (11, 2), (47, 2), (349, 1)]:
        twist_signs[str(prime)] *= int(kronecker(-7, prime)) ** exponent
    twist_signs["7"] = int(kronecker(-1, 7))
    sign = int(prod(twist_signs.values()))
    assert sign == prod(seed_signs.values()) * kronecker(-7, -level) == -1
    return {"local_signs": twist_signs, "global_sign": sign, "untwisted_level": level}


def compute():
    field = QuadraticField(94, "a")
    a = field.gen()
    u = a - 11
    v = u.galois_conjugate()
    quotient = velu_quotient(parameter(u))
    conjugate = velu_quotient(parameter(v))
    source = quotient.codomain()
    fricke_square = fricke_map(u, quotient, conjugate) * fricke_map(v, conjugate, quotient)
    triple = source.scalar_multiplication(3)
    assert fricke_square.x_rational_map() == triple.x_rational_map()
    assert fricke_square.scaling_factor() == triple.scaling_factor() == 3

    curve = EllipticCurve(field, [49 * source.a4(), -343 * source.a6()]).global_minimal_model()
    x = PolynomialRing(field, "x").gen()
    kernel_x, = curve.division_polynomial(3).roots(multiplicities=False)
    assert curve.a1() == curve.a3() == 0
    kernel_y_squared = kernel_x**3 + curve.a2()*kernel_x**2 + curve.a4()*kernel_x + curve.a6()
    assert not kernel_y_squared.is_square()
    dual_square = -3 * kernel_y_squared
    assert (dual_square / (77 * (94 - 11*a))).is_square()
    assert (kernel_y_squared.galois_conjugate() / dual_square).is_square()
    phi = curve.isogeny(x - kernel_x)
    target = phi.codomain().global_minimal_model()
    conjugate_curve = EllipticCurve(field, [c.galois_conjugate() for c in curve.ainvs()])
    assert target.is_isomorphic(conjugate_curve)
    # Conjugate the same signed isogeny on the two twisted minimal models.
    fricke = phi.codomain().isomorphism_to(conjugate_curve) * phi
    conjugate_phi = conjugate_curve.isogeny(x - kernel_x.galois_conjugate())
    conjugate_change, = [
        change for change in conjugate_phi.codomain().isomorphisms(curve)
        if change.scaling_factor() * conjugate_phi.scaling_factor()
        == fricke.scaling_factor().galois_conjugate()
    ]
    signed_square = conjugate_change * conjugate_phi * fricke
    triple = curve.scalar_multiplication(3)
    assert signed_square.x_rational_map() == triple.x_rational_map()
    assert signed_square.scaling_factor() == triple.scaling_factor() == 3
    scale = phi.scaling_factor() * phi.codomain().isomorphism_to(target).scaling_factor()

    bad_primes = set(curve.conductor().prime_factors() + target.conductor().prime_factors())
    bad_places = []
    for prime in bad_primes:
        p = int(prime.smallest_integer())
        data, target_data = curve.local_data(prime), target.local_data(prime)
        residue = prime.residue_field()
        valuation = int(kernel_y_squared.valuation(prime))
        assert p != 3 and data.tamagawa_number() == target_data.tamagawa_number()
        # Equal Tamagawa numbers and no local kernel give a trivial local image.
        unit_residue = None
        if valuation % 2 == 0:
            assert p == 349
            unit = residue(kernel_y_squared / p**valuation)
            assert not unit.is_square()
            unit_residue = int(unit)
        bad_places.append([
            p, int(residue(a)) if prime.residue_class_degree() == 1 else None,
            str(data.kodaira_symbol()), str(target_data.kodaira_symbol()),
            int(data.tamagawa_number()), valuation, unit_residue,
        ])
    bad_places.sort()
    assert [row[0] for row in bad_places] == [2, 7, 11, 47, 349, 349]

    places_at_three = []
    for prime in field.primes_above(3):
        residue = prime.residue_field()
        valuation = int(kernel_y_squared.valuation(prime))
        assert prime.ramification_index() == prime.residue_class_degree() == 1
        dual_valuation = int(dual_square.valuation(prime))
        if residue(a) == 1:
            assert dual_valuation == -2
            assert residue(dual_square / field(3)**dual_valuation).is_square()
        else:
            assert dual_valuation == 1
        uniformizer = prime.gens_reduced()[0]
        assert uniformizer.valuation(prime) == 1
        places_at_three.append([
            int(residue(a)), int(scale.valuation(prime)), valuation,
            int(residue(kernel_y_squared / uniformizer**valuation)),
        ])
    assert sorted(places_at_three) == [[1, 1, -3, 1], [2, 0, 0, 1]]

    kummer = NumberField(x*x - dual_square, "b").absolute_field("c").optimized_representation()[0]
    embedded_a = a.minpoly().roots(kummer, multiplicities=False)[0]
    involution = next(
        f for f in kummer.automorphisms()
        if f(kummer.gen()) != kummer.gen() and f(embedded_a) == embedded_a
    )
    class_number = int(kummer.class_number(proof=True))
    assert kummer.pari_bnf(proof=True).bnfcertify() == 1 and class_number == 8
    assert kummer.signature() == (2, 1)
    units = kummer.unit_group(proof=True)
    assert units.invariants() == (2, 0, 0)
    anti_units = [unit / involution(unit) for unit in units.gens_values()]
    anti_unit, = [unit for unit in anti_units if unit != 1]
    unit_at_three = sorted(
        [int(prime.ramification_index()), int((anti_unit-1).valuation(prime)),
         int((anti_unit+1).valuation(prime))]
        for prime in kummer.primes_above(3)
    )
    assert unit_at_three == [[1, 1, 0], [1, 1, 0], [2, 5, 0]]

    return {
        "schema": 2,
        "twist": -7,
        "fricke_square_on_twisted_minimal_model": 3,
        "rational_three_torsion_order": 1,
        "descended_weight_two_twist": elliptic_root_numbers(),
        "minimal_ainvs_ascending_in_sqrt94": [[str(c) for c in z.list()] for z in curve.ainvs()],
        "kernel_x_ascending_in_sqrt94": [str(c) for c in kernel_x.list()],
        "kernel_y_squared_ascending_in_sqrt94": [str(c) for c in kernel_y_squared.list()],
        "kummer_polynomial_ascending": [int(c) for c in kummer.defining_polynomial().list()],
        "kummer_class_number": class_number,
        "kummer_unit_invariants": [int(n) for n in units.invariants()],
        "bad_places_p_sqrt94_kodaira_target_kodaira_tamagawa_kernel_valuation_kernel_unit": bad_places,
        "three_places_sqrt94_differential_valuation_kernel_valuation_kernel_unit": sorted(places_at_three),
        "anti_unit_at_three_e_valuation_minus_one_valuation_plus_one": unit_at_three,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = json.dumps(compute(), indent=2, sort_keys=True) + "\n"
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_text():
            raise SystemExit("Quadratic rank certificate differs from replay.")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
