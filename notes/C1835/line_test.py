"""Look for a unique live reply on the marked line."""

import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

from scout import add, bits, lines, menu

base = [0, 24, 58, 77, 98, 237, 410, 333, 171, 423, 496, 199]
line = lines[131][255]
counts = Counter()
singles = {}


def extend(s, k, lo):
    if (k & line).bit_count() < 4:
        return
    counts[len(s)] += 1
    if len(s) == 11:
        if (k & ~line).bit_count() != 1:
            return
        w = next(bits(k & ~line))
        counts["single"] += 1
        singles[tuple(sorted(s))] = (
            w,
            (k & line).bit_count(),
            add(s, k, w).bit_count(),
        )
        if 3 <= add(s, k, w).bit_count() < (k & line).bit_count():
            yield sorted(s), w, list(bits(k & line))
        return
    for x in bits(k & ~line):
        if x > lo:
            yield from extend(s + [x], add(s, k, x), x)


def hits(r):
    for keep in combinations(base, r):
        s = list(keep)
        yield from extend(s, menu(s), -1)


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in (["--check"], ["--write"]):
        raise SystemExit("use --check or --write with assertions enabled")
    results = list(hits(6))
    assert not results
    data = {
        "visits": {str(k): v for k, v in counts.items()},
        "cases": [[s, *values] for s, values in sorted(singles.items())],
    }
    text = json.dumps(data, sort_keys=True) + "\n"
    out = Path(__file__).with_name("line.json")
    if sys.argv[1] == "--write":
        out.write_text(text)
    else:
        assert out.read_text() == text
    print(len(singles), "distinct one-off-line cases")
