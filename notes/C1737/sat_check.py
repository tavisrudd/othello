"""Check the bad prime ranks via division polynomials and cyclic gcds."""

from functools import cache

from flint import nmod_mat as Mat
from flint import nmod_poly as P

from saturate import eleven, two


def verify():
    x = P([0, 1], 4)

    @cache
    def p(k):
        # psi with 2V+1 removed for even k. Its square equals 1 modulo 4.
        if k <= 2:
            return x**0 if k else 0 * x
        if k == 3:
            return 3 * x**4 + 3 * x
        if k == 4:
            return 2 * x**6 + 2 * x**3 - 1
        j = k // 2
        if k % 2:
            return p(j + 2) * p(j) ** 3 - p(j - 1) * p(j + 1) ** 3
        return p(j) * (p(j + 2) * p(j - 1) ** 2 - p(j - 2) * p(j + 1) ** 2)

    def red(a, q):
        return P([int(c) % q for c in a], q)

    h = p(29)
    h2 = red(h, 2)
    assert h.degree() == 420 and h[420] == 1 and h2.gcd(h2.derivative()) == 1

    def inv(a):
        g, z, _ = red(a, 2).xgcd(h2)
        assert g == 1
        z = red(z, 4)
        z = z * (2 - a * z) % h
        assert z * a % h == 1
        return z

    @cache
    def X(j):
        return (x - p(j + 1) * p(j - 1) * inv(p(j) ** 2 % h)) % h

    odds = []
    evens = []
    for i in range(14):
        j = pow(2, 11 * i, 29)
        a = X(j)
        z = inv(a - X(2 * j % 29))
        m = p(2 * j) * inv(p(j) ** 4 % h) * (z - 3 * a * a) % h
        odds.append([int(m[j]) for j in range(420)])
        f = a * z % h
        evens.append([int(f[j]) % 2 for j in range(420)])
    B = Mat([[v % 2 for v in row] for row in odds], 2)
    assert B.rank() == 11 and Mat(evens, 2).rank() == 14
    ker = two()["kernel"]
    assert Mat(ker, 2).rank() == 3 and (Mat(ker, 2) * B).rank() == 0
    half = (Mat(ker, 4) * Mat(odds, 4)).tolist()
    assert (
        Mat(B.tolist() + [[int(v) // 2 for v in row] for row in half], 2).rank() == 14
    )
    u = P([0, 1], 11)
    D = P([1, 1, 1, 1, 1, 1, 1, 10, 10, 1, 1, 1, 1, 10], 11)
    H = P([1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0], 11)
    assert D.gcd(u**14 + 1) == H.gcd(u**14 - 1) == 1 and all(eleven())


if __name__ == "__main__":
    verify()
    print("Checked both leading maps and the divided rows")


def search_check(F, scratch=None):
    import json
    from math import prod
    from pathlib import Path

    from light_check import check_selection, earlier
    from sat_join import batches
    from simultaneous import crt, digest, fmpz, islice, primes, strip
    from simultaneous_check import reference

    data = json.loads(Path("sat.json").read_text())
    assert two() == data["two"] and eleven() == data["eleven"]
    light = json.loads(Path("light.json").read_text())
    prior = earlier(F) * prod(n for vals in batches(scratch) for n in vals[::2])
    assert len(data["groups"]) == 2
    for scale, group in enumerate(data["groups"], 1):
        check_selection([light[0], group], scale, data["two"]["kernel"])
        rows = [r["lift"] for r in group]
        vals = (
            list(
                map(
                    fmpz,
                    json.loads(
                        (scratch / "satnew").read_text().splitlines()[scale - 1]
                    ),
                )
            )
            if scratch
            else crt(rows, True)
        )
        for p in islice(primes(), 606, 609):
            assert reference(p, rows, True) == [int(x % p) for x in vals]
        ns = [abs(n) for n in vals[::2]]
        total = prod(ns)
        for n, d, r in zip(ns, vals[1::2], group, strict=True):
            assert all(x % (2 * scale) == 0 for x in r["lift"][14:])
            assert any(x % 2 for x in r["lift"][11:14])
            assert (
                r["two"] >= 840 + 560 * (scale - 1)
                and n % (2 ** (r["two"] + 1)) == 2 ** r["two"]
            )
            assert (
                n % 13 == 0 and n % 169 and n % 71**14 == 0 and n % 71**15 and n % 971
            )
            assert n % 29**47 == 0 and n % 29**48 and d % 13
            assert digest(n) == r["norm"] and digest(d) == r["derivative"]
            w = strip(n, (total // n) * n.gcd(prior) * d * 2 * 11 * 13 * 29 * 71 * 971)
            assert w.root(29) ** 29 != w and digest(w) == r["private"]
            assert w.bit_length() == r["private_bits"] and n.bit_length() == r["bits"]
        prior *= total
    print("Checked both saturated searches")


if __name__ == "__main__":
    import sys
    from pathlib import Path

    from detector import read

    if len(sys.argv) > 1:
        search_check(
            read(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv) > 2 else None
        )
