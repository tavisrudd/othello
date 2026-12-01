"""Check C1308 cusp jets with short Tate abscissas and explicit degree-three quotients."""

import argparse
from functools import cache
import json
from pathlib import Path

from sage.all import GF, PolynomialRing

P, L = 349, 47
F = GF(P)
K = GF(P**46, "z", modulus=PolynomialRing(F, "u")([1] * 47))
Z = K.gen()


def abscissa(period, eta, exponent, root, precision):
    # Reduce the parameter modulo the actual target Tate period eta*h^period.
    turns, a = divmod(exponent, period)
    root /= eta**turns
    u = [K.zero() for _ in range(precision)]
    if a == 0:
        assert root != 1
        u[0] = root / (1 - root) ** 2
    for sign in (1, -1):
        for j in range(precision // period + 2):
            order = sign * a + j * period
            if order <= 0 or order >= precision:
                continue
            coefficient = root**sign * eta**j
            for m in range(1, (precision - 1) // order + 1):
                u[m * order] += m * coefficient**m
    # All the terms used below lie below the first midpoint-period correction.
    assert precision <= period
    return u


def seed_jets(width, left, right, precision, ramification=1, eta=None):
    eta = K.one() if eta is None else eta
    work = width // 2 + precision + 1
    assert work <= width

    @cache
    def line(which, shifted):
        samples = []
        for j in range(1, 24):
            a = 0 if which == "mu" else ramification * (width // L) * j
            root = Z ** (j if which == "mu" else which * j)
            if shifted:
                if width == L:
                    root = -root
                else:
                    a += ramification * (width // 2)
            u = abscissa(width, eta, a, root, work)
            # 3x^2+A = u/2+3u^2 for x=1/12+u up to this precision.
            w = [v / 2 for v in u]
            nz = [(i, z) for i, z in enumerate(u) if z]
            for i, v in nz:
                for h, b in nz:
                    if i + h < work:
                        w[i + h] += 3 * v * b
            samples.append((u, w))
        return samples

    result = []
    for a, b in ((0, 0), (0, 1), (1, 0), (1, 1)):
        total = [K.zero() for _ in range(precision)]
        for u, w in line(left, a):
            for v, _ in line(right, b):
                order = next(i for i in range(work) if u[i] != v[i])
                assert order + precision <= work and not any(w[:order])
                den = [
                    x - y
                    for x, y in zip(
                        u[order : order + precision],
                        v[order : order + precision],
                        strict=True,
                    )
                ]
                inv = 1 / den[0]
                quotient = []
                for n in range(precision):
                    c = (
                        w[order + n]
                        - sum(den[r] * quotient[n - r] for r in range(1, n + 1))
                    ) * inv
                    quotient.append(c)
                    total[n] += c - 2 * u[n] - v[n]
        total[0] -= K(23**2) / 4
        result.append(total)
    return result


def encode(block):
    return [
        [[int(x) for x in c.polynomial().padded_list(46)] for c in row] for row in block
    ]


def compute():
    cusps = [(w, l, r) for w in (47, 94) for l, r in [("mu", 0), (0, "mu"), (0, 1)]]
    primitive = F.multiplicative_generator() ** ((P - 1) // 3)
    assert primitive.multiplicative_order() == 3
    results = []
    for w, l, r in cusps:
        seed = seed_jets(w, l, r, 3)
        item = {"width": w, "left": l, "right": r, "seed": encode(seed)}
        if r == 1:
            # Write the source local parameter as h^3. Three quotients use
            # the identity map on Tate coordinates and periods eta*h^w.
            # The fourth, z -> z^3, has only powers of h^9 and a constant.
            branches = [seed_jets(w, l, r, 7, 3, K(primitive) ** i) for i in range(3)]
            for i in range(4):
                assert all(
                    sum(branch[i][m] for branch in branches) == 0 for m in (1, 2, 4, 5)
                )
            higher = [
                [sum(branch[i][3 * m] for branch in branches) / 3 for m in (1, 2)]
                for i in range(4)
            ]
            item["T3_coefficients_1_and_2"] = encode(higher)
        results.append(item)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw = (json.dumps(compute(), separators=(",", ":")) + "\n").encode()
    path = Path(__file__).with_suffix(".json")
    if args.check:
        assert raw == path.read_bytes()
    else:
        path.write_bytes(raw)


if __name__ == "__main__":
    main()
