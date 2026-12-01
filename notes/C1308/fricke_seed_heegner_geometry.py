"""Certify the oriented genus-Heegner orbit and the best cusp coordinates."""

import argparse
from fractions import Fraction
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path

from sage.all import BinaryQF, GF, QuadraticField, RealBallField, ZZ, Zmod, kronecker, xgcd

from fricke_cycle_pair import parameter, velu_quotient


LEVEL_FACTORS = ((2, 8), (47, 2), (349, 1))
LEVEL = prod(p**e for p, e in LEVEL_FACTORS)
DISCRIMINANT = -231
POSITIVE_GENUS = 77
NEGATIVE_GENUS = -3
REAL = RealBallField(104)


def reduced(form):
    return tuple(map(int, BinaryQF(form).reduced_form()))


def oriented_forms(beta, class_number):
    """Choose representatives of least leading coefficient in one orientation."""
    classes = {}
    for multiplier in range(1, 1+abs(DISCRIMINANT)):
        a = LEVEL*multiplier
        for i in range(multiplier):
            b = beta+2*LEVEL*i
            c, remainder = divmod(b*b-DISCRIMINANT, 4*a)
            if not remainder:
                form = (a, b, c)
                classes.setdefault(reduced(form), form)
        if len(classes) == class_number:
            return sorted(classes.items())
    raise ArithmeticError("The oriented class orbit is incomplete")


def genus(form):
    a, b, c = form
    represented = min(value for x, y in product(range(-4, 5), repeat=2)
                      if gcd(value := a*x*x+b*x*y+c*y*y, DISCRIMINANT) == 1)
    sign = int(kronecker(POSITIVE_GENUS, represented))
    assert sign in (-1, 1) and sign == kronecker(NEGATIVE_GENUS, represented)
    return sign, represented


def least_value(form, limit, admissible):
    """Enumerate all represented values through the bound using the reduced form."""
    original = BinaryQF(form)
    red, transform = original.reduced_form(transformation=True)
    a, b, c = map(int, red)
    first, second = (tuple(map(int, col)) for col in transform.columns())
    assert original(*first) == a and original(*second) == c
    assert original(first[0]+second[0], first[1]+second[1]) == a+b+c
    assert transform.det() == 1
    best = None
    for y in range(isqrt(4*a*limit//(-DISCRIMINANT))+1):
        radius = isqrt(4*a*limit+DISCRIMINANT*y*y)
        for x in range(-((radius+b*y)//(2*a)), (radius-b*y)//(2*a)+1):
            if y == 0 and x <= 0:
                continue
            d, m = first[0]*x+second[0]*y, first[1]*x+second[1]*y
            if admissible(d, m):
                row = (a*x*x+b*x*y+c*y*y, d, m)
                best = row if best is None else min(best, row)
    return best


def best_cusp(form):
    a, b, c = form
    # Start from infinity, for which c_bottom = q*m = 0.
    best = (a, 1, LEVEL, 1, 0)
    profiles = product(*(range(e+1) for _, e in LEVEL_FACTORS))
    weighted_profiles = []
    for exponents in profiles:
        q = prod(p**k for (p, _), k in zip(LEVEL_FACTORS, exponents))
        width = LEVEL//gcd(q*q, LEVEL)
        weighted_profiles.append((q*width, width, q, exponents))
    for weight, width, q, exponents in sorted(weighted_profiles):
        if weight > best[0]:
            break

        def admissible(d, m):
            return gcd(d, q*m) == 1 and all(k == e or m % p
                                            for (p, e), k in zip(LEVEL_FACTORS, exponents))

        result = least_value((a//q, -b, c*q), best[0]//weight, admissible)
        if result:
            value, d, m = result
            best = min(best, (weight*value, width, q, d, m))
    return best


def best_atkin_lehner(form):
    a, b, c = form
    best = a, 1, 1, 0
    exact = (prod(p**e for (p, e), choose in zip(LEVEL_FACTORS, mask) if choose)
             for mask in product((0, 1), repeat=len(LEVEL_FACTORS)))
    for q in sorted(exact):
        other = LEVEL//q
        result = least_value((q*(a//LEVEL), -b, other*c), best[0]//LEVEL,
                             lambda d, m: gcd(q*d, other*m) == 1)
        if result:
            value, d, m = result
            best = min(best, (LEVEL*value, q, d, m))
    return best


def normalized_chart(form, best):
    a, b, c = form
    weight, width, q, d, m = best
    if m < 0:
        d, m = -d, -m
    bottom = q*m
    assert bottom > 0 and gcd(bottom, LEVEL) == q
    _, u, negative_v = map(int, xgcd(d, bottom))
    v = -negative_v
    assert u*d-v*bottom == 1
    transformed_a = a*d*d-b*d*bottom+c*bottom*bottom
    transformed_b = -2*a*d*v+b*(d*u+v*bottom)-2*c*bottom*u
    assert transformed_a*width == weight

    # Express gamma^{-1} as delta times the standard cusp matrix times a
    # translation, with delta in Gamma_0(N).
    other = LEVEL//q
    common = gcd(q, other)
    numerator = (-d*m) % common or common
    while gcd(numerator, LEVEL) != 1:
        numerator += common
    standard_d = pow(numerator, -1, q)
    standard_b = (numerator*standard_d-1)//q
    rhs = -u-m*standard_d
    assert rhs % common == 0 and gcd(q*m, other) == common
    shift = (rhs//common*pow(q*m//common, -1, other//common)) % (other//common)
    assert (m*standard_d+u+q*m*shift) % other == 0
    real_part = Fraction((2*transformed_a*shift-transformed_b) % (2*weight), 2*weight)
    return {"sl2_matrix": [u, v, bottom, d], "width": width,
            "standard_cusp_matrix": [numerator, standard_b, q, standard_d],
            "integer_translation": shift,
            "real_part_mod_one": [real_part.numerator, real_part.denominator],
            "imaginary_part_sqrt231_denominator": 2*weight}


def term_count(weight, digits, coefficient_bound):
    """Bound the full signed real sum, which has six doubled summands."""
    scale = REAL(weight)/(REAL.pi()*REAL(-DISCRIMINANT).sqrt())
    denominator = -(-1/scale).expm1()
    return int((scale*(12*coefficient_bound*10**digits/denominator).log()).upper().ceil())


def cuspidal_torsion_control():
    modulus = prod(p**(e//2) for p, e in LEVEL_FACTORS)
    counts = []
    for p in (13537, 19553):
        assert ZZ(p).is_prime() and p % modulus == 1 and LEVEL % p
        field = GF(p)
        local_counts = []
        for a in field(94).sqrt(all=True):
            curve = velu_quotient(parameter(a-11)).codomain().quadratic_twist(field(-11))
            assert curve.discriminant()
            square_fibres = [0]*p
            for y in range(p):
                square_fibres[y*y % p] += 1
            a4, a6 = int(curve.a4()), int(curve.a6())
            count = 1+sum(square_fibres[(x**3+a4*x+a6) % p] for x in range(p))
            assert count == curve.cardinality()
            local_counts.append(count)
        assert len(local_counts) == 2
        counts.append([p, local_counts, prod(local_counts)])
    (p, _, first), (q, _, second) = counts
    assert gcd(first, second) == 1 and first % q and second % p
    return {"cyclotomic_modulus": modulus, "reduction_counts": counts,
            "torsion_over_cusp_field_is_zero": True}


def certificate():
    assert POSITIVE_GENUS*NEGATIVE_GENUS == DISCRIMINANT
    assert DISCRIMINANT % 8 == 1 and ZZ(DISCRIMINANT).is_squarefree()
    for p, _ in LEVEL_FACTORS:
        assert kronecker(DISCRIMINANT, p) == 1
    assert kronecker(POSITIVE_GENUS, LEVEL) == 1
    field = QuadraticField(DISCRIMINANT, "j")
    orientations = sorted({int(s) % (2*LEVEL) for s in Zmod(4*LEVEL)(DISCRIMINANT).sqrt(all=True)})
    assert len(orientations) == 8
    classes = field.class_group(proof=True)
    invariants = [int(value) for value in classes.invariants()]
    beta = orientations[0]
    forms = oriented_forms(beta, prod(invariants))
    index = {red: i for i, (red, _) in enumerate(forms)}
    signs = [genus(red) for red, _ in forms]
    assert sum(sign for sign, _ in signs) == 0
    conjugation = [index[reduced((LEVEL*c, b, a//LEVEL))] for _, (a, b, c) in forms]
    for i, j in enumerate(conjugation):
        assert i != j and conjugation[j] == i and signs[i][0] == signs[j][0]
    cusps = [best_cusp(form) for _, form in forms]
    atkin = [best_atkin_lehner(form) for _, form in forms]
    pairs = []
    for i, j in enumerate(conjugation):
        if i > j:
            continue
        assert cusps[i][0] == cusps[j][0] and atkin[i][0] == atkin[j][0]
        best = min((i, j), key=lambda pos: cusps[pos])
        effective = cusps[best][0]
        pairs.append({"indices": [i, j], "sign": signs[i][0], "selected_index": best,
                      "minimum_cusp_weight": effective, "minimum_atkin_lehner_leading": atkin[best][0],
                      "chart": normalized_chart(forms[best][1], cusps[best]),
                      "fourier_terms_for_full_sum_error_below_1e-12": term_count(effective, 12, 40),
                      "fourier_terms_for_full_sum_error_below_1e-30": term_count(effective, 30, 40)})
    return {"level": LEVEL, "discriminant": DISCRIMINANT, "genus_discriminants": [77, -3],
            "class_group_invariants": invariants, "orientation_roots": orientations,
            "chosen_orientation": beta, "paired_cusp_charts": pairs,
            "oriented_forms": [{"reduced_form": red, "oriented_form": form,
                                "genus_sign": sign, "genus_norm_witness": witness}
                               for (red, form), (sign, witness) in zip(forms, signs)],
            "cusp_torsion_control": cuspidal_torsion_control()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    result = (json.dumps(certificate(), sort_keys=True, separators=(",", ":"))+"\n").encode()
    if parser.parse_args().check:
        if result != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("The Heegner geometry certificate differs from replay")
    else:
        print(result.decode(), end="")
