"""Find auxiliary 3-isogeny units and bound their mirror detector equation."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from math import gcd
from pathlib import Path

from sage.all import EllipticCurve, GF, QQ, NumberField, PolynomialRing, QuadraticField, matrix, pari

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_mirror_unit_equation import certify_s_unit
from fricke_seed_mirror_unit_exponent_sieve import residue_places
from fricke_seed_product_order import BAD_PRIMES, BASE_DEGREE, canonical_json, supported_discriminant


HERE = Path(__file__).resolve().parent


def detector_exponents():
    """Enumerate the two normalized valuation triangles at denominator exponent two."""
    triangle = [(i, j) for i in range(-14, 8) for j in range(-14, 8) if i+j >= -7]
    assert len(triangle) == 253
    nonpositive_count = 0
    boundary = []
    for i, j in triangle:
        for a, b in triangle:
            # Restore the contributions of the r and 1+r columns, then
            # invert the auxiliary block [[-3,-1],[4,-3]].
            first, second = a+3*(i+j), b-3*j
            k, l = -3*first+second, -4*first-3*second
            if k % 13 or l % 13:
                continue
            nonpositive_count += 1
            if max(-i-j, i, j) == 7 or max(a, b, -a-b) == 7:
                boundary.append((2*i, 2*j, 2*(k//13), 2*(l//13)))
    assert len(boundary) == len(set(boundary))
    return nonpositive_count, boundary


def check_boundary(anchors, boundary):
    outcomes = []
    primes = [p for p in BAD_PRIMES if p != 349]
    assert all(pow(p, 174, 349) == 348 for p in primes)
    for p in primes:
        for scale in (QQ(p), 1/QQ(p)):
            for sign in (1, -1):
                scalar = sign*scale/QQ(349)**2
                counts = Counter()
                survivors = []
                for exponents in boundary:
                    for prime, residues, d in anchors:
                        b = int(scalar.numerator())*pow(int(scalar.denominator()), -1, prime)
                        for value, exponent in zip(residues, exponents):
                            b = b*pow(value, exponent, prime) % prime
                        tested = (1-b)*pow(d, -1, prime) % prime
                        if pow(tested, (prime-1)//2, prime) == prime-1:
                            counts[prime] += 1
                            break
                    else:
                        survivors.append(exponents)
                outcomes.append({
                    "scalar": str(scalar), "first_obstruction_counts": dict(counts),
                    "surviving_exponents": survivors,
                })
    return outcomes


def auxiliary_residues(base, cubic, radicand, root_a, curve, x3):
    _, rows = residue_places(base, cubic, radicand, root_a, curve)
    a_coefficients = [QQ(root_a.lift().polcoef(i, "z")) for i in range(BASE_DEGREE)]
    anchors = []
    for prime, residues in rows.items():
        finite = GF(prime)
        for z, x, ratio, companion, d in residues:
            a = sum(finite(c)*finite(z)**i for i, c in enumerate(a_coefficients))

            def transport(value):
                return finite(value[0])+a*finite(value[1])

            a4, a6, marker = map(transport, (curve.a4(), curve.a6(), x3))

            def double(value):
                return (3*value*value+a4)**2/(4*(value**3+a4*value+a6))-2*value

            x = finite(x)
            twice = double(x)
            four = double(twice)
            t = (x-marker)/(twice-marker)
            qt = (twice-marker)/(four-marker)
            assert all((ratio, companion, t, qt, d))
            anchors.append((prime, (ratio, companion, int(t), int(qt)), d))
    return anchors


def twist_torsion_control(curve, x3):
    marker_square = -7*(x3**3+curve.a4()*x3+curve.a6())
    valuation = int(marker_square.norm().valuation(3))
    assert valuation % 2
    reductions = []
    for prime, root in ((13, 4), (23, 5)):
        finite = GF(prime)
        a = finite(root)
        assert a*a == 94
        a4, a6 = [finite(value[0])+a*finite(value[1])
                  for value in (curve.a4(), curve.a6())]
        twist = EllipticCurve(finite, [49*a4, -343*a6])
        reductions.append([prime, root, int(twist.cardinality())])
    assert gcd(reductions[0][2], reductions[1][2]) == 1
    assert reductions[0][2] % reductions[1][0] and reductions[1][2] % reductions[0][0]
    return {"signed_three_marker_norm_valuation_at_3": valuation,
            "order_checks_p_sqrt94_order": reductions}


def compute(marked, mirror, line):
    z, y = map(pari, ("z", "y"))
    base, _, root_a, _ = pari.polcompositum(pari.Polrev(line, "z"), z*z-94, 1)[0]
    assert base == pari.Polrev(marked["base_polynomial"], "z")
    cubic_model = mirror["models"]["cubic"]
    absolute = pari.Polrev(cubic_model["absolute_polynomial_ascending"], "z")
    nf = pari.nfinit([absolute, BAD_PRIMES])
    supported_discriminant(nf)
    absolute_root = pari.Mod(z, absolute)

    def read_base(row):
        return pari.Mod(pari.Polrev([pari(v) for v in row], "z"), base)

    def relative(rows):
        return pari.Polrev([read_base(row) for row in rows]+[1], "y")

    compact = relative(cubic_model["relative_nonleading_coefficients"])
    embeddings = [pari.Mod(root, absolute) for root in pari.nfisincl(base, nf)]
    embedding, = [
        image for image in embeddings
        if sum(compact.polcoef(i, "y").lift().subst("z", image)*absolute_root**i
               for i in range(3)) == -absolute_root**3
    ]
    raw = relative(mirror["raw_marked_line_cubic_nonleading_coefficients"])
    raw_at_embedding = pari.Polrev([raw.polcoef(i, "y").lift().subst("z", embedding)
                                   for i in range(3)]+[1], "y")
    roots = list(nf.nfroots(raw_at_embedding))
    assert len(roots) == 3
    x = roots[0]
    absolute_a = root_a.lift().subst("z", embedding)
    seed = QuadraticField(94, "a")
    curve = velu_quotient(parameter(seed.gen()-11)).codomain()
    x3, = curve.division_polynomial(3).roots(multiplicities=False)

    def transport(value):
        return pari(value[0])+absolute_a*pari(value[1])

    a4, a6, marker = map(transport, (curve.a4(), curve.a6(), x3))

    def square_y(value):
        return value**3+a4*value+a6

    def double(value):
        return (3*value*value+a4)**2/(4*square_y(value))-2*value

    twice = double(x)
    four = double(twice)
    assert double(four) == x and all(v in roots for v in (x, twice, four))
    r = (x-twice)/(twice-four)
    s = 1+r
    t = (x-marker)/(twice-marker)
    qt = (twice-marker)/(four-marker)
    assert t*qt*(four-marker)/(x-marker) == 1

    def ordinate_ratio(value, doubled):
        return (3*value*value+a4)*(value-doubled)/(2*square_y(value))-1

    assert ordinate_ratio(x, twice) == r/s**2
    assert ordinate_ratio(twice, four) == -s/r**2
    rationals = PolynomialRing(QQ, "z")
    field = NumberField(rationals(absolute), "X")
    values = [r, s, t, qt]
    units = {name: certify_s_unit(field(rationals(value.lift())))
             for name, value in zip(("r", "1+r", "t", "q(t)"), values)}

    valuation_rows = {"75": [], "278": []}
    for prime in nf.idealprimedec(349):
        if prime.pr_get_e() != 7:
            continue
        root, = [z for z in (75, 278) if nf.idealval(embedding-z, prime) > 0]
        assert prime.pr_get_f() == 1
        valuation_rows[str(root)].append([int(nf.idealval(v, prime)) for v in values])
    for rows in valuation_rows.values():
        rows.sort()
    first, second = valuation_rows["75"], valuation_rows["278"]
    assert first == [[-1, -1, 0, 0], [0, 1, 0, 0], [1, 0, 0, 0]]
    assert second == [[-3, -3, -3, -1], [0, 3, 4, -3], [3, 0, -1, 4]]
    assert matrix(QQ, first+second).rank() == matrix(GF(2), first+second).rank() == 4
    assert matrix(QQ, [row[2:] for row in second[:2]]).det() == 13
    for root in valuation_rows:
        assert mirror["models"]["quadratic"]["absolute_prime_e_f_over_base_root_at_349"][root] == [[7,2]]

    radicand = -read_base(mirror["raw_twisted_quadratic_nonleading_coefficients"][0])
    anchors = auxiliary_residues(base, raw, radicand, root_a, curve, x3)
    allowed, boundary = detector_exponents()
    result = check_boundary(anchors, boundary)
    return {
        "rational_cyclic_three_kernel_x_in_K": [str(x3[0]), str(x3[1])],
        "rational_torsion_control_for_minus_seven_twist": twist_torsion_control(curve, x3),
        "s_unit_minimal_polynomial_checks": units,
        "ordinate_ratios_dependent": True,
        "joint_349_valuation_rows_r_s_t_qt": valuation_rows,
        "joint_349_valuation_rank_over_Q_and_F2": 4,
        "auxiliary_two_row_determinant": 13,
        "denominator_exponent_two_detector_test": {
            "nonpositive_tuples_per_scalar": allowed,
            "boundary_tuples_per_scalar": len(boundary),
            "total_boundary_checks": len(boundary)*len(result),
            "good_prime_anchors": sorted({p for p, _, _ in anchors}),
            "results": result,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()
    marked = (HERE / "fricke_seed_marked_field.json").read_bytes()
    mirror = (HERE / "fricke_seed_mirror_field.json").read_bytes()
    parity = (HERE / "fricke_parity_descent.json").read_bytes()
    source = json.loads(mirror)
    assert source["marked_field_sha256"] == sha256(marked).hexdigest()
    assert source["line_field_source_sha256"] == sha256(parity).hexdigest()
    line = json.loads(parity)["seed_line_field"]["polynomial_ascending"]
    pari.allocatemem(64_000_000, 700_000_000, silent=True)
    output = canonical_json({
        "schema": 1, "fixed_support_primes": BAD_PRIMES,
        "marked_field_sha256": sha256(marked).hexdigest(),
        "mirror_field_sha256": sha256(mirror).hexdigest(),
        "line_field_source_sha256": sha256(parity).hexdigest(),
        "result": compute(json.loads(marked), source["result"], line),
    })
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Mirror torsion-unit certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
