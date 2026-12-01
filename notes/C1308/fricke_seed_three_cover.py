"""Construct and search the nontrivial three-isogeny cover of the native twist."""

import argparse
from hashlib import sha256
from itertools import product
import json
from math import gcd
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from sage.all import ComplexField, EllipticCurve, NumberField, PolynomialRing
from sage.all import QuadraticField, RealField, ZZ, matrix, prime_range

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_product_order import canonical_json


HERE = Path(__file__).resolve().parent
COEFFICIENT_BOUND = 4
NATIVE_BOUND = 48
EMBEDDING_PRECISION = 12500
LATTICE_SCALE_EXPONENT = 4100


def cover_model():
    field = QuadraticField(94, "a")
    a = field.gen()
    seed = velu_quotient(parameter(a - 11)).codomain()
    source = EllipticCurve(field, [49*seed.a4(), -343*seed.a6()]).global_minimal_model()
    target = EllipticCurve(field, [v.galois_conjugate() for v in source.ainvs()])
    x = PolynomialRing(field, "x").gen()
    r, = target.division_polynomial(3).roots(multiplicities=False)
    phi = source.isogeny(x - r.galois_conjugate())
    assert phi.codomain().is_isomorphic(target) and target.a1() == target.a3() == 0
    d = 77*(94 - 11*a)
    f = x**3 + target.a2()*x**2 + target.a4()*x + target.a6()
    b = (f(r)/d).sqrt()
    slope = f.derivative()(r)/(2*d*b)
    assert f(x+r) == x**3 + d*(slope*x+b)**2
    slope, b = 3*slope, 27*b
    assert slope == -46*a-446 and b == 580886152*a+5631900197

    relative = NumberField(x*x-d, "delta")
    absolute = relative.absolute_field("c")
    optimized, to_absolute, from_absolute = absolute.optimized_representation()
    forward, reverse = absolute.structure()
    to_relative = forward * to_absolute
    to_optimized = from_absolute * reverse
    involution = relative.hom([-relative.gen()], relative)
    anti_units = []
    for unit in optimized.unit_group(proof=True).gens_values():
        z = to_relative(unit)
        if z != involution(z):
            anti_units.append(z/involution(z))
    alpha, = anti_units
    assert alpha*involution(alpha) == 1
    alpha_absolute = to_optimized(alpha)
    split_places = [p for p in optimized.primes_above(3) if p.ramification_index() == 1]
    assert len(split_places) == 2
    assert all((alpha_absolute-1).valuation(p) == 1 for p in split_places)
    return target, r, d, slope, b, optimized, to_relative, alpha, alpha_absolute, involution


def reduced_basis(field, alpha):
    embeddings = field.embeddings(ComplexField(EMBEDDING_PRECISION))
    selected = [ev for ev in embeddings if ev(field.gen()).imag() >= 0]
    root_exponent = RealField(EMBEDDING_PRECISION)(1)/3

    def coordinates(value):
        entries = []
        for ev in selected:
            weighted = ev(value)*abs(ev(alpha))**root_exponent * 2**LATTICE_SCALE_EXPONENT
            entries.append(ZZ(weighted.real().round()))
            if ev(field.gen()).imag() > 0:
                entries.append(ZZ(weighted.imag().round()))
        return entries

    basis = field.integral_basis()
    lattice = matrix(ZZ, [coordinates(z) for z in basis])
    _, transform = lattice.LLL(transformation=True)
    assert lattice.nrows() == lattice.ncols() == 4 and abs(transform.det()) == 1
    exact_basis = [sum(c*z for c, z in zip(row, basis)) for row in transform]
    digest = sha256(canonical_json([[str(q) for q in z.list()] for z in exact_basis])).hexdigest()
    return exact_basis, digest


def search(target, r, slope, constant, alpha, involution, basis, checks=None):
    field = target.base_field()
    x = PolynomialRing(field, "w").gen()
    if checks is None:
        checks = []
        for p in prime_range(13, 83):
            for place in field.primes_above(p):
                if place.residue_class_degree() != 1 or constant.valuation(place):
                    continue
                residue = place.residue_field()
                checks.append((p, place, residue, residue(slope), residue(constant)))
    counts = [0]*(len(checks)+1)
    exact_tests = []
    for row in product(range(-COEFFICIENT_BOUND, COEFFICIENT_BOUND+1), repeat=4):
        if gcd(*row) != 1 or next(v for v in row if v) < 0:
            continue
        z = sum(c*value for c, value in zip(row, basis))
        norm, zero = (z*involution(z)).list()
        assert not zero
        real, imaginary = (alpha*z**3).list()
        counts[0] += 1
        for j, (_, place, residue, a0, b0) in enumerate(checks):
            assert norm.valuation(place) >= 0 and imaginary.valuation(place) >= 0
            n0, c0 = residue(norm), residue(imaginary)
            if not any((b0*w*w+a0*n0)*w == c0 for w in residue):
                break
            counts[j+1] += 1
        else:
            roots = (constant*x**3+slope*norm*x-imaginary).roots(multiplicities=False)
            points = []
            for w in roots:
                assert w
                point = target(r+norm/(9*w*w), real/(27*w**3))
                points.append([[str(q) for q in value.list()] for value in point.xy()])
            exact_tests.append([list(row), points])
    return {
        "coefficient_bound": COEFFICIENT_BOUND,
        "sieve_places_p_sqrt94": [[int(p), int(residue(field.gen()))] for p, _, residue, _, _ in checks],
        "surviving_counts": counts,
        "exact_tests_rows_and_points": exact_tests,
    }


def native_search(target, r, d, slope, constant, alpha, involution, basis, reference):
    field = target.base_field()
    rows = []
    places = []
    checks = []
    coefficients = [coefficient for z in [alpha, *basis] for coefficient in z.list()]
    assert len(coefficients) == 10
    for p in prime_range(13, 211):
        for place in field.primes_above(p):
            if place.residue_class_degree() != 1 or constant.valuation(place) or d.valuation(place):
                continue
            residue = place.residue_field()
            if any(c.valuation(place) < 0 for c in coefficients):
                continue
            places.append([int(p), int(residue(field.gen()))])
            checks.append((p, place, residue, residue(slope), residue(constant)))
            rows.append([p, residue(field.gen()), residue(d), residue(slope), residue(constant),
                         *(residue(c) for c in coefficients)])
    source = HERE / "fricke_seed_three_cover_sieve.cpp"
    fixture = "".join(" ".join(map(str, row)) + "\n" for row in rows)
    with TemporaryDirectory(prefix="fricke-three-cover-") as temporary:
        executable = Path(temporary) / "sieve"
        subprocess.run(
            [os.environ.get("CXX", "c++"), "-std=c++17", "-O3", str(source), "-o", str(executable)],
            check=True, timeout=60,
        )

        def enumerate_box(bound):
            result = subprocess.run(
                [str(executable), str(bound)], input=fixture, text=True,
                capture_output=True, check=True, timeout=60,
            )
            return ([list(map(int, line.split())) for line in result.stdout.splitlines()],
                    list(map(int, result.stderr.split())))

        small_rows, small_counts = enumerate_box(COEFFICIENT_BOUND)
        small_reference = search(target, r, slope, constant, alpha, involution, basis, checks=checks)
        assert small_counts == small_reference["surviving_counts"]
        assert small_rows == [row for row, _ in small_reference["exact_tests_rows_and_points"]]
        assert small_counts[0] == reference["surviving_counts"][0]
        candidates, counts = enumerate_box(NATIVE_BOUND)

    w = PolynomialRing(field, "w").gen()
    exact = []
    for row in candidates:
        z = sum(c*value for c, value in zip(row, basis))
        norm, zero = (z*involution(z)).list()
        assert not zero
        real, imaginary = (alpha*z**3).list()
        points = []
        for root in (constant*w**3+slope*norm*w-imaginary).roots(multiplicities=False):
            assert root
            point = target(r+norm/(9*root*root), real/(27*root**3))
            points.append([[str(q) for q in value.list()] for value in point.xy()])
        exact.append([row, points])
    assert len(places) == 32 and counts[0] == 40752448 and counts[-1] == len(exact) == 58
    return {
        "coefficient_bound": NATIVE_BOUND,
        "sieve_places_p_sqrt94": places,
        "surviving_counts": counts,
        "small_reference_matching_places": len(checks),
        "small_native_surviving_count": len(small_rows),
        "exact_tests_rows_and_points": exact,
        "native_source_sha256": sha256(source.read_bytes()).hexdigest(),
    }


def compute():
    target, r, d, slope, b, optimized, to_relative, alpha, alpha_absolute, involution = cover_model()
    basis, digest = reduced_basis(optimized, alpha_absolute)
    basis = [to_relative(z) for z in basis]
    reference = search(target, r, slope, b, alpha, involution, basis)
    return {
        "schema": 1,
        "target": "conjugate native minus-seven twist",
        "target_kernel_x": [str(q) for q in r.list()],
        "radicand": [str(q) for q in d.list()],
        "slope": [str(q) for q in slope.list()],
        "constant": [str(q) for q in b.list()],
        "integral_search_basis_sha256": digest,
        "search": reference,
        "native_search": native_search(target, r, d, slope, b, alpha, involution, basis, reference),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = canonical_json(compute())
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Three-cover certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
