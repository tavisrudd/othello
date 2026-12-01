"""Test trace discriminants and the marked cubic at seven."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from sage.all import QQ, ZZ, pari

from fricke_seed_product_order import BAD_PRIMES, canonical_json, supported_discriminant
from fricke_seed_torus_trace_search import SHIFT, signs_and_indices, usable_places


HERE = Path(__file__).resolve().parent
EXTENDED_SHIFT = 32


def local_cubic_tests(base_field, prime, uniformizer):
    """Use the first noncanceling Cardano residue to identify the cubic line."""
    modulus = base_field.nfmodprinit(prime)

    def valuation(value):
        return int(base_field.idealval(value, prime))

    def residue(value, exponent):
        return base_field.nfmodpr(value/uniformizer**exponent, modulus)

    def square_class(value):
        exponent = valuation(value)
        symbol = residue(value, exponent)**24
        assert symbol == 1 or symbol == 6
        return exponent, symbol == 1

    def cube_coordinates(exponent, leading):
        cube_symbol = leading**16
        log = next(j for j in range(3) if cube_symbol == 2**j % 7)
        pair = (exponent % 3, log)
        return min(pair, tuple(-coordinate % 3 for coordinate in pair))

    def kummer_line(coefficients):
        c0, c1, c2 = coefficients
        p = c1-c2*c2/3
        q = c0-c1*c2/3+2*c2**3/27
        radicand = q*q/4+p**3/27
        v, square_residue = square_class(radicand)
        assert v % 2 == 0 and square_residue
        k = v//2
        least = min(valuation(q), k) if q else k
        square_root = pari.sqrt(residue(radicand, 2*k)) if least == k else 0
        constant = residue(-q/2, least) if q else 0
        leading = constant+square_root
        if not leading:
            leading = constant-square_root
        assert leading
        return cube_coordinates(least, leading)

    def unit_leading_cube_class(value):
        exponent = valuation(value)
        return cube_coordinates(exponent, residue(value, exponent))

    return square_class, kummer_line, unit_leading_cube_class


def split_at_seventeen(marked, models, powers, rows):
    outcomes = []
    for prime, root, degrees, ring, values in usable_places(marked, models, powers):
        if prime > 17 or len(outcomes) == 2:
            break
        if prime != 17:
            continue
        assert degrees == [1, 1, 1]
        survivors = []
        for shift, terms in rows:
            h = shift+sum(sign*values[i][0] for i, sign in terms)
            other = shift+sum(sign*values[i][1] for i, sign in terms)
            a, b = ring.base_ring()(h+other), ring.base_ring()(h*other)
            reduced = ring([-a*a+2*a+2*b-2, a+b-3, -a, 1])
            if sum(multiplicity for _, multiplicity in reduced.roots()) == 3:
                survivors.append((shift, terms))
        rows = survivors
        outcomes.append({"base_root": root, "survivors": len(rows)})
    assert len(outcomes) == 2
    return outcomes


def compute(marked, mirror):
    z, y = map(pari, ("z", "y"))
    base = pari.Polrev(marked["base_polynomial"], "z")
    models = mirror["result"]["models"]

    def relative(name):
        coefficients = [pari.Mod(pari.Polrev([pari(v) for v in row], "z"), base)
                        for row in models[name]["relative_nonleading_coefficients"]]
        return pari.Polrev(coefficients+[1], "y")

    quadratic, cubic = map(relative, ("quadratic", "cubic"))
    base_field = pari.nfinit([base, BAD_PRIMES])
    x_field, y_field = (
        pari.nfinit([pari.Polrev(models[name]["absolute_polynomial_ascending"], "z"), BAD_PRIMES])
        for name in ("cubic", "quadratic")
    )
    base_disc = supported_discriminant(base_field)
    cubic_disc = supported_discriminant(x_field)
    supported_discriminant(y_field)
    conductor_norm, remainder = cubic_disc.quo_rem(base_disc**3)
    assert remainder == 0 and conductor_norm == (2*7*47)**4
    assert conductor_norm.is_square()

    prime, = base_field.idealprimedec(7)
    assert (prime.pr_get_e(), prime.pr_get_f()) == (8, 2)
    uniformizer = pari.Mod(base_field.nfbasistoalg(base_field.idealappr(prime)), base)
    assert base_field.idealval(uniformizer, prime) == 1
    square_class, kummer_line, leading_line = local_cubic_tests(base_field, prime, uniformizer)
    prescribed = kummer_line([cubic.polcoef(i, "y") for i in range(3)])
    assert prescribed[0]

    integral = list(y_field.nf_get_zk())
    assert len(integral) == 32 and integral[0] == 1
    powers = [[QQ(v.lift().polcoef(i, "z")) for i in range(32)] for v in integral]
    y_root = pari.Mod(y, quadratic)
    assert pari.Polrev(models["quadratic"]["absolute_polynomial_ascending"], "z").subst("z", y_root) == 0
    basis = [v.lift().subst("z", y_root) for v in integral]
    qprime, = y_field.idealprimedec(7)
    assert (qprime.pr_get_e(), qprime.pr_get_f()) == (16, 2)
    qmodulus = y_field.nfmodprinit(qprime)
    residues = [y_field.nfmodpr(v, qmodulus) for v in integral]
    discriminant_quadratic = pari.poldisc(quadratic)
    assert square_class(discriminant_quadratic)[0] % 2 == 1

    pools = {}
    for bound in (SHIFT, EXTENDED_SHIFT):
        pools[bound] = {
            "counts": Counter({"zero_discriminant": 0, "generic_eisenstein_at_seven": 0}),
            "discriminant_classes": Counter(),
            "cubic_lines": Counter(),
            "matched": [],
        }
    digest = sha256()
    for terms in signs_and_indices(len(basis)):
        value = sum(sign*basis[i] for i, sign in terms)
        residue = sum(sign*residues[i] for i, sign in terms)
        for shift in range(-EXTENDED_SHIFT, EXTENDED_SHIFT+1):
            selected = [pool for bound, pool in pools.items() if abs(shift) <= bound]
            for pool in selected:
                pool["counts"]["total"] += 1
            if residue+shift != 3:
                continue
            for pool in selected:
                pool["counts"]["residue_three"] += 1
            h = pari.Mod(shift+value, quadratic)
            if h.lift().poldegree("y") != 1:
                continue
            a, b = pari.trace(h), pari.norm(h)
            c = h.lift().polcoef(1, "y")
            anti = a*a-4*b
            assert anti == discriminant_quadratic*c*c
            discriminant = anti*(b*b-4*a**3+12*a*b+18*b-27)
            g = y**3-a*y*y+(a+b-3)*y-a*a+2*a+2*b-2
            assert discriminant == pari.poldisc(g)
            s, n = a-6, b-3*a+9
            assert g.subst("y", y+2) == y**3-s*y*y+n*y-(s*s-4*n)
            for pool in selected:
                pool["counts"]["mixed_residue_three"] += 1
            if not discriminant:
                for pool in selected:
                    pool["counts"]["zero_discriminant"] += 1
                continue
            exponent, square_residue = square_class(discriminant)
            shape = exponent >= 2 and exponent % 2 == 0
            square = exponent % 2 == 0 and square_residue
            line = kummer_line([g.polcoef(i, "y") for i in range(3)]) if square else None
            eisenstein = base_field.idealval(anti, prime) == 1
            if eisenstein:
                assert not s or base_field.idealval(s, prime) >= 1
                assert not n or base_field.idealval(n, prime) >= 1
                assert exponent == 2 and line == leading_line(anti)
            norm = ZZ(pari.norm(discriminant))
            quotient, remainder = norm.quo_rem(conductor_norm)
            norm_square = norm > 0 and norm.is_square()
            quotient_square = remainder == 0 and quotient > 0 and quotient.is_square()
            assert quotient_square == (remainder == 0 and norm_square)
            for pool in selected:
                counts = pool["counts"]
                counts["positive_norm_square"] += int(norm_square)
                counts["negative_norm"] += int(norm < 0)
                counts["generic_eisenstein_at_seven"] += int(eisenstein)
                counts["integer_conductor_norm_divisibility"] += int(remainder == 0)
                counts["positive_integral_square_quotient"] += int(quotient_square)
                counts["local_discriminant_conductor_shape"] += int(shape)
                counts["exact_local_square"] += int(square)
                counts["ramified_local_cubic"] += int(line is not None and line[0] != 0)
                counts["prescribed_local_cubic"] += int(line == prescribed)
                pool["discriminant_classes"][(exponent, square_residue)] += 1
                if line is not None:
                    pool["cubic_lines"][line] += 1
                if line == prescribed:
                    pool["matched"].append((shift, terms))
            digest.update(canonical_json([shift, terms, str(norm), exponent, square_residue, line]))
    return {
        "relative_cubic_discriminant_norm": int(conductor_norm),
        "seven_uniformizer_sha256": sha256(str(uniformizer).encode()).hexdigest(),
        "prescribed_seven_kummer_line": prescribed,
        "pools": [
            {
                "shift_interval": [-bound, bound],
                "counts": dict(pool["counts"]),
                "local_discriminant_classes": [[v, square, count] for (v, square), count
                                                in sorted(pool["discriminant_classes"].items())],
                "local_cardano_kummer_lines": [[line, count] for line, count
                                               in sorted(pool["cubic_lines"].items())],
                "p17_checks_after_prescribed_line": split_at_seventeen(
                    marked, models, powers, pool["matched"],
                ),
            }
            for bound, pool in pools.items()
        ],
        "ordered_mixed_trace_discriminant_checks_sha256": digest.hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()
    marked = (HERE / "fricke_seed_marked_field.json").read_bytes()
    mirror = (HERE / "fricke_seed_mirror_field.json").read_bytes()
    mirror_data = json.loads(mirror)
    assert mirror_data["marked_field_sha256"] == sha256(marked).hexdigest()
    pari.allocatemem(50_000_000, 650_000_000, silent=True)
    certificate = canonical_json({
        "schema": 1, "marked_field_sha256": sha256(marked).hexdigest(),
        "mirror_field_sha256": sha256(mirror).hexdigest(),
        "result": compute(json.loads(marked), mirror_data),
    })
    if args.check:
        if certificate != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Torus trace conductor certificate differs from replay.")
    else:
        print(certificate.decode(), end="")


if __name__ == "__main__":
    main()
