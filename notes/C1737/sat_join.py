"""Saturated coefficient search. Norms and labels use numerator coordinates."""

import json
import sys
from math import prod
from pathlib import Path

from detector import read
from saturate import eleven, two
from short_join import choose, dot, even
from simultaneous import certificate, crt, digest, fmpz


def batches(scratch):
    files = ["result169", "lightnum", "shortnum", "dyadicnum"]
    tables = [json.loads(Path("simultaneous.json").read_text())] + json.loads(
        Path("light.json").read_text()
    )
    for i, table in enumerate(tables):
        vals = (
            list(map(fmpz, json.loads((scratch / files[i]).read_text())))
            if scratch
            else crt([r["lift"] for r in table], i > 0)
        )
        for r, n in zip(table, vals[::2], strict=True):
            assert digest(abs(n)) == r["norm"]
        yield vals


def build(tool, F, scratch=None):
    ker = two()
    assert ker["even"] == ker["lifted"] == 14 and ker["odd"] == 11 and all(eleven())
    prior = abs(prod(n for vals in batches(scratch) for n in vals[::2]))
    groups = []
    for scale in (1, 2):
        ans, rows = choose(tool, scale, ker["kernel"])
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
        group = json.loads(certificate(rows, ans, vals, F, prior, lattice=True))
        for row, n in zip(group, vals[::2], strict=True):
            row["even"] = dot(row["lift"], even) % 29
            row["two"] = (int(n) & -int(n)).bit_length() - 1
            assert row["even"] and row["two"] >= 840 + (scale - 1) * 560
        groups.append(group)
        prior *= abs(prod(vals[::2]))
    return (
        json.dumps(
            {"two": ker, "eleven": eleven(), "groups": groups},
            sort_keys=True,
            separators=(",", ":"),
        )
        + "\n"
    )


if __name__ == "__main__":
    output = build(sys.argv[1], read(sys.argv[2]))
    if sys.argv[3:] == ["--check"]:
        assert output == Path("sat.json").read_text()
        print("Verified saturation and both search batches")
    else:
        print(output, end="")
