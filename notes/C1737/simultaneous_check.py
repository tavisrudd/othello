"""Independent enumeration, direct point additions and derivative check."""

from math import prod

from simultaneous import (
    P,
    Path,
    Z,
    compile_rows,
    digest,
    fmpz,
    islice,
    json,
    primes,
    psi,
    solve_ref,
    strip,
    sys,
)


def reference(q, rows, ratio=False):
    z = next(
        pow(i, (q - 1) // 29, q) for i in range(2, q) if pow(i, (q - 1) // 29, q) != 1
    )
    z = pow(z, 5, q)
    x = P([0, 1], q)
    f = x**3 - x * x - 77 * x + 289
    h = P([int(c % q) for c in psi(29)], q)(x - 19) * pow(29, -1, q)

    def inv(t):
        g, v, _ = t.xgcd(h)
        assert g == 1
        return v % h

    pts = {1: (x, x**0)}
    for k in range(2, 29):
        a, b = pts[k - 1]
        s = (
            (3 * x * x - 2 * x - 77) * inv(2 * f) if k == 2 else (b - 1) * inv(a - x)
        ) % h
        a = (s * s * f + 1 - a - x) % h
        pts[k] = (a, (s * (x - a) - 1) % h)
    assert pts[28] == (x, -(x**0))
    # Direct scalar action instead of changing the index of the root sum.
    d = [0 * x for _ in range(14)]
    es = [0 * x for _ in range(14 if len(rows[0]) == 28 else 1)]
    slopes = {}
    for i in range(1, 29):
        a, b = pts[i]
        c, v = pts[2 * i % 29]
        slopes[i] = (b - v) * inv(a - c) % h
    for u in range(1, 29):
        k = pow(u, -5, 29)
        for i in range(len(es)):
            j = k * 2**i % 29
            diff = pts[j][0] - pts[2 * j % 29][0]
            es[i] += (pow(z, u * 4**i, q) - 1) * (
                (pts[j][0] - 19) * inv(diff) if ratio else diff**3
            )
        for j in range(14):
            d[j] += pow(z, u * 4**j, q) * slopes[k * 2**j % 29]
    vals = []
    for b in rows:
        y = sum((t * a for t, a in zip(d, b[:14], strict=True)), 0 * x)
        e = sum((v * a for v, a in zip(es, b[14:] or [1], strict=True)), 0 * x) ** 2 % h
        g = (e - f * y * y) % h
        n = int(h.resultant(g))
        # Varying an odd multiplier instead of E, use Euler homogeneity.
        odd = -2 * f * y * y % h
        deriv = int((odd * inv(g) * h.derivative() % h)[419])
        vals.extend([n, n * (840 - deriv) % q])
    return vals


if __name__ == "__main__":
    data = json.loads(Path("simultaneous.json").read_text())
    axis, vs = compile_rows()
    assert len(data) == len(vs) == 28
    for v, r in zip(vs, data, strict=True):
        c, m = solve_ref(axis, v)
        assert (c, m) == (r["cost"], r["mask"])
        assert [x - 71 * ((m >> i) & 1) for i, x in enumerate(v)] == r["lift"]
    # The decimal CRT output is optional scratch, reconstructed when absent.
    rows = [r["lift"] for r in data]
    if len(sys.argv) == 3:
        vals = list(map(fmpz, json.loads(Path(sys.argv[2]).read_text())))
    else:
        from simultaneous import crt

        vals = crt(rows)
    for q in islice(primes(), 606, 609):
        assert reference(q, rows) == [int(x % q) for x in vals]
    ns = list(map(abs, vals[::2]))
    total = prod(ns)
    from detector import read

    F = read(sys.argv[1])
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
    for n, d, r in zip(ns, vals[1::2], data, strict=True):
        assert digest(n) == r["norm"] and digest(d) == r["derivative"]
        assert n % 13 == 0 and n % 169 and n % 71**14 == 0 and n % 71**15
        w = strip(n, (total // n) * n.gcd(old) * d * 2 * 11 * 13 * 29 * 71 * 971)
        assert w.root(29) ** 29 != w and digest(w) == r["private"]
    print(
        "Exhaustive optimality, 3 independent primes and private obstruction checks passed"
    )
