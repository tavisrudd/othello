"""Construct and orient a prime of residue degree one above 349."""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from sage.all import GF, QQ, PolynomialRing, matrix, pari

from fricke_seed_product_order import BAD_PRIMES, BASE_DEGREE, DEGREE, canonical_json, field_data
from fricke_seed_targeted_relations import basis_values
from fricke_seed_virtual_screen import BASIS_SHA256


HERE = Path(__file__).resolve().parent
PRIME = 349


def conjugate_images(base, relative, absolute, conjugate_z):
    """Find every image of a relative generator over the nontrivial base lift."""
    degree = int(relative.poldegree("y"))
    coefficients = [relative.polcoef(i, "y") for i in range(degree)]
    nf = pari.nfinit([absolute, BAD_PRIMES])
    z = pari("z")
    y = pari("y")
    absolute_root = pari.Mod(z, absolute)

    def evaluate(coefficient, value):
        return pari.Mod(coefficient, base).lift().subst("z", value)

    compatible = []
    for image in pari.nfisincl(base, nf):
        image = pari.Mod(image, absolute)
        polynomial = pari.Polrev([evaluate(c, image) for c in coefficients]+[1], "y")
        if polynomial.subst("y", absolute_root) == 0:
            compatible.append(image)
    assert len(compatible) == 1

    conjugate = [evaluate(c, conjugate_z) for c in coefficients]
    polynomial = pari.Polrev([evaluate(c, compatible[0]) for c in conjugate]+[1], "y")
    relative_root = pari.Mod(y, relative)
    roots = [root.lift().subst("z", relative_root) for root in pari.nfroots(nf, polynomial)]
    assert len(roots) == degree
    defining = pari.Polrev(conjugate+[1], "y")
    assert all(defining.subst("y", root) == 0 for root in roots)
    return roots


def faithful_projectors():
    finite = GF(7)
    ring = PolynomialRing(finite, "T")
    t = ring.gen()
    assert (t*t-3)*(t*t-5) == t**4-t*t+1
    result = {}
    for value in (3, 5):
        coefficients = [int(finite(6)**(-1) * finite(value)**(-i)) for i in range(6)]
        projector = sum(c*t**(2*i) for i, c in enumerate(coefficients))
        factor = t*t-value
        complement, remainder = (t**12-1).quo_rem(factor)
        assert remainder == 0 and projector % factor == 1 and projector % complement == 0
        result[str(value)] = [c if c <= 3 else c-7 for c in coefficients]
    return result


def calibrate_theta(data, prime, precomposition):
    # Match the exact order-six inertia automorphism and the first square
    # root convention used by fricke_seed_unit_residues.py.
    _, _, base, _, _, _ = field_data(data)
    ring = PolynomialRing(base, "x")
    cubic = ring([base(row) for row in data["cubic_over_KH"]]+[1])
    square_roots = base(cubic.discriminant()).sqrt(all=True)
    assert len(square_roots) == 2
    discriminant_root = square_roots[0]
    cubic_field = ring.quotient(cubic, "xbar")
    x = cubic_field.gen()
    other_x = (-cubic_field(cubic[2])-x+discriminant_root/cubic.derivative()(x))/2
    assert cubic(other_x) == 0 and other_x != x

    finite = GF(PRIME)
    z, x, y = map(finite, prime)

    def evaluate(value):
        return sum(finite(coefficient)*z**i for i, coefficient in enumerate(value.vector()))

    residue_ring = PolynomialRing(finite, "t")
    reduced = residue_ring([evaluate(coefficient) for coefficient in cubic.list()])
    root = evaluate(discriminant_root)
    quadratic_linear = base(data["quadratic_over_KH"][1] or 0)
    image = (int(z), int((-evaluate(cubic[2])-x+root/reduced.derivative()(x))/2),
             int(-y-evaluate(quadratic_linear)))
    powers = [power for power in (2, -2) if precomposition[power] == image]
    assert len(powers) == 1
    power = powers[0]
    return {
        "discriminant_root_residue": int(root),
        "inertia_precomposition_z_X_Y": image,
        "inertia_automorphism_as_power_of_g": power,
        "theta_of_g_squared": int(GF(7)(5)**(power//2)),
    }


def verify(data, line_polynomial, basis):
    z = pari("z")
    base = pari.Polrev(data["base_polynomial"], "z")
    base_check, h, a, k = pari.polcompositum(
        pari.Polrev(line_polynomial, "z"), z*z-94, 1
    )[0]
    assert base == base_check and pari.Mod(z, base) == a+k*h
    assert base.poldegree() == BASE_DEGREE and base.polcoef(BASE_DEGREE) == 1
    assert all(base.polcoef(i).type() == "t_INT" for i in range(BASE_DEGREE))
    conjugate_z = -a+k*h
    assert h.lift().subst("z", conjugate_z) == h
    assert a.lift().subst("z", conjugate_z) == -a and a*a == 94

    def coefficient(row):
        return pari.Mod(pari.Polrev([pari(v) for v in row], "z"), base)

    relative = [pari.Polrev([coefficient(row) for row in data[key]]+[1], "y")
                for key in ("cubic_over_KH", "quadratic_over_KH")]
    absolute = [pari.Polrev(data[key], "z")
                for key in ("cubic_over_KH_absolute", "quartic_over_octic_absolute")]
    assert len(basis) == DEGREE and all(len(row) == DEGREE for row in basis)
    assert all(v.denominator % PRIME for row in basis for v in row)
    for f, r, degree in zip(absolute, relative, (48, 32)):
        assert f.poldegree() == degree and f.polcoef(degree) == 1
        assert all(f.polcoef(i).type() == "t_INT" for i in range(degree))
        assert f.subst("z", pari.Mod(pari("y"), r)) == 0

    finite = GF(PRIME)
    determinant = matrix(finite, [[finite(QQ(v)) for v in row] for row in basis]).det()
    assert determinant
    ring = PolynomialRing(finite, "t")

    def row_polynomial(row):
        return ring([finite(QQ(v)) for v in row])

    def evaluate_base(value, zr):
        value = pari.Mod(value, base).lift()
        return row_polynomial([QQ(value.polcoef(i, "z")) for i in range(BASE_DEGREE)])(zr)

    def evaluate_relative(value, r, degree, zr, rr):
        if value.type() == "t_POLMOD" and value.mod() == r:
            value = value.lift()
        local = ring([evaluate_base(value.polcoef(i, "y"), zr) for i in range(degree)])
        return local(rr)

    # The integral tower generators lie in the maximal order. The basis
    # denominator check gives the opposite inclusion after localizing at 349.
    over_349 = row_polynomial(data["base_polynomial"]).roots()
    assert sum(multiplicity for _, multiplicity in over_349) == BASE_DEGREE
    ramified = sorted(zr for zr, e in over_349 if e == 7)
    assert len(ramified) == 2 and len({evaluate_base(h, zr) for zr in ramified}) == 1
    primes = []
    for zr in ramified:
        factors = []
        for r, degree in zip(relative, (3, 2)):
            polynomial = ring([evaluate_base(r.polcoef(i, "y"), zr) for i in range(degree)]+[1])
            roots = polynomial.roots()
            assert len(roots) == degree and all(m == 1 for _, m in roots)
            factors.append([root for root, _ in roots])
        primes.extend((int(zr), int(x), int(y)) for x in factors[0] for y in factors[1])
    primes.sort()
    prime = primes[0]

    cubic_images, quadratic_images = [
        conjugate_images(base, r, f, conjugate_z) for r, f in zip(relative, absolute)
    ]
    generators = []
    for x in cubic_images:
        for y in quadratic_images:
            action = {}
            for zr, xr, yr in primes:
                action[zr, xr, yr] = (
                    int(evaluate_base(conjugate_z, zr)),
                    int(evaluate_relative(x, relative[0], 3, zr, xr)),
                    int(evaluate_relative(y, relative[1], 2, zr, yr)),
                )
            assert sorted(action.values()) == primes
            orbit = [prime]
            while action[orbit[-1]] not in orbit:
                orbit.append(action[orbit[-1]])
            if len(orbit) == 12:
                generators.append((orbit, x, y))
    assert len(generators) == 4
    precomposition, x, y = min(generators, key=lambda row: row[0][1])
    # The residue map at g(P) is the map at P precomposed with g^{-1}.
    forward = precomposition[:1]+precomposition[:0:-1]
    residues = basis_values(basis, (PRIME, *prime), PRIME)
    assert residues[0] == 1 and basis[0] == [1]+[0]*(DEGREE-1)
    return {
        "rational_prime": PRIME,
        "ramification_index": 7,
        "residue_degree": 1,
        "maximal_basis_to_power_basis_determinant_mod_349": int(determinant),
        "line_field_residue_h": int(evaluate_base(h, prime[0])),
        "chosen_prime_z_X_Y": prime,
        "chosen_prime_basis_residues": residues,
        "forward_g_orbit_z_X_Y": forward,
        "generator_exact_images_sha256": sha256(canonical_json(
            [str(conjugate_z), str(x), str(y)]
        )).hexdigest(),
        "faithful_projector_coefficients_at_even_powers": faithful_projectors(),
        "theta_calibration": calibrate_theta(data, prime, precomposition),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("basis", type=Path, help="basis from fricke_seed_maximal_order.py --export-basis")
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()
    basis_bytes = args.basis.read_bytes()
    basis_hash = sha256(basis_bytes).hexdigest()
    if basis_hash != BASIS_SHA256:
        raise SystemExit("The basis differs from the certified maximal-order export.")
    basis = [[Fraction(v) for v in row] for row in json.loads(basis_bytes)]
    field = (HERE / "fricke_seed_marked_field.json").read_bytes()
    parity = (HERE / "fricke_parity_descent.json").read_bytes()
    line = json.loads(parity)["seed_line_field"]["polynomial_ascending"]
    pari.allocatemem(75_000_000, 600_000_000, silent=True)
    output = canonical_json({
        "schema": 1, "maximal_basis_sha256": basis_hash,
        "marked_field_sha256": sha256(field).hexdigest(),
        "line_field_source_sha256": sha256(parity).hexdigest(),
        "result": verify(json.loads(field), line, basis),
    })
    if args.check:
        if output != (HERE / "fricke_seed_prime_349.json").read_bytes():
            raise SystemExit("Prime 349 certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
