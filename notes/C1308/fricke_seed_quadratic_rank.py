"""Certify the 3-isogeny descent on the native twist over Q(sqrt(94))."""

import argparse
import json
from pathlib import Path

from sage.all import EllipticCurve, NumberField, PolynomialRing, QuadraticField

from fricke_cycle_pair import fricke_map, parameter, velu_quotient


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
    dual_square = -3 * kernel_y_squared
    assert (dual_square / (77 * (94 - 11*a))).is_square()
    assert (kernel_y_squared.galois_conjugate() / dual_square).is_square()
    phi = curve.isogeny(x - kernel_x)
    target = phi.codomain().global_minimal_model()
    conjugate_curve = EllipticCurve(field, [c.galois_conjugate() for c in curve.ainvs()])
    assert target.is_isomorphic(conjugate_curve)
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
        "schema": 1,
        "twist": -7,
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
