"""Dyadic residue kernels in the saturated basis."""

import json
from flint import fq_default_ctx, fq_default_poly_ctx, fmpz_mod_poly_ctx
from saturate import Mat, P, good_poly, two

phi = P([1] * 29, 4)
z = P([0, 1], 4)


def rows(x, halves):
    for _ in range(14):
        x = (x**4 - 2 * x) % phi
    start = x
    a = x**0
    m, f = [], []
    for _ in range(14):
        delta = x - (x**4 - 2 * x) % phi
        g, u, _ = P([int(t) % 2 for t in delta], 2).xgcd(P([1] * 29, 2))
        assert g == 1
        u = P([int(t) for t in u], 4)
        u = u * (2 - delta * u) % phi
        assert u * delta % phi == 1
        m.append(a * (u - 3 * x * x) % phi)
        f.append(x * u % phi)
        a = a * (6 * x * x * delta - 1) % phi
        x = (x**4 - 2 * x) % phi
    assert x == start and a == -(x**0)
    odd, even = [], []
    for i in range(14):
        b = c = 0 * z
        for j in range(14):
            t = pow(2, (19 * i + j) % 28, 29)
            w = (-5 * j) % 28
            b += (z**t - z ** (29 - t)) * m[w % 14] * ((-1) ** (w // 14))
            c += (z**t + z ** (29 - t) - 2) * f[w % 14]
        odd.append([int((b % phi)[j]) for j in range(28)])
        even.append([int((c % phi)[j]) % 2 for j in range(28)])
    full = odd[:11]
    for v in halves:
        r = [sum(a * b for a, b in zip(col, v, strict=True)) % 4 for col in zip(*odd)]
        assert all(t % 2 == 0 for t in r)
        full.append([t // 2 for t in r])
    local = [v for v in kernel(Mat([[t % 2 for t in row] for row in full], 2))]
    if local:
        extra = []
        for mask in local:
            assert mask < 2048 and mask.bit_count() % 2 == 0
            vals = [
                sum(t for j, t in enumerate(col) if mask >> j & 1) % 4
                for col in zip(*odd)
            ]
            assert all(t % 2 == 0 for t in vals)
            extra.append([t // 2 for t in vals])
        assert Mat([[t % 2 for t in row] for row in full + extra], 2).rank() == 14
    return [
        Mat([[t % 2 for t in row] for row in block], 2) for block in (even, odd, full)
    ]


def kernel(B):
    K, n = B.transpose().nullspace()
    return [sum(int(K[i, j]) << i for i in range(14)) for j in range(n)]


def main():
    k = fq_default_ctx(modulus=fmpz_mod_poly_ctx(2)([1] * 29))
    r = fq_default_poly_ctx(k)
    halves = two()["kernel"]
    result = {}
    for g, e in good_poly().factor()[1]:
        assert e == 1 and g.degree() == 28
        x = r([int(t) for t in g]).roots()[0][0]
        result[sum(int(t) << i for i, t in enumerate(g))] = [
            kernel(B) for B in rows(P([int(t) for t in x.polynomial()], 4), halves)
        ]
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
