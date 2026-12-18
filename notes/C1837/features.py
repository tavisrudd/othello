"""Shared state input and standalone bitset check of the saved strategies."""

import json
import sys
from itertools import combinations
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "C1835"))
sys.path.insert(0, str(here.parent / "C1836"))
from replay import a, b, index, legal, states

__all__ = ["a", "b", "index", "legal", "states"]


def verify():
    from scout import lines
    from transfer import A, B, good, moves, step

    assert set(A) == a and set(B) == b
    for s in states:
        assert list(moves(tuple(sorted(s)))) == legal[s]
    for z, y, c in [(114, 333, 304), (212, 476, 509)]:
        assert good(B)[z] == (y,)
        s = step(B, z, y)
        assert len(moves(s)) == 4 and 171 in moves(s)
        for x in moves(s):
            assert set(moves(step(s, x))) == (set(moves(s)) - {c} if x == c else {c})
    assert good(A)[153] == (389,)
    assert {124, 129, 389} <= set(moves(step(A, 153)))
    for x, y, z in combinations((153, 389, 124, 129), 3):
        assert not lines[x][y] >> z & 1
    cases = json.loads((here / "policies.json").read_text())
    assert [(t["mode"], t["colors"], t["width"]) for t in cases] == [
        ("parity", 2, 4),
        ("size", 3, 3),
        ("size", 6, 2),
        ("degrees", 2, 3),
        ("degrees", 4, 2),
        ("board", 3, 2),
    ]
    for case in cases:
        mode = case["mode"]
        signals = {tuple(k) if isinstance(k, list) else k: c for k, c in case["signs"]}
        rows = {(c, x): ys for c, x, ys in case["rows"]}
        assert len(signals) == len(case["signs"]) and len(rows) == len(case["rows"])
        assert set(signals.values()) == set(range(case["colors"]))
        assert max(map(len, rows.values())) == case["width"]
        reached = set()
        contexts = set()
        used = set()
        todo = [A, B]
        while todo:
            s = todo.pop()
            if s in reached:
                continue
            reached.add(s)
            m = moves(s)
            if not m:
                continue
            n = len(m)
            feature = {
                "parity": n % 2,
                "size": n,
                "degrees": tuple(sorted(len(moves(step(s, x))) for x in m)),
                "board": s,
            }[mode]
            contexts.add(feature)
            c = signals[feature]
            for x in m:
                y = next(r for r in rows[c, x] if r in moves(step(s, x)))
                used.add((c, x, y))
                todo.append(step(s, x, y))
        assert contexts == signals.keys()
        assert len(used) == sum(map(len, rows.values()))
        print(
            mode,
            case["colors"],
            case["width"],
            len(signals),
            len(rows),
            len(used),
            len(reached),
        )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    verify()
