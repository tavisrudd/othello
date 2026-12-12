"""Replay the bounded C1453 phasor fixtures with Python 3.10+."""
import argparse
from fractions import Fraction
from itertools import product
import json
from math import comb, factorial, isqrt, prod
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def prime_above(order):
    candidate = max(2, order + 1)
    while any(candidate % d == 0 for d in range(2, isqrt(candidate) + 1)):
        candidate += 1
    return candidate


def convolution(left, right, order, modulus):
    return [
        sum(left[j] * right[k - j] for j in
            range(max(0, k + 1 - len(right)), min(k + 1, len(left)))) % modulus
        for k in range(order + 1)
    ]


def modular(weights, loss, modulus):
    order = len(loss) - 1
    total = sum(weights)
    facts = [factorial(k) for k in range(order + 1)]
    units = [0] + [pow(k, -1, modulus) for k in range(1, order + 1)]
    base = [pow(f * f, -1, modulus) for f in facts]

    # k I_0[k] = [z^k] I_0(z) z (log I_0)'(z).
    log_base = [0]
    for k in range(1, order + 1):
        cross = sum(j * log_base[j] * base[k - j] for j in range(1, k))
        log_base.append((base[k] - units[k] * cross) % modulus)

    # Q = product (1 - b_i^2 z), then powers = -z Q'/Q.
    q = [1]
    for weight in weights:
        q = convolution(q, [1, -weight**2], order, modulus)
    powers = [0]
    for k in range(1, order + 1):
        cross = sum(q[j] * powers[k - j] for j in range(1, k))
        powers.append((-k * q[k] - cross) % modulus)

    log_f = [c * s % modulus for c, s in zip(log_base, powers)]
    f = [1]
    for k in range(1, order + 1):
        f.append(units[k] * sum(j * log_f[j] * f[k - j]
                                for j in range(1, k + 1)) % modulus)
    upstream = [
        coefficient * pow(total, 2 * (order - m), modulus) * facts[m]**2
        for m, coefficient in enumerate(loss)
    ]
    reverse = convolution(upstream[::-1], f, order, modulus)
    adjoint = [k * log_base[k] * reverse[order - k] % modulus
               for k in range(1, order + 1)]
    gradient = []
    for weight in weights:
        value = 0
        for coefficient in reversed(adjoint):
            value = (value * weight**2 + coefficient) % modulus
        gradient.append(2 * weight * value % modulus)
    return [f[m] * facts[m]**2 % modulus for m in range(order + 1)], gradient


def compositions(total, slots):
    if slots == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, slots - 1):
            yield (first, *tail)


def oracle(weights, direction, order):
    """Enumerate monomials at b + t*d modulo t^2 over the integers."""
    moments, derivatives = [], []
    for m in range(order + 1):
        value = derivative = 0
        for composition in compositions(m, len(weights)):
            multiplier = factorial(m) // prod(factorial(k) for k in composition)
            constant, linear = multiplier**2, 0
            for weight, delta, k in zip(weights, direction, composition):
                exponent = 2 * k
                term = weight**exponent
                slope = exponent * weight**(exponent - 1) * delta if exponent else 0
                constant, linear = constant * term, linear * term + constant * slope
            value += constant
            derivative += linear
        moments.append(value)
        derivatives.append(derivative)
    return moments, derivatives


def centered(residue, modulus):
    return residue if 2 * residue <= modulus else residue - modulus


def check_case(weights, loss, denominator):
    total, order = sum(weights), len(loss) - 1
    forward_bound = total**(2 * order)
    gradient_bound = (total**(2 * order - 1)
                      * sum(2 * m * abs(loss[m]) for m in range(1, order + 1))
                      if order else 0)
    p = prime_above(order)
    exponent, modulus = 1, p
    while modulus <= max(forward_bound, 2 * gradient_bound):
        exponent, modulus = exponent + 1, modulus * p
    residues, gradient_residues = modular(weights, loss, modulus)
    gradient = [centered(r, modulus) for r in gradient_residues]
    require(all(0 <= a <= total**(2 * m) for m, a in enumerate(residues)), "forward bound")
    require(all(abs(g) <= gradient_bound for g in gradient), "gradient bound")

    scale = [coefficient * total**(2 * (order - m)) for m, coefficient in enumerate(loss)]
    n = len(weights)
    directions = [tuple(int(i == j) for i in range(n)) for j in range(n)]
    directions.append(tuple((-1)**i * (i + 2) for i in range(n)))
    for direction in directions:
        exact, derivative = oracle(weights, direction, order)
        require(residues == exact, "multinomial moment")
        require(sum(g * d for g, d in zip(gradient, direction))
                == sum(a * b for a, b in zip(scale, derivative)), "directional derivative")

    value = sum(a * s for a, s in zip(residues, scale))
    require(sum(w * g for w, g in zip(weights, gradient))
            == sum(2 * m * a * s for m, (a, s) in enumerate(zip(residues, scale))),
            "weighted Euler identity")
    return dict(B=total, M=order, prime=p, exponent=exponent, modulus=modulus,
                gradient_bound=gradient_bound, directions=len(directions),
                moments=residues, gradient=gradient, scaled_loss=value,
                normalized_loss=str(Fraction(value, denominator * forward_bound)))


def certificate():
    fixtures = [
        ("constant", (2, 3), (-9,), 7),
        ("unit-total", (1,), (2, -1, 0, -3, 1), 5),
        ("zero-and-repeated", (0, 2, 2), (4, -3, 1, 0, -2), 3),
        ("mixed-sign-gradient", (1, 3), (0, -2, 1), 2),
        ("p-divides-B", (1, 2), (3, 0, -2), 5),
        ("zero-loss", (2, 1, 4), (0, 0, 0, 0), 1),
        ("large-signed-loss", (2, 5, 1), (0, 10**12, -10**12, 7), 11),
        ("denominator", (1, 10), (1, -1, 2, 0, -3, 1), 7),
    ]
    results = {}
    for name, weights, loss, denominator in fixtures:
        results[name] = dict(b=weights, l=loss, L=denominator,
                             **check_case(weights, loss, denominator))

    # Exhaust the ordered two-slot box, omitting the undefined B = 0 case.
    for b in product(range(4), repeat=2):
        if sum(b):
            for order in range(5):
                check_case(b, tuple((-1)**m * (m + 1) for m in range(order + 1)), 3)

    require(min(results["mixed-sign-gradient"]["gradient"]) < 0
            < max(results["mixed-sign-gradient"]["gradient"]), "both gradient signs")

    output = results["denominator"]["moments"]
    reduced = [Fraction(a, 11**(2 * m)) for m, a in enumerate(output)]
    for m, fraction in enumerate(reduced):
        require(output[m] % 11 == comb(2 * m, m) % 11 != 0, "denominator residue")
        require(fraction.denominator == 11**(2 * m), "no cancellation")

    # 27 exceeds B^(2M)=16 but cannot distinguish the signed gradient 32.
    expect_moments, derivatives = oracle((2,), (1,), 2)
    small = []
    for modulus in (9, 27):
        moments, gradient = modular((2,), (0, 0, 1), modulus)
        lift = centered(gradient[0], modulus)
        require(moments == [a % modulus for a in expect_moments], "small forward residue")
        require(gradient[0] == derivatives[2] % modulus and lift != derivatives[2],
                "small signed modulus")
        require((moments == expect_moments) == (modulus == 27), "small forward recovery")
        small.append(dict(modulus=modulus, moments=moments, centered_gradient=lift))

    try:
        modular((2,), (0, 0, 1), 8)
    except ValueError:
        require(pow(1, -1, 8) == 1, "constant divisor sanity")
    else:
        raise ValueError("degree-2 divisor should be a nonunit modulo 8")

    return dict(schema=1, fixtures=results, box_cases=75, box_directions=225,
                reduced_denominators=[x.denominator for x in reduced],
                denominator_bits=sum(x.denominator.bit_length() for x in reduced),
                recovery_failures=dict(b=[2], l=[0, 0, 1], exact_moments=expect_moments,
                                       exact_gradient=derivatives[2], small=small,
                                       nonunit=dict(divisor=2, modulus=8)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    encoded = (json.dumps(certificate(), sort_keys=True, separators=(",", ":")) + "\n").encode()
    if args.check:
        require(encoded == Path(__file__).with_name("certificate.json").read_bytes(),
                "certificate bytes differ")
        print("C1453 phasor certificate verified")
    else:
        print(encoded.decode(), end="")
