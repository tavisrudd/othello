"""Compare the ratio and its full orbit against all previously certified probes."""

import json
import sys
from math import prod
from pathlib import Path

from detector import read
from short_join import choose, dot, even
from simultaneous import certificate, compile_rows, crt, digest, solve


def baseline():
    data = json.loads(Path("simultaneous.json").read_text())
    vals = crt([r["lift"] for r in data])
    for n, r in zip(vals[::2], data, strict=True):
        assert digest(abs(n)) == r["norm"]
    return abs(prod(vals[::2]))


def build(tool, F):
    prior = baseline()
    a, vs = compile_rows(True)
    ans = solve(tool, a, vs)
    rows = [
        [x - 71 * ((m >> i) & 1) for i, x in enumerate(v)]
        for v, ((c, m), _) in zip(vs, ans, strict=True)
    ]
    vals = crt(rows, True)
    first = json.loads(certificate(vs, ans, vals, F, prior))
    prior *= abs(prod(vals[::2]))
    records = [first]
    for scale in (1, 2):
        answers, rows = choose(tool, scale)
        vals = crt(rows, True)
        batch = json.loads(certificate(rows, answers, vals, F, prior, lattice=True))
        for r, n in zip(batch, vals[::2], strict=True):
            r["even"] = dot(r["lift"], even) % 29
            r["two"] = (int(n) & -int(n)).bit_length() - 1
            assert r["even"] and (scale == 1 or r["two"] >= 560)
        records.append(batch)
        prior *= abs(prod(vals[::2]))
    return json.dumps(records, sort_keys=True, separators=(",", ":")) + "\n"


if __name__ == "__main__":
    out = build(sys.argv[1], read(sys.argv[2]))
    if sys.argv[3:] == ["--check"]:
        assert out == Path("light.json").read_text()
        print("Verified three 28-pair certificates")
    else:
        print(out, end="")
