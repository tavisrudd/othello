"""Local compiler for simultaneous detector and shared-prime constraints."""

import json
import sys
from concurrent.futures import ProcessPoolExecutor
from itertools import islice
from pathlib import Path

from flint import (
    fmpz,
    fmpz_mod_poly_ctx,
    fq_default_ctx,
    fq_default_poly_ctx,
    nmod_mat,
)
from flint import fmpz_poly as Z
from flint import nmod_poly as P

from even import psi
from mixed import bound, merge, primes
from paths import digest, shared
from tri import strip


def traces(x, y, z, ratio=False):
    a, b = x, y
    pts = {1: (x, y)}
    for i in range(2, 29):
        s = (3 * x * x - 2 * x - 77) / (2 * y) if i == 2 else (b - y) / (a - x)
        a = s * s + 1 - a - x
        b = s * (x - a) - y
        pts[i] = a, b
    assert pts[28] == (x, -y)
    slopes = []
    cubes = []
    values = []
    for d in range(1, 29):
        j = pow(d, -5, 29)
        a, b = pts[j]
        c, e = pts[2 * j % 29]
        slopes.append((b - e) / (a - c))
        cubes.append((a - c) ** 3)
        values.append((a - 19) / (a - c) if ratio else cubes[-1])

    def apply(u, values, shift):
        return sum(
            ((z ** (u * d % 29) - shift) * v for d, v in enumerate(values, 1)), x - x
        )

    return (
        [apply(pow(2, 19 * i, 29), slopes, 0) for i in range(14)],
        [apply(pow(2, 19 * i, 29), cubes, 1) for i in range(14)],
        [apply(pow(2, 19 * i, 29), values, 1) for i in range(14)],
    )


def systems(q, ratio=False, full=False):
    m = min((a for a, b in P([1] * 29, q).factor()[1]), key=str)
    k = fq_default_ctx(modulus=fmpz_mod_poly_ctx(q)([int(c) for c in m]))
    z = k.gen()
    ring = fq_default_poly_ctx(k)
    fs = P([int(c) % q for c in psi(29)], q).factor()[1]
    seen = set()
    for f in sorted(
        (a for a, b in fs if a.degree() == (14 if q == 71 else 7)), key=str
    ):
        x = ring([int(c) for c in f]).roots()[0][0] + 19
        y = (x**3 - x * x - 77 * x + 289).sqrt()
        d, e, alt = traces(x, y, z, ratio)
        for j in range(28):
            ds = (d + [-a for a in d]) * 3
            row = ds[j : j + 14] + [e[j % 14]]
            if q == 13:
                if row[0] + 3 * row[-1] != 0 or row[-1] == 0:
                    continue
                rat = [a / row[-1] for a in row]
                assert all(r**13 == r for r in rat)
                axis = []
                for s in range(28):
                    rr = [
                        v / row[-1]
                        for v in ds[j + s : j + s + 14]
                        + (alt + alt)[(j + s) % 14 : (j + s) % 14 + (14 if full else 1)]
                    ]
                    assert all(v**13 == v for v in rr)
                    axis.append([int(v.to_list()[0]) for v in rr])
                from lift13 import lift

                prec = lift(m, x, y, z, j, ratio, full)
                assert [v % 13 for v in prec] == axis[0]
                axis.append(prec)
                yield axis
                return
            u = -row[0] / row[-1]
            key = min(tuple(map(int, (u ** (71**i)).to_list())) for i in range(14))
            if key in seen:
                continue
            seen.add(key)
            row[14:] = (alt + alt)[j % 14 : j % 14 + (14 if full else 1)]
            mat = nmod_mat([[int(c) for c in a.to_list()] for a in row], q).transpose()
            yield key, mat
        if len(seen) == 56:
            return


def compile_rows(ratio=False):
    q = next(systems(13, ratio))
    targets = {}
    for key, mat in systems(71, ratio):
        a = nmod_mat([r[:-1] for r in mat.tolist()], 71)
        rhs = nmod_mat([[-int(r[-1])] for r in mat.tolist()], 71)
        targets[key] = tuple(int(v) for v in a.solve(rhs).entries())
    assert len(targets) == 56 and len(set(targets.values())) == 56
    vs = set(targets.values())
    assert all(tuple(-x % 71 for x in v) in vs for v in vs)
    reps = sorted(v for v in vs if v < tuple(-x % 71 for x in v))
    return q, reps


def point_table(q, root, ratio=False, full=False):
    x = P([0, 1], q)
    f = x**3 - x * x - 77 * x + 289
    h = P([int(c % q) for c in psi(29)], q)(x - 19) * pow(29, -1, q)
    assert h.degree() == 420 and h.gcd(h.derivative()) == 1

    def inv(t):
        g, z, _ = t.xgcd(h)
        assert g == 1
        return z % h

    # Doubling the point 14 times reaches its negative.
    a, b = x, x**0
    m = {}
    e = {}
    for k in range(14):
        slope = ((3 * a * a - 2 * a - 77) * inv(2 * f * b % h)) % h
        c = (f * slope * slope + 1 - 2 * a) % h
        d = (slope * (a - c) - b) % h
        j = pow(2, k, 29)
        m[j] = ((b - d) * inv(a - c)) % h
        m[29 - j] = -m[j]
        e[j] = e[29 - j] = ((a - 19) * inv(a - c) if ratio else (a - c) ** 3) % h
        a, b = c, d
    assert a == x and b == -(x**0)
    odd = [
        sum(
            (
                m[pow(u, -5, 29)]
                * (
                    pow(root, u * pow(2, 19 * i, 29), q)
                    - pow(root, (29 - u) * pow(2, 19 * i, 29), q)
                )
                for u in range(1, 15)
            ),
            0 * x,
        )
        for i in range(14)
    ]
    even = [
        sum(
            (
                e[pow(u, -5, 29)] * (pow(root, u * pow(2, 19 * i, 29), q) - 1)
                for u in range(1, 29)
            ),
            0 * x,
        )
        for i in range(14 if full else 1)
    ]
    return h, f, odd, even


def modular(args):
    q, rows, ratio = args
    z = next(r for i in range(2, q) if (r := pow(i, (q - 1) // 29, q)) != 1)
    h, f, odd, even = point_table(q, z, ratio, len(rows[0]) == 28)
    out = []
    for row in rows:
        y = sum((a * b for a, b in zip(odd, row[:14], strict=True)), 0 * f)
        e2 = (
            sum((a * b for a, b in zip(even, row[14:] or [1], strict=True)), 0 * f) ** 2
            % h
        )
        g = (e2 - f * y**2) % h
        n = int(h.resultant(g))
        v, r, _ = g.xgcd(h)
        assert v == 1
        d = int((2 * e2 * r * h.derivative() % h)[419])
        out.extend([n, n * d % q])
    return out


def crt(rows, ratio=False):
    bound()
    assert all(
        len(r) == len(rows[0])
        and len(r) in ((14, 28) if ratio else (14,))
        and max(map(abs, r)) <= 71
        for r in rows
    )
    qs = list(islice(primes(), 606))
    with ProcessPoolExecutor(max_workers=8) as pool:
        vals = list(pool.map(modular, ((q, rows, ratio) for q in qs), chunksize=2))
    layer = [(fmpz(q), list(map(fmpz, v))) for q, v in zip(qs, vals, strict=True)]
    last, check = layer.pop()
    while len(layer) > 1:
        layer = [merge(layer[i], layer[i + 1]) for i in range(0, len(layer) - 1, 2)] + (
            layer[-1:] if len(layer) % 2 else []
        )
    m, v = layer[0]
    assert m > 2 ** (43 * 840 + 11)
    v = [x if 2 * x < m else x - m for x in v]
    assert [x % last for x in v] == check
    assert all(abs(x) < 2 ** (43 * 840 + 10) for x in v)
    return v


def model(axis, v):
    def rule(row, p, equal):
        return {
            "modulus": p,
            "offset": (row[-1] + sum(x * y for x, y in zip(row[:-1], v, strict=True)))
            % p,
            "weights": [(-71 * x) % p for x in row[:-1]],
            "equal": equal,
        }

    loc = [pow(2, 19 * i, 29) for i in range(14)] + [0]
    return {
        "costs": [[x * x, (x - 71) ** 2] for x in v],
        "rules": [rule(axis[0], 13, True), rule(loc, 29, False)]
        + [rule(row, 13, False) for row in axis[1:-1]]
        + [rule(axis[-1], 169, False)],
    }


def accepts(rule, m):
    return (
        (rule["offset"] + sum(a for i, a in enumerate(rule["weights"]) if m >> i & 1))
        % rule["modulus"]
        == 0
    ) == rule["equal"]


def solve_ref(axis, v):
    data = model(axis, v)
    return min(
        (sum(pair[m >> i & 1] for i, pair in enumerate(data["costs"])), m)
        for m in range(16384)
        if all(accepts(r, m) for r in data["rules"])
    )


def certificate(vs, solutions, vals, F, extra=1, *, lattice=False):
    from detector import old

    ns = [abs(n) for n in vals[::2]]
    assert len(ns) == len(set(ns)) == 28
    old_norms = old(F) * extra
    for g, l, check, *_ in json.loads(Path("detector.json").read_text()):
        h = Z(g)
        n = h.resultant(F % h)
        assert digest(n) == check
        old_norms *= abs(n)
    out = []
    for v, (answer, used), n, d, common in zip(
        vs, solutions, ns, vals[1::2], shared(ns), strict=True
    ):
        c, m = answer
        b = v if lattice else [x - 71 * ((m >> i) & 1) for i, x in enumerate(v)]
        lead = sum(x * pow(2, 19 * i, 29) for i, x in enumerate(b[:14])) % 29
        assert lead and (lattice or c == sum(x * x for x in b))
        assert n % 13 == 0 and n % 169 and d % 13 and n % 71**14 == 0 and n % 71**15
        assert n % 29**47 == 0 and n % 29**48 and n % 971
        bad = 2 * 11 * 13 * 29 * 71 * 971 * common * d * old_norms.gcd(n)
        w = strip(n, bad)
        assert w.root(29) ** 29 != w
        out.append(
            {
                "lift": b,
                "lead": lead,
                "cost": c,
                "mask": m,
                "active": used,
                "norm": digest(n),
                "derivative": digest(d),
                "bits": n.bit_length(),
                "private": digest(w),
                "private_bits": w.bit_length(),
            }
        )
    return json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n"


def solve(tool, axis, vs):
    import subprocess

    data = [model(axis, v) for v in vs]
    output = json.loads(
        subprocess.check_output([tool, "residue-join"], input=json.dumps(data).encode())
    )
    for case, (answer, used) in zip(data, output, strict=True):
        assert answer is not None and used < (1 << len(case["rules"]))
        assert all(accepts(r, answer[1]) for r in case["rules"])
    return output


if __name__ == "__main__":
    from detector import read

    axis, vs = compile_rows()
    if len(sys.argv) == 1:
        print(json.dumps([model(axis, v) for v in vs]))
    else:
        answers = solve(sys.argv[1], axis, vs)
        rows = [
            [x - 71 * ((m >> i) & 1) for i, x in enumerate(v)]
            for v, ((c, m), _) in zip(vs, answers, strict=True)
        ]
        out = certificate(vs, answers, crt(rows), read(sys.argv[2]))
        if sys.argv[3:] == ["--check"]:
            assert out == Path("simultaneous.json").read_text()
            print("28 joins verified")
        else:
            print(out, end="")
