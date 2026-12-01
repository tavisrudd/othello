"""Screen short integral traces against the prescribed mirror cubic."""

import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

from sage.all import GF, QQ, PolynomialRing, pari, prime_range

from fricke_seed_product_order import BAD_PRIMES, canonical_json, supported_discriminant


HERE = Path(__file__).resolve().parent
SHIFT = 2
PRIME_BOUND = 199


def signs_and_indices(size):
    for weight in (1, 2):
        for indices in combinations(range(1, size), weight):
            yield from (tuple(zip(indices, signs))
                        for signs in product((1, -1), repeat=weight))


def usable_places(data, models, integral_powers):
    """Yield degree-one places with simple cubic and quadratic reductions."""
    for prime in prime_range(3, PRIME_BOUND+1):
        if prime in BAD_PRIMES:
            continue
        finite = GF(prime)
        ring = PolynomialRing(finite, "t")

        def reduce(row):
            return ring([finite(QQ(v)) for v in row])

        base = ring(data["base_polynomial"])
        try:
            relative = [[reduce(row) for row in models[name]["relative_nonleading_coefficients"]]
                        for name in ("cubic", "quadratic")]
            basis = [reduce(row) for row in integral_powers]
        except (TypeError, ValueError, ZeroDivisionError):
            continue
        for root, multiplicity in sorted(base.roots(), key=lambda value: int(value[0]), reverse=True):
            if multiplicity != 1:
                continue
            cubic, quad = [ring([row(root) for row in rows]+[1]) for rows in relative]
            if not cubic.is_squarefree() or not quad.is_squarefree():
                continue
            degrees = sorted(int(factor.degree()) for factor, _ in cubic.factor())
            assert degrees in ([1, 1, 1], [3])
            if quad.is_irreducible():
                residue = GF(prime**2, "y", modulus=quad)
                y = residue.gen()
            else:
                residue = finite
                y = min(quad.roots(multiplicities=False), key=int)
            ybar = -y-quad[1]
            yield int(prime), int(root), degrees, ring, [
                (polynomial(y), polynomial(ybar)) for polynomial in basis
            ]


def compute(marked, mirror):
    models = mirror["result"]["models"]
    z, y = map(pari, ("z", "y"))
    base = pari.Polrev(marked["base_polynomial"], "z")

    def coefficient(row):
        return pari.Mod(pari.Polrev([pari(v) for v in row], "z"), base)

    quad = pari.Polrev([coefficient(row) for row in
                        models["quadratic"]["relative_nonleading_coefficients"]]+[1], "y")
    y_absolute = pari.Polrev(models["quadratic"]["absolute_polynomial_ascending"], "z")
    y_nf = pari.nfinit([y_absolute, BAD_PRIMES])
    supported_discriminant(y_nf)
    integral = list(y_nf.nf_get_zk())
    assert len(integral) == 32 and integral[0] == 1
    power_coefficients = [[QQ(v.lift().polcoef(i, "z")) for i in range(32)] for v in integral]
    y_root = pari.Mod(y, quad)
    assert y_absolute.subst("z", y_root) == 0
    relative = [v.lift().subst("z", y_root) for v in integral]
    seventh = list(y_nf.idealprimedec(7))
    assert len(seventh) == 1 and (seventh[0].pr_get_e(), seventh[0].pr_get_f()) == (16, 2)
    mod7 = y_nf.nfmodprinit(seventh[0])
    residues = [y_nf.nfmodpr(v, mod7) for v in integral]
    count = 0
    residue_count = 0
    rows = []
    for terms in signs_and_indices(len(integral)):
        residue = sum(s*residues[i] for i, s in terms)
        for shift in range(-SHIFT, SHIFT+1):
            count += 1
            if residue+shift != 3:
                continue
            residue_count += 1
            h = pari.Mod(shift+sum(s*relative[i] for i, s in terms), quad)
            if h.lift().poldegree("y") == 1:
                rows.append((shift, terms))
    mixed_count = len(rows)

    def compatible(shift, terms, values, ring, degrees):
        h = shift+sum(sign*values[i][0] for i, sign in terms)
        conjugate = shift+sum(sign*values[i][1] for i, sign in terms)
        a, b = ring.base_ring()(h+conjugate), ring.base_ring()(h*conjugate)
        g = ring([-a*a+2*a+2*b-2, a+b-3, -a, 1])
        # The root of a monic integral trace cubic must be integral. A
        # split cubic field has three residue coordinates in the base
        # field. In the inert field Frobenius fixes the reduced root or
        # cycles all three conjugates.
        if degrees == [1, 1, 1]:
            return sum(m for _, m in g.roots()) == 3
        return g.is_irreducible() or any(m == 3 for _, m in g.roots())

    places = []
    for prime, root, degrees, ring, values in usable_places(marked, models, power_coefficients):
        rows = [row for row in rows if compatible(*row, values, ring, degrees)]
        places.append({"prime": prime, "base_root": root, "cubic_factor_degrees": degrees,
                       "survivors": len(rows)})
        if not rows:
            break
    return {
        "first_basis_index_excluded_from_signs": 0,
        "signed_weight_range": [1, 2], "integer_shift_range": [-SHIFT, SHIFT],
        "candidate_count": count, "residue_three_count": residue_count,
        "mixed_residue_three_count": mixed_count, "prime_bound": PRIME_BOUND,
        "used_degree_one_places": places, "unresolved_shift_and_terms": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()
    marked = (HERE / "fricke_seed_marked_field.json").read_bytes()
    mirror = (HERE / "fricke_seed_mirror_field.json").read_bytes()
    mirror_data = json.loads(mirror)
    assert sha256(marked).hexdigest() == mirror_data["marked_field_sha256"]
    pari.allocatemem(64_000_000, 500_000_000, silent=True)
    certificate = canonical_json({
        "schema": 1,
        "marked_field_sha256": sha256(marked).hexdigest(),
        "mirror_field_sha256": sha256(mirror).hexdigest(),
        "result": compute(json.loads(marked), mirror_data),
    })
    if args.check:
        if certificate != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Torus integral-trace search differs from replay.")
    else:
        print(certificate.decode(), end="")


if __name__ == "__main__":
    main()
