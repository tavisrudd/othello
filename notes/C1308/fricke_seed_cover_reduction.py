"""Reduce the minimized three-cover at both real places and search its lattice."""

import argparse
from hashlib import sha256
from itertools import product
from math import gcd
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from sage.all import ComplexField, PolynomialRing, QQ, RealField, ZZ, matrix, prime_range, vector

from fricke_seed_cover_minimum import coefficients, minimize
from fricke_seed_product_order import canonical_json
from fricke_seed_three_cover import cover_model, reduced_basis


HERE = Path(__file__).resolve().parent
BOUND = 12
REFERENCE_BOUND = 2
PRECISION = 12500
SCALE = 4200


def real_lattice(transform, d, constant, alpha):
    field = d.parent()
    a = field.gen()
    real = RealField(PRECISION)
    complex_field = ComplexField(PRECISION)
    roots = (real(94).sqrt(), -real(94).sqrt())
    power = real(1)/3
    real_alpha, imaginary_alpha = alpha.list()
    basis = [transform.column(i)*c for i in range(3) for c in (field(1), a)]
    rows = []
    for u, v, w in basis:
        coordinates = []
        for root in roots:
            def evaluate(element):
                constant, linear = element.list()
                return constant+linear*root

            dd = evaluate(d)
            uu, vv = evaluate(u), evaluate(v)
            aa, bb = evaluate(real_alpha), evaluate(imaginary_alpha)
            weight = abs(dd)**(-power/2)
            if dd > 0:
                delta = dd.sqrt()
                coordinates.extend(
                    weight*(uu+sign*delta*vv)*abs(aa+sign*delta*bb)**power
                    for sign in (1, -1)
                )
            else:
                delta = (-dd).sqrt()
                weight *= abs(complex_field(aa, delta*bb))**power
                coordinates.extend((weight*uu, weight*delta*vv))
            coordinates.append(evaluate(w)*abs(evaluate(constant))**power)
        rows.append([ZZ((2**SCALE*c).round()) for c in coordinates])
    lattice = matrix(ZZ, rows)
    reduced, change = lattice.LLL(transformation=True)
    assert abs(change.det()) == 1 and reduced == change*lattice
    exact = [(change.change_ring(field)*matrix(field, basis)).row(i) for i in range(6)]
    digest = sha256(canonical_json([[coefficients(c) for c in row] for row in exact])).hexdigest()
    return exact, digest, [int(max(abs(c).nbits() for c in row)-SCALE) for row in reduced]


def rows_and_forms(d, slope, constant, alpha, basis):
    field = d.parent()
    a = field.gen()
    places, fixture_rows, forms = [], [], []
    for p in prime_range(13, 24):
        for prime in field.primes_above(p):
            if prime.residue_class_degree() != 1 or prime.ramification_index() != 1:
                continue
            values = [d, slope, constant, *alpha.list(), *(c for row in basis for c in row)]
            assert all(c.valuation(prime) >= 0 for c in values)
            k = prime.residue_field()
            places.append([int(p), int(k(a))])
            fixture_rows.append([*places[-1], *(int(k(c)) for c in values)])
            ring = PolynomialRing(k, 6, "x")
            u, v, w = [sum(k(row[i])*x for row, x in zip(basis, ring.gens())) for i in range(3)]
            aa, bb = map(k, alpha.list())
            dd = k(d)
            forms.append(aa*(3*u*u*v+dd*v**3)+bb*(u**3+3*dd*u*v*v)
                         - k(slope)*(u*u-dd*v*v)*w-k(constant)*w**3)
    assert len(forms) == 6
    return places, fixture_rows, forms


def reference_counts(forms):
    counts = [0]*(len(forms)+1)
    for row in product(range(-REFERENCE_BOUND, REFERENCE_BOUND+1), repeat=6):
        if gcd(*row) != 1 or next(c for c in row if c) < 0:
            continue
        counts[0] += 1
        for i, form in enumerate(forms):
            if form(*row):
                break
            counts[i+1] += 1
    return counts


def native_search(fixture_rows, forms):
    fixture = "".join(" ".join(map(str, row))+"\n" for row in fixture_rows)
    source = HERE / "fricke_seed_cover_reduction_sieve.cpp"
    with TemporaryDirectory(prefix="cover-reduction-") as temporary:
        executable = Path(temporary)/"sieve"
        subprocess.run(
            [os.environ.get("CXX", "c++"), "-std=c++17", "-O3", str(source), "-o", str(executable)],
            check=True, timeout=60,
        )

        def run(bound):
            result = subprocess.run(
                [str(executable), str(bound)], input=fixture, text=True,
                capture_output=True, check=True, timeout=60,
            )
            return list(map(int, result.stderr.split())), result.stdout.splitlines()

        reference, reference_rows = run(REFERENCE_BOUND)
        assert reference == reference_counts(forms)
        assert not reference_rows
        counts, survivors = run(BOUND)
        assert counts == [119390824, 6579679, 359012, 17624, 874, 29, 0] and not survivors
    return reference, counts, sha256(source.read_bytes()).hexdigest()


def old_coordinates(basis, alpha, optimized, to_relative, alpha_absolute):
    old, _ = reduced_basis(optimized, alpha_absolute)

    def coordinates(z):
        return vector(QQ, [q for coefficient in z.list() for q in coefficient.list()])

    old_lattice = matrix(QQ, [coordinates(to_relative(z)) for z in old])
    delta = alpha.parent().gen()
    change = matrix(QQ, [old_lattice.solve_left(coordinates(u+delta*v)) for u, v, _ in basis])
    example = [12, 1, 12, 0, 1, 0]
    projected = [int(c) for c in 3*(vector(QQ, example)*change)]
    assert projected == [-37, -40, 71, -37] and gcd(*projected) == 1
    assert sum(c*row[2] for c, row in zip(example, basis))
    return [[str(q) for q in row] for row in change], example, projected


def compute():
    _, _, d, slope, constant, optimized, to_relative, alpha, alpha_absolute, _ = cover_model()
    _, transform, *_ = minimize()
    basis, digest, sizes = real_lattice(transform, d, constant, alpha)
    places, fixture, forms = rows_and_forms(d, slope, constant, alpha, basis)
    reference, counts, native_sha = native_search(fixture, forms)
    old_map, example, example_old = old_coordinates(basis, alpha, optimized, to_relative, alpha_absolute)
    return {
        "schema": 1,
        "minimum_source_sha256": sha256((HERE / "fricke_seed_cover_minimum.py").read_bytes()).hexdigest(),
        "native_source_sha256": native_sha,
        "reduced_basis_sha256": digest,
        "weighted_basis_row_log2_sup_plus_one": sizes,
        "old_z_basis_coordinates": old_map,
        "w_coordinates_ascending_in_sqrt94": [coefficients(row[2]) for row in basis],
        "example_outside_old_box": [example, example_old],
        "coefficient_bound": BOUND,
        "reference_coefficient_bound": REFERENCE_BOUND,
        "sieve_places_p_sqrt94": places,
        "reference_surviving_counts": reference,
        "surviving_counts": counts,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = canonical_json(compute())
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Cover reduction certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
