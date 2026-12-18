"""Independent check of the second 29-adic leading-pair certificate."""

import json
import sys
from itertools import islice
from math import prod
from pathlib import Path

from detector import read
from pair2_join import CONFIGS, all_prior, even, even4, odd, odd3, prepare29
from saturate import two
from short_join import dot
from simultaneous import accepts, crt, digest, primes, strip
from simultaneous_check import reference


def check_selection(group, scale, kernel=None):
    _, bases, cases = prepare29(scale, kernel)
    assert len(group) == len(bases) == 28
    for row, basis, case in zip(group, bases, cases, strict=True):
        if kernel is None:
            best = min(
                (
                    sum(pair[m >> i & 1] for i, pair in enumerate(case["costs"])),
                    m,
                )
                for m in range(16384)
                if all(accepts(r, m) for r in case["rules"])
            )
        else:
            best = min(
                (
                    sum(pair[m >> i & 1] for i, pair in enumerate(case["costs"])),
                    m,
                )
                for j in range(11, 14)
                for m in range(16384)
                if all(
                    accepts(r, m)
                    for r in case["rules"]
                    + [
                        {
                            "modulus": 2,
                            "offset": 0,
                            "equal": False,
                            "weights": [b[j] % 2 for b in basis],
                        }
                    ]
                )
            )
        assert (row["cost"], row["mask"]) == best
        lift = [
            sum(y for i, y in enumerate(col) if best[1] >> i & 1)
            for col in zip(*basis)
        ]
        assert lift == row["lift"]


def verify(F):
    ker = two()["kernel"]
    data = json.loads(Path("pair2.json").read_text())
    prior = all_prior(F)
    for name, scale, use_sat in CONFIGS:
        group = data[name]
        k = ker if use_sat else None
        check_selection(group, scale, k)
        rows = [r["lift"] for r in group]
        vals = crt(rows, True)
        for p in islice(primes(), 606, 609):
            assert reference(p, rows, True) == [int(x % p) for x in vals]
        ns = [abs(n) for n in vals[::2]]
        assert len(ns) == len(set(ns)) == 28
        total = prod(ns)
        for n, d, r in zip(ns, vals[1::2], group, strict=True):
            b = r["lift"]
            assert not dot(b, odd) % 29 and not dot(b, even) % 29
            assert dot(b, odd3) % 29 == r["odd3"] and r["odd3"]
            assert dot(b, even4) % 29 == r["even4"] and r["even4"]
            if use_sat:
                assert all(x % (2 * scale) == 0 for x in b[14:])
                assert any(x % 2 for x in b[11:14])
            else:
                assert all(x % scale == 0 for x in b[14:])
            assert (
                r["two"] >= (840 if use_sat else 0) + 560 * (scale - 1)
                and n % (2 ** (r["two"] + 1)) == 2 ** r["two"]
            )
            assert (
                n % 13 == 0
                and n % 169
                and n % 71**14 == 0
                and n % 71**15
                and n % 971
                and d % 13
            )
            assert n % 29**113 == 0 and n % 29**114
            assert digest(n) == r["norm"] and digest(d) == r["derivative"]
            w = strip(
                n,
                (total // n) * n.gcd(prior) * d * 2 * 11 * 13 * 29 * 71 * 971,
            )
            assert w.root(29) ** 29 != w and digest(w) == r["private"]
            assert w.bit_length() == r["private_bits"] and n.bit_length() == r["bits"]
        prior *= total
    print("Checked all four second-pair batches independently")


if __name__ == "__main__":
    verify(read(sys.argv[1]))
