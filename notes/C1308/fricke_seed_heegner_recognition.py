"""Try bounded simultaneous recognition of the Heegner logarithm on B."""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from sage.all import EllipticCurve, QuadraticField, RealField, ZZ, matrix, pari, vector

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_product_order import canonical_json


HERE = Path(__file__).resolve().parent
AXIS_BOUND = 256
PRECISION = 320
PARI_PRECISION = 300


def real_models():
    field = QuadraticField(94, "a")
    a = field.gen()
    seed = velu_quotient(parameter(a - 11)).codomain()
    curve = EllipticCurve(field, [49*seed.a4(), -343*seed.a6()]).global_minimal_model()
    real = RealField(PRECISION)
    embeddings = sorted(field.embeddings(real), key=lambda e: e(a), reverse=True)
    circles = []
    for embedding in embeddings:
        local = curve.change_ring(embedding)
        elliptic = pari([pari(c) for c in local.ainvs()]).ellinit()
        period, = [period for period in elliptic.ellperiods(precision=PARI_PRECISION)
                   if not period.imag()]
        assert period.bitprecision() >= PARI_PRECISION
        circles.append((elliptic, period))
    return curve, real, embeddings, circles


def x_window(circle, coordinate, error, real):
    """Numerical image of a small real circle interval under the abscissa."""
    coordinate -= coordinate.round()
    if abs(coordinate) <= error:
        return None
    curve, period = circle

    def image(t):
        point = curve.ellztopoint(period*pari(t), precision=PARI_PRECISION)
        return real(point[0].real())

    endpoints = [image(coordinate+delta) for delta in (-error, error)]
    if abs(abs(coordinate)-real(1)/2) <= error:
        endpoints.append(image(real(1)/2))
    return image(coordinate), min(endpoints), max(endpoints)


def candidates(left, right, root, real, a):
    """Generate rational pairs by short combinations in five residual lattices."""
    x, lower, upper = left
    y, other_lower, other_upper = right
    p0 = ZZ(((x+y)/2).round())
    q0 = ZZ(((x-y)/(2*root)).round())
    first = x-p0-root*q0
    second = y-p0+root*q0
    err_first = max(x-lower, upper-x, real("1e-45"))
    err_second = max(y-other_lower, other_upper-y, real("1e-45"))
    for weight in (real(1)/1000, real(1)/30, real(1), real(30), real(1000)):
        s1, s2 = weight/err_first, weight/err_second
        lattice = matrix(ZZ, [
            [0, ZZ(s1.round()), ZZ(s2.round())],
            [0, ZZ((s1*root).round()), ZZ((-s2*root).round())],
            [1, ZZ((-s1*first).round()), ZZ((-s2*second).round())],
        ])
        _, transform = lattice.LLL(transformation=True)
        for row in product((-1, 0, 1), repeat=3):
            p, q, d = vector(ZZ, row)*transform
            if d <= 0:
                continue
            p, q = p+d*p0, q+d*q0
            xp, xm = (real(p)+real(q)*root)/d, (real(p)-real(q)*root)/d
            if lower <= xp <= upper and other_lower <= xm <= other_upper:
                yield (p+q*a)/d


def compute(raw_periods):
    curve, real, embeddings, circles = real_models()
    a = curve.base_field().gen()
    vals = json.loads(raw_periods)["coordinates_in_period_and_fricke_period"]
    limits = [(real(interval["lower"]), real(interval["upper"])) for interval in vals]
    u, v = [(l+h)/2 for l, h in limits]
    du, dv = [(h-l)/2 for l, h in limits]
    root = real(94).sqrt()
    assert 0 < du < real("1e-24") and 0 < dv < real("1e-24")
    skipped = 0
    hits = 0
    seen = set()
    points = []
    for m in range(1, AXIS_BOUND+1):
        # The abscissa on a real elliptic circle is even. The two signs of
        # the other period coordinate give the same abscissa candidates.
        left = x_window(circles[0], m*u, m*du, real)
        right = x_window(circles[1], 3*m*v, 3*m*dv, real)
        if left is None or right is None:
            skipped += 1
            continue
        for x in candidates(left, right, root, real, a):
            hits += 1
            if x in seen:
                continue
            seen.add(x)
            rhs = x**3+curve.a2()*x*x+curve.a4()*x+curve.a6()
            if rhs.norm().is_square() and rhs.is_square():
                point = curve(x, rhs.sqrt())
                points.append({
                    "axis_multiplier": m,
                    "coordinates_ascending_in_sqrt94": [[str(c) for c in z.list()] for z in point.xy()],
                    "ordinate_signs_at_real_embeddings": [int(e(point.xy()[1]).sign()) for e in embeddings],
                })
    return {
        "schema": 1,
        "period_source_sha256": sha256(raw_periods).hexdigest(),
        "maximum_axis_multiplier": AXIS_BOUND,
        "numerical_real_precision_bits": PRECISION,
        "numerical_pari_precision_bits": PARI_PRECISION,
        "skipped_pole_windows": skipped,
        "numerical_hits_including_duplicates": hits,
        "distinct_abscissas_exactly_tested": len(seen),
        "exact_curve_points": points,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw = (HERE/"fricke_seed_heegner_periods.json").read_bytes()
    output = canonical_json(compute(raw))
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Heegner recognition differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
