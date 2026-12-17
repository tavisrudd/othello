"""Check the three arithmetic families without the native optimizer."""

import json
import sys
from math import prod
from pathlib import Path

from flint import fmpz, nmod_mat

from detector import Z, read
from short_join import dot, even, odd, prepare
from simultaneous import (
    compile_rows,
    crt,
    digest,
    islice,
    primes,
    solve_ref,
    strip,
    systems,
)
from simultaneous_check import reference


def check_selection(data, scale, kernel=None):
    axis, vs = compile_rows(True)
    q, bases, _ = prepare(scale, kernel)
    targets = [mat for _, mat in systems(71, True, True)]
    assert len(targets) == 56
    seen = set()
    for v, base, r, s in zip(vs, bases, *data, strict=True):
        c, m = solve_ref(axis, v)
        assert (c, m) == (r["cost"], r["mask"])
        assert [x - 71 * ((m >> i) & 1) for i, x in enumerate(v)] == r["lift"]

        # Verify both choices lie in the same target kernel directly.
        def vector(b):
            return nmod_mat([[x % 71] for x in b], 71)

        first = r["lift"] + [1] + [0] * 13
        (hit,) = [i for i, t in enumerate(targets) if (t * vector(first)).rank() == 0]
        seen.add(hit)
        assert all(
            (targets[hit] * vector(b)).rank() == 0 and dot(b, q[0]) % 13 == 0
            for b in base
        )
        assert nmod_mat([[x % 29 for x in b] for b in base], 29).rank() == 14
        # Exhaust all masks that could tie or beat the certified cost.
        costs = [sum(x * x for x in b) for b in base]
        for mask in range(1 << 14):
            idx = [i for i in range(14) if mask >> i & 1]
            price = sum(costs[i] for i in idx)
            if (price, mask) > (s["cost"], s["mask"]):
                continue
            b = [sum(base[i][j] for i in idx) for j in range(28)]
            feasible = (
                (kernel is None or any(x % 2 for x in b[11:14]))
                and dot(b, odd) % 29
                and dot(b, even) % 29
                and dot(b, q[-1]) % 169
                and all(dot(b, row) % 13 for row in q[1:-1])
            )
            assert bool(feasible) == (mask == s["mask"])
            if feasible:
                assert price == s["cost"] and b == s["lift"]
        assert sum(costs[i] for i in range(14) if s["mask"] >> i & 1) == s["cost"]
        assert s["mask"] < 1 << 14
        assert s["even"] == dot(s["lift"], even) % 29
        for a, b in [(r, first), (s, s["lift"])]:
            assert dot(b, odd) % 29 == a["lead"] != 0
            assert dot(q[0], b) % 13 == 0 and dot(q[-1], b) % 169
            assert all(dot(b, row) % 13 for row in q[1:-1])
    assert len(seen) == 28


def earlier(F):
    old = fmpz(1)
    for a, b, check, *_ in json.loads(Path("paths.json").read_text())["rows"]:
        t = sum(x * fmpz(a) ** (840 - i) * fmpz(b) ** i for i, x in enumerate(F) if x)
        assert digest(t) == check
        old *= t
    for g, _, check, *_ in json.loads(Path("detector.json").read_text()):
        h = Z(g)
        t = h.resultant(F % h)
        assert digest(t) == check
        old *= t
    return old


if __name__ == "__main__":
    data = json.loads(Path("light.json").read_text())
    assert len(data) == 3
    for scale in (1, 2):
        check_selection([data[0], data[scale]], scale)
    prior = earlier(read(sys.argv[1]))
    for i, table in enumerate(
        [json.loads(Path("simultaneous.json").read_text())] + data
    ):
        rows = [r["lift"] for r in table]
        vals = (
            list(map(fmpz, json.loads(Path(sys.argv[2 + i]).read_text())))
            if len(sys.argv) == 6
            else crt(rows, i > 0)
        )
        for p in islice(primes(), 606, 609):
            assert reference(p, rows, i > 0) == [int(x % p) for x in vals]
        ns = [abs(n) for n in vals[::2]]
        total = prod(ns)
        for n, d, r in zip(ns, vals[1::2], table, strict=True):
            if i >= 2:
                assert n % (2 ** (r["two"] + 1)) == 2 ** r["two"]
                assert all(x % (i - 1) == 0 for x in r["lift"][14:])
            assert digest(n) == r["norm"] and digest(d) == r["derivative"]
            assert n % 13 == 0 and n % 169 and n % 71**14 == 0 and n % 71**15
            assert n % 29**47 == 0 and n % 29**48 and n % 971
            w = strip(n, (total // n) * n.gcd(prior) * d * 2 * 11 * 13 * 29 * 71 * 971)
            assert w.root(29) ** 29 != w and digest(w) == r["private"]
            assert w.bit_length() == r["private_bits"] and n.bit_length() == r["bits"]
        prior *= total
    print(
        "Verified selections, shared support, independent modular checks and obstruction witnesses"
    )
