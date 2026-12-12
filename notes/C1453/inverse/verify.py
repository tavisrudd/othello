"""Exact small inverse checks. Polynomial coefficients are in descending order."""

import argparse
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
import json
from math import comb, factorial, lcm, prod
from pathlib import Path


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, length - 1):
            yield (first, *rest)


def multinomial(parts):
    return factorial(sum(parts)) // prod(map(factorial, parts))


def gaussian(k):
    assert k >= 0 and k % 2 == 0
    return prod(range(1, k, 2))


def radial(n, j):
    return prod(range(n - 1, n - 1 + 6 * j, 2))


def phasor_moments(weights):
    return [
        sum(multinomial(parts) ** 2 * prod(w ** (2 * k) for w, k in zip(weights, parts))
            for parts in compositions(j, len(weights)))
        for j in range(len(weights) + 1)
    ]


def sphere_moments(weights):
    n = len(weights)

    @cache
    def wick(powers):
        if not any(powers):
            return Q(1)
        rest = list(powers)
        i = next(i for i, power in enumerate(rest) if power)
        rest[i] -= 1
        result = Q(0)
        for j, multiplicity in enumerate(rest):
            if multiplicity:
                covariance = (1 / weights[i] if i == j else 0) - 1
                rest[j] -= 1
                result += multiplicity * covariance * wick(tuple(rest))
                rest[j] += 1
        return result

    return [
        sum(multinomial(parts) * prod(w ** k for w, k in zip(weights, parts))
            * wick(tuple(3 * k for k in parts))
            for parts in compositions(2 * j, n)) / radial(n, j)
        for j in range(n)
    ]


def series_log(unit):
    assert unit[0] == 1
    result = [Q(0)]
    for j in range(1, len(unit)):
        correction = sum((k * result[k] * unit[j - k] for k in range(1, j)), Q(0))
        result.append(unit[j] - correction / j)
    return result


def integer(value):
    q = Q(value)
    assert q.denominator == 1, q
    return q.numerator


def newton(sums):
    elementary = [1]
    for j in range(1, len(sums) + 1):
        numerator = sum((-1) ** (k - 1) * elementary[j - k] * sums[k - 1]
                        for k in range(1, j + 1))
        elementary.append(integer(Q(numerator, j)))
    return elementary


def monic(elementary):
    return [(-1) ** j * value for j, value in enumerate(elementary)]


def direct_product(roots):
    polynomial = [1]
    for root in roots:
        polynomial = [a - root * b for a, b in zip([*polynomial, 0], [0, *polynomial])]
    return polynomial


def phasor_inverse(moments, total):
    n = len(moments) - 1
    scaled = [integer(value * total ** (2 * j)) for j, value in enumerate(moments)]
    base_log = series_log([Q(1, factorial(j) ** 2) for j in range(n + 1)])
    data_log = series_log([Q(value, factorial(j) ** 2) for j, value in enumerate(scaled)])
    assert all((-1) ** (j - 1) * base_log[j] > 0 for j in range(1, n + 1))
    sums = [integer(data_log[j] / base_log[j]) for j in range(1, n + 1)]
    return sums, monic(newton(sums)), scaled


def phasor_bad_prime(scaled, total):
    order, prime = 4, 11
    factorial_square = factorial(order) ** 2
    coefficient = series_log([Q(1, factorial(j) ** 2) for j in range(order + 1)])[order]
    factor = integer(-factorial_square * coefficient)
    assert factor == 33
    bound = factor * total ** (2 * order)
    modulus = prime
    while modulus <= bound:
        modulus *= prime
    unit = [value * pow(factorial(j) ** 2, -1, modulus) % modulus
            for j, value in enumerate(scaled)]
    logarithm = [0]
    for j in range(1, order + 1):
        correction = sum(k * logarithm[k] * unit[j - k] for k in range(1, j))
        logarithm.append((unit[j] - correction * pow(j, -1, modulus)) % modulus)
    lifted = -factorial_square * logarithm[-1] % modulus
    assert 0 < lifted <= bound and lifted % prime == factor % prime == 0
    quotient = integer(Q(lifted, factor))
    assert quotient % prime != 0
    return dict(prime=prime, order=order, factor=factor, bound=bound, modulus=modulus,
                lifted_negated_log=lifted, quotient=quotient)


def h_entry(n, m, j):
    k = m - j
    return comb(2 * m, 2 * j) * sum(
        comb(2 * k, ell) * 3 ** ell * gaussian(6 * k - 2 * ell)
        * prod(n - 1 + 6 * j + 2 * v for v in range(ell))
        for ell in range(2 * k + 1)
    )


def convolution(left, right):
    return [sum(left[k] * right[j - k] for k in range(j + 1))
            for j in range(len(left))]


def factorial_basis(shifts):
    """Columns of the truncated conversion, each padded through degree M."""
    size = len(shifts) + 1
    columns = [[Q(1), *([Q(0)] * (size - 1))]]
    for shift in shifts:
        divisor_inverse = [(-shift) ** j for j in range(size)]
        columns.append([Q(0), *convolution(columns[-1], divisor_inverse)[:-1]])
    return columns


def reverse_factorial_transform(scaled, scale):
    n = len(scaled)
    factors = [216 ** j * factorial(2 * j) for j in range(n)]
    d = factorial_basis([Q(scale * (2 * i + n - 2), 4) for i in range(1, n)])
    e = factorial_basis([-scale * i for i in range(1, n)])
    # Expand the universal Gaussian column directly in t, with t² = Lz/216.
    alpha = Q(n - 1, 2)
    universal = [
        Q(scale, 216) ** j * sum(
            prod(alpha + v for v in range(ell)) * 6 ** ell
            * Q(gaussian(6 * j - 2 * ell), factorial(ell) * factorial(2 * j - ell))
            for ell in range(2 * j + 1)
        )
        for j in range(n)
    ]
    converted_universal = [sum(universal[k] * d[k][j] for k in range(j + 1))
                           for j in range(n)]
    converted_sphere = [sum(Q(scaled[k], factors[k]) * e[k][j] for k in range(j + 1))
                        for j in range(n)]
    target = convolution(converted_sphere, converted_universal)
    raw_series = []
    for j in range(n):
        raw_series.append(target[j] - sum(raw_series[k] * d[k][j] for k in range(j)))
    return [integer(value * factor) for value, factor in zip(raw_series, factors)]


def cumulants(moments, modulus=None):
    """Even cumulants, with odd moments and odd cumulants zero."""
    assert moments[0] == 1
    result = [0]
    for j in range(1, len(moments)):
        value = moments[j] - sum(comb(2 * j - 1, 2 * k - 1) * result[k] * moments[j - k]
                                 for k in range(1, j))
        result.append(value if modulus is None else value % modulus)
    return result


def sphere_inverse(moments, scale):
    n = len(moments)
    scaled = [integer(scale ** j * radial(n, j) * value) for j, value in enumerate(moments)]
    raw = [sum(scale ** (m - j) * h_entry(n, m, j) * scaled[j] for j in range(m + 1))
           for m in range(n)]
    assert raw == reverse_factorial_transform(scaled, scale)
    base = cumulants([gaussian(6 * j) for j in range(n)])
    combined = cumulants(raw)
    assert all(value > 0 for value in base[1:])
    sums = [integer(Q(value, factor)) for value, factor in zip(combined[1:], base[1:])]
    elementary = newton(sums)
    elementary.append(scale * elementary[-1])
    return sums, monic(elementary), scaled, raw, base


def lift_bad_prime(raw, base, total, scale, prime, order):
    assert prime > 2 * order and all(prime % d for d in range(2, prime))
    factor = base[order]
    assert factor % prime == 0
    try:
        pow(factor, -1, prime)
    except ValueError:
        pass
    else:
        raise AssertionError("expected nonunit cumulant factor")
    # κ_(2j) = base[j] * sum x_i^j, with 0 < x_i <= L B.
    bound = factor * len(raw) * (scale * total) ** order
    modulus = prime
    while modulus <= bound:
        modulus *= prime
    residue_only = cumulants([m % prime for m in raw], prime)[order]
    assert residue_only == 0
    lifted = cumulants([m % modulus for m in raw], modulus)[order]
    assert 0 < lifted <= bound and lifted == cumulants(raw)[order]
    quotient = integer(Q(lifted, factor))
    assert quotient % prime != 0
    return dict(prime=prime, order=order, factor=factor, residue=residue_only,
                bound=bound, modulus=modulus, lifted_cumulant=lifted, quotient=quotient)


CASES = {
    "unit": (1,),
    "equal": (2, 2, 2),
    "repeated": (3, 3, 6, 9),
    "accidental": (1, 2, 3, 5),
    "nearly_equal": (9999, 10000, 10001),
}


def certificate():
    rows = {}
    for name, numerators in CASES.items():
        n = len(numerators)
        total = sum(numerators)
        weights = [Q(b, total) for b in numerators]
        assert sum(weights) == 1
        sums, coefficients, scaled = phasor_inverse(phasor_moments(weights), total)
        assert sums == [sum(b ** (2 * j) for b in numerators) for j in range(1, n + 1)]
        assert coefficients == direct_product([b * b for b in numerators])
        assert [Q(c, total ** (2 * j)) for j, c in enumerate(coefficients)] == direct_product(
            [w * w for w in weights])
        row = dict(b=numerators, B=total, phasor_scaled_moments=scaled, squared_b=coefficients)
        rows[name] = row
        if name == "accidental":
            row["phasor_bad_prime"] = phasor_bad_prime(scaled, total)
            assert row["phasor_bad_prime"]["quotient"] == sums[-1]
        if n < 3:
            continue

        scale = lcm(*(w.numerator for w in weights))
        x = [integer(scale / w) for w in weights]
        sums, coefficients, scaled, raw, base = sphere_inverse(sphere_moments(weights), scale)
        assert sums == [sum(t ** j for t in x) for j in range(1, n)]
        assert coefficients == direct_product(x)
        if scale != 1:
            assert coefficients[-1] != -coefficients[-2]  # Unscaled closure would fail.
        weight_polynomial = [Q(c * scale ** j, coefficients[-1])
                             for j, c in enumerate(reversed(coefficients))]
        assert weight_polynomial == direct_product(weights)

        raw_oracle = [
            sum(multinomial(tuple(2 * k for k in parts))
                * prod(gaussian(6 * k) * t ** k for k, t in zip(parts, x))
                for parts in compositions(j, n))
            for j in range(n)
        ]
        assert raw == raw_oracle
        row.update(L=scale, sphere_scaled_moments=scaled, raw_even_moments=raw,
                   reciprocal_scaled=coefficients, weights=list(map(str, weight_polynomial)))
        if name == "accidental":
            assert len(set(numerators)) == n and sum(numerators[:2]) == numerators[2]
            row["sphere_bad_prime"] = lift_bad_prime(raw, base, total, scale, 13, 3)
            assert row["sphere_bad_prime"]["quotient"] == sums[2]

        # Cross-check coefficients by subset products independently of Newton.
        assert coefficients == [(-1) ** j * sum(map(prod, combinations(x, j)))
                                for j in range(n + 1)]
    return dict(schema=1, rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare against the tracked certificate")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    payload = json.dumps(certificate(), sort_keys=True, separators=(",", ":")) + "\n"
    if args.check:
        path = Path(__file__).with_name("certificate.json")
        if path.read_bytes() != payload.encode("ascii"):
            raise SystemExit("certificate differs from exact replay")
        print("Exact inverse certificate verified")
    else:
        print(payload, end="")


if __name__ == "__main__":
    main()
