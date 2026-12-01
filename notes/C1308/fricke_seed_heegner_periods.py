"""Normalize the genus-Heegner logarithm by two integral real periods."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import AA, QQ, QuadraticField, RealBallField, kronecker

from fricke_seed_elliptic_derivative import coefficients, read_prime_table
from fricke_seed_heegner_integrals import precise_enclosure
from fricke_seed_heegner_value import LOWER_LEVEL, central_sum
from fricke_seed_product_order import canonical_json


HERE = Path(__file__).resolve().parent
CUTOFF = 2_000_000
REAL = RealBallField(160)
DISCRIMINANT = 13


def ball(interval):
    lower = REAL(interval["lower"])
    upper = REAL(interval["upper"])
    return lower.union(upper)


def certificate(prime_table):
    raw = prime_table.read_bytes()
    _, rows = read_prime_table(raw, CUTOFF)
    assert kronecker(DISCRIMINANT, -LOWER_LEVEL) == -1
    twisted = []
    for p, a, b in rows:
        sign = int(kronecker(77*DISCRIMINANT, p))
        # At 7 and 11 the good coefficients of g vanish, with the good recurrence.
        if p == 19:
            assert int(kronecker(77, p))*b == -1 and not a
        twisted.append((p, sign*a, sign*b))
    rational, irrational = coefficients(twisted, CUTOFF, {2, DISCRIMINANT, 47, 349})
    level = DISCRIMINANT**2*LOWER_LEVEL
    r, tail = central_sum(rational, level, REAL)
    b, _ = central_sum(irrational, level, REAL)
    s = REAL(3).sqrt()
    roots = [r+s*b, r-s*b]
    periods = [REAL(DISCRIMINANT).sqrt()*value.add_error(tail) for value in roots]
    assert all(value > 0 for value in periods)
    integrals = (HERE/"fricke_seed_heegner_integrals.json").read_bytes()
    logs = json.loads(integrals)["real_abel_jacobi_positive_negative"]
    plus, minus = [ball(interval)/period for interval, period in zip(logs, periods)]
    coordinates = [(plus+minus)/2, (plus-minus)/(2*s)]
    kernel_data = json.loads((HERE/"fricke_seed_quadratic_rank.json").read_bytes())
    field = QuadraticField(94, "a")
    ordinate_squared = field([QQ(x) for x in kernel_data["kernel_y_squared_ascending_in_sqrt94"]])
    places = sorted(field.embeddings(AA), key=lambda h: h(field.gen()), reverse=True)
    assert [h(ordinate_squared) > 0 for h in places] == [True, False]
    prefix = b"".join(b"%d %d %d\n" % row for row in rows)
    return {"twist_discriminant": DISCRIMINANT, "twist_level": level, "cutoff": CUTOFF,
            "signed_prime_prefix_sha256": sha256(prefix).hexdigest(),
            "integrals_sha256": sha256(integrals).hexdigest(),
            "absolute_fricke_winding_positive_to_negative": 3,
            "central_values": [precise_enclosure(value, tail) for value in roots],
            "positive_negative_periods": [precise_enclosure(value, 0) for value in periods],
            "coordinates_in_period_and_fricke_period": [precise_enclosure(value, 0) for value in coordinates]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-table", required=True, type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = canonical_json(certificate(args.prime_table))
    if args.check:
        assert output == (HERE/"fricke_seed_heegner_periods.json").read_bytes()
        print("Verified the real periods and normalized Heegner coordinates.")
    else:
        print(output.decode(), end="")
