"""Screen short elements for a faithful projected virtual-unit class.

A good prime dividing the constant but not the linear coefficient of the
absolute norm polynomial has exactly one prime of residue degree one at
which the element has positive valuation. Its relative decomposition
group is trivial, so this valuation survives faithful projection if its
exponent is nonzero modulo seven. The remaining norm need only be tested
for an exact seventh power.
"""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

from sage.all import GF, QQ, ZZ, PolynomialRing, gcd, matrix, pari

from fricke_seed_product_order import (
    BAD_PRIMES, BASE_DEGREE, DEGREE, canonical_json, candidates,
)


HERE = Path(__file__).resolve().parent
BASIS_SHA256 = "84cb5a67ce0b720acfcc19cb2cc4ba407fecb66ed67b67633bf37f6c03ac0d12"


def remove_prime_support(value, support):
    """Remove every prime dividing support, with full multiplicity."""
    shared = gcd(value, support)
    while shared != 1:
        value //= shared
        shared = gcd(value, shared)
    return value


def shared_prime_support(values):
    """Find common prime support with the other entries by a product tree."""
    levels = [values]
    while len(levels[-1]) > 1:
        level = levels[-1]
        levels.append([level[i] * level[i+1] if i+1 < len(level) else level[i]
                       for i in range(0, len(level), 2)])
    remainders = levels[-1]
    for level in reversed(levels[:-1]):
        remainders = [remainders[i//2] % (value * value) for i, value in enumerate(level)]
    assert all(r % v == 0 for r, v in zip(remainders, values))
    return [gcd(r//v, v) for r, v in zip(remainders, values)]


def private_obstructions(groups):
    """Count groups whose members all have witnesses absent in other groups."""
    norms = sorted(groups)
    supports = shared_prime_support([groups[norm][0] for norm in norms])
    # This count combines with the orbit test. The faithful projection
    # of a signed orbit spans one line, and the private valuation
    # detects that line without contributions from other groups.
    return sum(all(not remove_prime_support(residual, shared).nth_root(
        7, truncate_mode=True)[1] for terms, residual in groups[norm][1])
        for norm, shared in zip(norms, supports))


def exact_norm_trace(a, b, constant, linear, cubic):
    """Return the constant and linear coefficients of the absolute norm."""
    quadratic_norm = a*a - linear*a*b + constant*b*b
    absolute_norm = pari.norm(pari.polresultant(cubic, quadratic_norm, "y"))
    norm = ZZ(absolute_norm)
    assert norm and norm == absolute_norm
    relative_inverse_trace = pari.Mod(2*a-linear*b, cubic) / pari.Mod(quadratic_norm, cubic)
    cubic_trace = pari.trace(relative_inverse_trace)
    linear_term = norm * pari.trace(cubic_trace)
    assert ZZ(linear_term) == linear_term
    return norm, ZZ(linear_term)


def norm_trace_mod_prime(data, row, prime):
    """Check the two coefficients using an independent multiplication matrix."""
    finite = GF(prime)
    base_ring = PolynomialRing(finite, "t")
    base = base_ring.quotient(base_ring(data["base_polynomial"]), "z")

    def coefficient(values):
        return base(base_ring([finite(QQ(value)) for value in values]))

    ring = PolynomialRing(base, "s")
    cubic = ring.quotient(ring([coefficient(values) for values in data["cubic_over_KH"]] + [1]), "x")
    ring = PolynomialRing(cubic, "q")
    field = ring.quotient(ring([cubic(coefficient(values)) for values in data["quadratic_over_KH"]]
                              + [1]), "y")
    powers = [field(base.gen()**k) * field(cubic.gen()**j) * field.gen()**i
              for i in range(2) for j in range(3) for k in range(BASE_DEGREE)]
    coefficients = [coefficient(row[i:i+BASE_DEGREE]) for i in range(0, DEGREE, BASE_DEGREE)]
    alpha = sum(field(coef) * powers[i * BASE_DEGREE] for i, coef in enumerate(coefficients))
    rows = [[coef for y in (alpha * power).lift().padded_list(2)
             for x in y.lift().padded_list(3) for coef in x.lift().padded_list(BASE_DEGREE)]
            for power in powers]
    characteristic = matrix(finite, rows).charpoly()
    return characteristic[0], -characteristic[1]


def signed_orbit_counts(groups, row_of, base, cubic, constant, linear, line_polynomial):
    """Compare marked relative characteristic polynomials, allowing sign."""
    z = pari("z")
    base_polynomial, h, a, k = pari.polcompositum(
        pari.Polrev(line_polynomial, "z"), z*z-94, 1
    )[0]
    assert base_polynomial == base and pari.Mod(z, base) == a+k*h
    assert a*a == 94 and pari.Polrev(line_polynomial, "z").subst("z", h) == 0
    conjugate_z = -a+k*h
    assert h.lift().subst("z", conjugate_z) == h
    assert a.lift().subst("z", conjugate_z) == -a
    t = pari.varhigher("t", "z")

    def quadratic_key(row):
        conjugate = tuple([row[i]-linear*row[i+3] for i in range(3)]
                          + [-value for value in row[3:]])
        return min(tuple(str(sign*value) for value in v)
                   for v in (row, conjugate) for sign in (1, -1))

    def marked_polynomials(row):
        a = pari.Polrev(row[:3], "y") + t
        b = pari.Polrev(row[3:], "y")
        polynomial = pari.polresultant(cubic, a*a-linear*a*b+constant*b*b, "y")
        assert polynomial.poldegree(t) == 6
        coeffs = tuple(polynomial.polcoef(i, t) for i in range(6))
        conjugate = tuple(pari.Mod(value, base).lift().subst("z", conjugate_z)
                          for value in coeffs)
        return [tuple(sign**i * value for i, value in enumerate(v))
                for v in (coeffs, conjugate) for sign in (1, -1)]

    exceptional = []
    for norm, (_, members) in sorted(groups.items()):
        quick = {}
        for terms, _ in members:
            row = row_of(terms)
            quick.setdefault(quadratic_key(row), (terms, row))
        if len(quick) == 1:
            continue
        marked = []
        for terms, row in quick.values():
            polynomials = marked_polynomials(row)
            if all(polynomials[0] not in known for _, known in marked):
                marked.append((terms, polynomials))
        if len(marked) != 1:
            exceptional.append({
                "absolute_norm": str(norm),
                "orbit_representatives": [terms for terms, _ in marked],
            })
    return exceptional


def shared_prime_relation(basis, row_of, base, cubic, constant, linear):
    """Verify one cancellation at a specified degree-one prime."""
    prime = 76303
    finite = GF(prime)
    z, x, y = map(finite, (16849, 68657, 54659))

    def at_z(poly):
        return sum(finite(QQ(poly.polcoef(i, "z"))) * z**i for i in range(BASE_DEGREE+1))

    assert at_z(base) == 0
    assert sum(at_z(cubic.polcoef(i).lift()) * x**i for i in range(4)) == 0
    assert y*y + at_z(linear.lift())*y + at_z(constant.lift()) == 0
    powers = [y**i * x**j * z**k for i in range(2) for j in range(3) for k in range(16)]
    checks = []
    for indices in ((0, 49), (12, 82, 84)):
        residues = [sum(finite(QQ(c))*v for c, v in zip(basis[i], powers)) for i in indices]
        assert sum(residues) == 0
        row = row_of([(i, 1) for i in indices])
        a, b = [pari.Polrev(row[offset:offset+3], "y") for offset in (0, 3)]
        norm, derivative = exact_norm_trace(a, b, constant, linear, cubic)
        assert norm.valuation(prime) == 1
        checks.append((norm, derivative, {
            "indices": indices, "residues": list(map(int, residues)),
            "norm_mod_prime_squared": int(norm % prime**2),
        }))
    # After cancellation, any prime private to the numerator can still
    # obstruct the quotient by the same simple-root valuation argument.
    denominator, numerator = checks
    support = numerator[1] * denominator[0]
    for bad in BAD_PRIMES:
        support *= bad
    remaining = remove_prime_support(abs(numerator[0]), support)
    return {
        "prime": prime, "tower_residues": list(map(int, (z, x, y))),
        "denominator": denominator[2], "numerator": numerator[2],
        "quotient_has_other_valuation_obstruction": not remaining.nth_root(7, truncate_mode=True)[1],
    }


def screen(data, basis, line_polynomial):
    base = pari.Polrev(data["base_polynomial"], "z")

    def coefficient(row):
        return pari.Mod(pari.Polrev([pari(value) for value in row], "z"), base)

    cubic = pari.Polrev([coefficient(row) for row in data["cubic_over_KH"]] + [1], "y")
    constant, linear = map(coefficient, data["quadratic_over_KH"])
    coefficients = [
        [coefficient(row[j:j + BASE_DEGREE]) for j in range(0, DEGREE, BASE_DEGREE)]
        for row in basis
    ]
    def row_of(terms):
        return tuple(sum(sign*coefficients[i][j] for i, sign in terms) for j in range(6))

    digest = sha256()
    survivors = []
    groups = {}
    nonseparable = 0
    check_prime = 65537
    for terms in candidates():
        row = row_of(terms)
        if all(row[i]*row[j+3] == row[j]*row[i+3] for i, j in combinations(range(3), 2)):
            continue
        nonseparable += 1
        a, b = [pari.Polrev(row[offset:offset+3], "y") for offset in (0, 3)]
        norm, linear_term = exact_norm_trace(a, b, constant, linear, cubic)
        if nonseparable == 1:
            rational_row = [sum(sign * QQ(basis[i][j]) for i, sign in terms) for j in range(DEGREE)]
            reference = norm_trace_mod_prime(data, rational_row, check_prime)
            assert tuple(map(GF(check_prime), (norm, linear_term))) == reference
        residual = abs(norm)
        for prime in BAD_PRIMES:
            residual //= prime**residual.valuation(prime)
        good_norm = residual
        residual = remove_prime_support(good_norm, linear_term)
        group = groups.setdefault(abs(norm), (good_norm, []))
        group[1].append((terms, residual))
        unresolved = residual.nth_root(7, truncate_mode=True)[1]
        digest.update(canonical_json([terms, str(norm), str(linear_term), str(residual)]))
        if unresolved:
            survivors.append(terms)
    exceptional = signed_orbit_counts(groups, row_of, base, cubic, constant, linear, line_polynomial)
    return {
        "candidate_count": DEGREE**2,
        "nonseparable_count": nonseparable,
        "projected_valuation_obstruction_count": nonseparable - len(survivors),
        "ordered_trace_screen_sha256": digest.hexdigest(),
        "independent_coefficient_check_prime": check_prime,
        "unresolved_basis_terms": survivors,
        "distinct_nonseparable_absolute_norms": len(groups),
        "norm_groups_with_private_witness_for_every_member": private_obstructions(groups),
        "norm_groups_with_multiple_signed_orbits": exceptional,
        "shared_prime_relation": shared_prime_relation(basis, row_of, base, cubic, constant, linear),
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
    basis = json.loads(basis_bytes)
    assert len(basis) == DEGREE and all(len(row) == DEGREE for row in basis)
    source = (HERE / "fricke_seed_marked_field.json").read_bytes()
    line_source = (HERE / "fricke_parity_descent.json").read_bytes()
    line_polynomial = json.loads(line_source)["seed_line_field"]["polynomial_ascending"]
    pari.allocatemem(100_000_000, 700_000_000, silent=True)
    output = canonical_json({
        "schema": 1,
        "marked_field_sha256": sha256(source).hexdigest(),
        "reduced_basis_sha256": basis_hash,
        "line_field_source_sha256": sha256(line_source).hexdigest(),
        "screen": screen(json.loads(source), basis, line_polynomial),
    })
    if args.check:
        if output != (HERE / "fricke_seed_virtual_screen.json").read_bytes():
            raise SystemExit("Virtual-unit certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
