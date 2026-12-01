"""Construct the ordinary CM isogeny with the marked mirror kernel."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, QuadraticField, pari

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_mirror_unit_exponent_sieve import residue_places
from fricke_seed_product_order import canonical_json

HERE = Path(__file__).resolve().parent


def point_search(base, cubic, radicand, sqrt94, curve):
    """Sieve the balanced x-coordinate D*V/(R*conjugate(R))."""
    anchors = residue_places(base, cubic, radicand, sqrt94, curve)[1]
    local = []
    for prime, rows in anchors.items():
        if prime % 3 != 1:
            continue
        k = GF(prime)
        for root in k.zeta(3), k.zeta(3)**2:
            slope = 3*(1-root)/4
            b0 = (slope-1)/slope**3
            for z, x, ratio, companion, d in rows:
                r = k(ratio)
                orbit = [r, -1/(1+r), -(1+r)/r]
                a = r + root**2*orbit[1] + root*orbit[2]
                abar = r + root*orbit[1] + root**2*orbit[2]
                if a and abar:
                    local.append((prime, int(root), int(sum(orbit)), int((a/abar)**3),
                                  int(b0), d))
    local = sorted(set(local))
    failures = Counter()
    survivors = []
    for coeffs in product(range(-3, 4), repeat=4):
        a, b, c, e = coeffs
        for prime, root, trace, phase, b0, d in local:
            value = (a + b*trace + root*(c + e*trace)) % prime
            test = d * (value**3 * phase + b0) % prime
            if pow(test, (prime-1)//2, prime) == prime-1:
                failures[prime] += 1
                break
        else:
            survivors.append(coeffs)
    return {"coefficient_interval": [-3, 3], "tuple_count": 7**4,
            "distinct_residue_tests": local, "first_obstruction_counts": dict(failures),
            "survivors": survivors}


def curve_certificate():
    inputs = ["fricke_seed_marked_field.json", "fricke_seed_mirror_field.json",
              "fricke_parity_descent.json"]
    sources = [(HERE / name).read_bytes() for name in inputs]
    marked, mirror, descent = map(json.loads, sources)
    data = mirror["result"]
    z, y, w = map(pari, ("z", "y", "x"))
    base = pari.Polrev(marked["base_polynomial"], "z")
    line = pari.Polrev(descent["seed_line_field"]["polynomial_ascending"], "z")
    combined, _, sqrt94, _ = pari.polcompositum(line, z*z-94, 1)[0]
    assert combined == base and sqrt94**2 == 94

    def base_element(row):
        return pari.Mod(pari.Polrev([pari(a) for a in row], "z"), base)

    cubic = pari.Polrev([base_element(row) for row in
                         data["raw_marked_line_cubic_nonleading_coefficients"]]+[1], "y")
    constant, linear = map(base_element, data["raw_twisted_quadratic_nonleading_coefficients"])
    assert linear == 0
    radicand = -constant
    seed = QuadraticField(94, "a")
    curve = velu_quotient(parameter(seed.gen()-11)).codomain()
    a4, a6 = [pari(v[0])+sqrt94*pari(v[1]) for v in (curve.a4(), curve.a6())]

    def double(x):
        return (3*x*x+a4)**2/(4*(x**3+a4*x+a6))-2*x

    first = pari.Mod(y, cubic)
    second = double(first)
    third = double(second)
    assert double(third) == first and cubic.subst("y", second) == 0
    assert len({str(x) for x in (first, second, third)}) == 3
    r = (first-second)/(second-third)
    orbit = [r, -1/(1+r), -(1+r)/r]
    assert orbit[1] == (second-third)/(third-first)
    omega = pari.Mod(w, w*w+w+1)

    def resolvent(a, b, c):
        return a+omega**2*b+omega*c

    resol = resolvent(*orbit)
    assert resol and resolvent(orbit[1], orbit[2], orbit[0]) == omega*resol
    rcube = resol**3
    # Both coefficients land back in the degree-16 base.
    coeffs = []
    for i in range(2):
        value = rcube.lift().polcoef(i, "x")
        lifted = pari.Mod(value, cubic).lift()
        assert lifted.poldegree("y") <= 0
        coeffs.append(lifted.polcoef(0, "y"))
    rcube_base = coeffs[0]+omega*coeffs[1]
    assert rcube_base == rcube
    k = 3*(1-omega)/4
    b0 = (k-1)/k**3
    u6 = radicand**3/rcube_base**2
    b = b0*u6

    def encode(value):
        return [[str(pari.Mod(value.lift().polcoef(i, "x"),base).lift().polcoef(j, "z"))
                 for j in range(16)] for i in range(2)]

    cm = QuadraticField(-3, "b")
    zeta = (-1+cm.gen())/2
    slope_constant = 3*(1-zeta)/4
    curve0 = EllipticCurve(cm, [0, (slope_constant-1)/slope_constant**3])
    p0 = curve0(1/slope_constant, 1/slope_constant)
    assert 2*p0 == curve0(zeta*p0[0], p0[1]) and 7*p0 == curve0.zero()
    assert 3*p0 == curve0(zeta**2*p0[0], -p0[1])
    sigma_u = -omega
    assert sigma_u**2 == omega**2 and sigma_u**3 == -1 and sigma_u**6 == 1

    local = {}
    for prime in cm.primes_above(7):
        residue = int(cm.residue_field(prime)(zeta))
        order = int(curve0.a6().valuation(prime))
        differential = int((2-zeta).valuation(prime))
        dual = int((2-zeta**2).valuation(prime))
        assert differential+dual == 1 and (order, differential) == ((1,1) if residue==2 else (0,0))
        local[str(residue)] = {"constant_model_B_valuation": order, "phi_differential_over_D": 48*differential,
                               "dual_differential_over_D": 48*dual}
    ordinary_orders = [int(EllipticCurve(GF(7), [0, c]).cardinality()) for c in range(1,7)]
    assert all((8-n)%7 != 0 for n in ordinary_orders)
    return {"input_sha256": {name: sha256(body).hexdigest() for name, body in zip(inputs, sources)},
            "model": "y^2=x^3+B over L[w]/(w^2+w+1), base power basis ascending",
            "B_components": encode(b), "kernel_order": 7, "sigma_on_kernel": 3,
            "residue_omega_at_7": local, "ordinary_orders_at_7": ordinary_orders,
            "balanced_point_search": point_search(base, cubic, radicand, sqrt94, curve)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = canonical_json(curve_certificate())
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Mirror CM isogeny certificate differs from replay")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
