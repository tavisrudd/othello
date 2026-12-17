"""Leading evaluations of the 28 trace columns at 2 and 11."""

import json
from functools import cache

from flint import nmod_mat as Mat
from flint import nmod_poly as P


def eleven():
    def t(k, odd):
        j = min(k, 29 - k)
        if not odd:
            return int(j <= 9)
        return (1 if j <= 9 else -1) * (1 if k <= 14 else -1)

    return [
        int(
            Mat(
                [
                    [t(j * pow(2, 11 * i, 29) % 29, odd) % 11 for i in range(14)]
                    for j in range(1, 15)
                ],
                11,
            ).det()
        )
        for odd in (True, False)
    ]


def good_poly():
    x = P([0, 1], 2)

    @cache
    def psi(k):
        if k <= 4:
            return x**4 + x if k == 3 else x**0
        m = k // 2
        if k % 2:
            return psi(m + 2) * psi(m) ** 3 + psi(m - 1) * psi(m + 1) ** 3
        return psi(m) * (psi(m + 2) * psi(m - 1) ** 2 + psi(m - 2) * psi(m + 1) ** 2)

    h = psi(29)
    assert h.degree() == 420 and h.gcd(h.derivative()) == 1
    return h


def lift(h):
    # Lift roots in the unramified algebra by Frobenius iteration.
    H = P([int(x) for x in h], 4)
    t = P([0, 1], 4)
    x = t
    for _ in range(14):
        x = (x**4 - 2 * x) % H
    assert all((int(x[i]) - int(t[i])) % 2 == 0 for i in range(420))
    return H, x


def two():
    h = good_poly()
    H, x = lift(h)
    start = x
    a = x**0
    odds = []
    evens = []
    for i in range(14):
        delta = x - (x**4 - 2 * x) % H
        d = P([int(c) % 2 for c in delta], 2)
        g, z, _ = d.xgcd(h)
        assert g == 1
        z = P([int(c) for c in z], 4)
        z = z * (2 - delta * z) % H
        assert z * delta % H == 1
        m = a * (z - 3 * x * x) % H
        odds.append([int(m[j]) for j in range(420)])
        f = x * z % H
        evens.append([int(f[j]) % 2 for j in range(420)])
        a = a * (6 * x * x * delta - 1) % H
        x = (x**4 - 2 * x) % H
    assert x == start and a == -(x**0)
    # d -> d^(-5) converts the scalar action to multiplication by 2^11.
    cols = [
        [(-1) ** (11 * i // 14) * v % 4 for v in odds[(11 * i) % 14]] for i in range(14)
    ]
    B = Mat([[x % 2 for x in r] for r in cols], 2)
    K, n = B.transpose().nullspace()
    ker = [[int(K[i, j]) for i in range(14)] for j in range(n)]
    lifted = []
    for v in ker:
        assert sum(v) % 2 == 0
        y = [sum(a * b for a, b in zip(v, r, strict=True)) % 4 for r in zip(*cols)]
        assert all(i % 2 == 0 for i in y)
        lifted.append([i // 2 for i in y])
    return {
        "even": Mat(evens, 2).rank(),
        "odd": B.rank(),
        "kernel": ker,
        "lifted": Mat([[x % 2 for x in r] for r in cols] + lifted, 2).rank(),
    }


if __name__ == "__main__":
    print(json.dumps({"eleven": eleven(), "two": two()}))
