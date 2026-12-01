"""Build the Cayley chart and test integrality on the mirror norm torus."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import GF, QQ, ZZ, NumberField, PolynomialRing, pari

from fricke_seed_product_order import BAD_PRIMES, BASE_DEGREE, canonical_json


HERE = Path(__file__).resolve().parent
TEST_PRIME = 23
GRID_BOUND = 8


def residue_obstruction(base, cubic, radicand, rows, prime):
    """Find all bad residue classes with the first chart coordinate a unit."""
    base_ring = PolynomialRing(GF(prime), "z")
    factors = list(base_ring(base).factor())
    assert all(multiplicity == 1 for _, multiplicity in factors)
    failed = set()
    for factor, _ in factors:
        if factor.degree() == 1:
            finite = GF(prime)
            z = -factor[0]
        else:
            finite = GF(prime**factor.degree(), "z", modulus=factor)
            z = finite.gen()

        def evaluate(coefficients):
            return sum(finite(QQ(v)) * z**i for i, v in enumerate(coefficients))

        ring = PolynomialRing(finite, "x")
        rel = ring([evaluate(coefficient) for coefficient in cubic]+[1])
        p, q, r = [ring([evaluate(coefficient) for coefficient in row]) for row in rows]
        d = evaluate(radicand)
        assert d
        for s in range(1, prime):
            for t in range(prime):
                x = s*q+t*r+(t*t-d)/finite(s)*p
                trace = 3*x[0]-rel[2]*x[1]+(rel[2]**2-2*rel[1])*x[2]
                if rel.resultant(x)+d*trace == 0:
                    failed.add((s, t))
    return {
        "prime": prime,
        "base_factor_degrees": sorted(int(factor.degree()) for factor, _ in factors),
        "domain_size": (prime-1)*prime,
        "nonintegral_class_count": len(failed),
        "nonintegral_t_residues_by_nonzero_s": {
            str(s): sorted(t for u, t in failed if u == s) for s in range(1, prime)
        },
    }


def compute(data, mirror):
    base = pari.Polrev(data["base_polynomial"], "z")
    rational_ring = PolynomialRing(QQ, "z")
    base_field = NumberField(rational_ring(base), "zeta")

    def coefficient(row):
        return pari.Mod(pari.Polrev([pari(str(value)) for value in row], "z"), base)

    models = mirror["result"]["models"]
    cubic_coefficients = models["cubic"]["relative_nonleading_coefficients"]
    cubic = pari.Polrev([coefficient(row) for row in cubic_coefficients]+[1], "y")
    constant, linear = map(coefficient, models["quadratic"]["relative_nonleading_coefficients"])
    radicand = linear*linear/4-constant

    def algebra(element):
        return pari.Mod(element, cubic)

    def trace(element):
        return pari.trace(algebra(element))

    def form(element):
        return (trace(element)**2-trace(element*element))/2

    def polar(left, right):
        return trace(left)*trace(right)-trace(left*right)

    generator = algebra(pari("y"))
    # A reciprocal of a nonzero trace-zero element gives an isotropic vector.
    p = 1/(generator-trace(generator)/3)
    assert form(p) == 0 and polar(p, 1)
    q = algebra(1)/polar(p, 1)
    q -= form(q)*p
    r = generator-polar(p, generator)*q-polar(q, generator)*p
    discriminant = pari.poldisc(cubic)
    root = base_field(rational_ring(discriminant.lift())).sqrt()
    change = pari.matrix(3, 3, [element.lift().polcoef(i, "y")
                                for element in (p, q, r) for i in range(3)])
    scale = coefficient(root.vector())*pari.matdet(change)
    assert scale and form(r) == -scale*scale
    r /= scale
    assert form(p) == form(q) == 0 and form(r) == -1
    assert polar(p, q) == 1 and polar(p, r) == polar(q, r) == 0

    def parameter(s, t):
        x = s*q+t*r+(t*t-radicand)/s*p
        assert form(x) == -radicand
        return x

    numerator_norm = QQ(pari.norm(4*radicand))**3
    assert numerator_norm.valuation(TEST_PRIME) == 0

    def rational_norm(x):
        denominator = pari.norm(x)+radicand*trace(x)
        assert denominator
        # The numerator and denominator of the Cayley ratio have the same
        # cubic norm because the second elementary symmetric value is -D.
        return numerator_norm/QQ(pari.norm(denominator))**2

    min_bits, max_bits = None, 0
    smallest = None
    unresolved = []
    digest = sha256()
    for s in range(1, GRID_BOUND+1):
        for t in range(-GRID_BOUND, GRID_BOUND+1):
            x = parameter(s, t)
            norm = rational_norm(x)
            denominator = norm.denominator()
            for prime in BAD_PRIMES:
                denominator //= prime**denominator.valuation(prime)
            bits = int(denominator.nbits())
            if denominator == 1:
                unresolved.append([s, t])
            max_bits = max(bits, max_bits)
            if min_bits is None or bits < min_bits:
                min_bits, smallest = bits, [s, t]
            digest.update(canonical_json([s, t, str(norm), str(denominator)]))

    # Verify the norm formula on the closest point using the trace itself.
    x = parameter(*smallest)
    assert rational_norm(x) == QQ(pari.norm(pari.norm(4*radicand/(x*x-radicand))))

    def encode(value):
        value = pari.Mod(value, base).lift()
        return [str(value.polcoef(i, "z")) for i in range(BASE_DEGREE)]

    encoded_radicand = encode(radicand)
    encoded_rows = [[encode(element.lift().polcoef(i, "y")) for i in range(3)]
                    for element in (p, q, r)]
    fixture = canonical_json({
        "quadratic_radicand": encoded_radicand,
        "cubic_basis_p_q_r_in_tower_coefficients": encoded_rows,
    })
    residue = residue_obstruction(
        data["base_polynomial"], cubic_coefficients, encoded_radicand, encoded_rows, TEST_PRIME,
    )
    for s, t in ((6, 0), (1, 0), (2, 1)):
        predicted = t % TEST_PRIME in residue["nonintegral_t_residues_by_nonzero_s"][str(s)]
        assert predicted == (rational_norm(parameter(s, t)).valuation(TEST_PRIME) < 0)

    return {
        "chart_fixture_sha256": sha256(fixture).hexdigest(),
        "rational_integer_grid": {
            "positive_s_interval": [1, GRID_BOUND],
            "t_interval": [-GRID_BOUND, GRID_BOUND],
            "candidate_count": GRID_BOUND*(2*GRID_BOUND+1),
            "unresolved_by_rational_norm": unresolved,
            "smallest_norm_denominator_grid_point": smallest,
            "good_denominator_bits_range": [min_bits, max_bits],
            "ordered_rational_norm_and_good_denominator_sha256": digest.hexdigest(),
        },
        "exact_nonintegral_congruence_classes": residue,
    }, fixture


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export-chart", type=Path, help="write exact tower rows for p, q, r, and D")
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()

    marked = (HERE / "fricke_seed_marked_field.json").read_bytes()
    mirror = (HERE / "fricke_seed_mirror_field.json").read_bytes()
    mirror_data = json.loads(mirror)
    assert mirror_data["marked_field_sha256"] == sha256(marked).hexdigest()
    pari.allocatemem(64_000_000, 650_000_000, silent=True)
    result, fixture = compute(json.loads(marked), mirror_data)
    output = canonical_json({
        "schema": 1,
        "marked_field_sha256": sha256(marked).hexdigest(),
        "mirror_field_sha256": sha256(mirror).hexdigest(),
        "fixed_support_primes": BAD_PRIMES,
        "result": result,
    })
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Mirror norm-torus certificate differs from replay.")
    else:
        print(output.decode(), end="")
    if args.export_chart:
        args.export_chart.write_bytes(fixture)


if __name__ == "__main__":
    main()
