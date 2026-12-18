"""Jointly synthesize count colours and answer sets or ordered rows."""

import json
import re
import sys
from pathlib import Path

from replay import native

from features import a, b, index, legal, states
from sat import most, solve

P = native()


def signature(s):
    return tuple(sorted(len(legal[s | {x}]) for x in legal[s]))


keys = {
    code: i
    for i, code in enumerate(
        sorted({signature(s) for s in P if len(s) % 2 == 0 and legal[s]})
    )
}


def test(colors, w=2, ordered=False, mode="size"):
    decl = set()

    def v(name):
        decl.add(name)
        return name

    constraints = []

    def active(s):
        return v(f"p{index[s]}")

    def signal(s):
        if mode == "size":
            return len(legal[s])
        if mode == "degrees":
            return keys[signature(s)]
        if mode == "pair" and len(legal[s]) == 2:
            return -2
        if mode == "parity":
            return len(legal[s]) % 2
        return index[s]

    def require(expr):
        constraints.append(expr)

    def limit(bound, xs, tag):
        extra, counter = most(bound, xs, tag)
        decl.update(extra)
        constraints.extend(counter)

    require(active(a))
    require(active(b))
    domain = sorted({signal(s) for s in P if len(s) % 2 == 0 and legal[s]})
    for i, n in enumerate(domain):
        labels = [v(f"c{n}_{j}") for j in range(colors)]
        require(f"(or {' '.join(labels)})")
        limit(1, labels, f"k{i}")
        for j in range(1, colors):
            earlier = [f"c{t}_{j - 1}" for t in domain[:i]]
            require(f"(or (not c{n}_{j}) " + " ".join(earlier) + ")")
    for x in sorted(set(legal[a] + legal[b])):
        for c in range(colors):
            for i in range(w if ordered else 1):
                ys = [
                    v(f"m{c}_{x}_{i}_{y}")
                    for y in sorted(
                        set(legal[a | {x}] if x in legal[a] else [])
                        | set(legal[b | {x}] if x in legal[b] else [])
                    )
                ]
                limit(1 if ordered else w, ys, f"n{c}_{x}_{i}")
    for s in states:
        if len(s) % 2 or s not in P:
            continue
        for x in legal[s]:
            for c in range(colors):
                answers = []
                previous = []
                for i in range(w if ordered else 1):
                    row = []
                    for y in legal[s | {x}]:
                        entry = v(f"m{c}_{x}_{i}_{y}")
                        row.append(entry)
                        if s | {x, y} in P:
                            answers.append(
                                f"(and {entry} {active(s | {x, y})} {' '.join(previous)})"
                            )
                    if row:
                        previous.append(f"(not (or {' '.join(row)}))")
                require(
                    f"(or (not {active(s)}) (not c{signal(s)}_{c}) "
                    + " ".join(answers)
                    + ")"
                )
    model = solve(decl, constraints)
    print(mode, colors, w, ordered, "unsat" if model is None else "sat", flush=True)
    return model


def witness(mode, k, w):
    model = test(k, w, True, mode)
    assert model is not None
    out = " ".join(sorted(model))
    color = {int(i): int(c) for i, c in re.findall(r"\bc(\d+)_(\d+)\b", out)}
    slots = {}
    for c, x, i, y in re.findall(r"\bm(\d+)_(\d+)_(\d+)_(\d+)\b", out):
        slots.setdefault((int(c), int(x)), {})[int(i)] = int(y)
    signs = {}
    chosen = {}
    seen = set()

    def play(s):
        if s in seen or not legal[s]:
            return
        seen.add(s)
        key = {
            "degrees": signature(s),
            "board": tuple(sorted(s)),
            "size": len(legal[s]),
            "parity": len(legal[s]) % 2,
        }[mode]
        i = {
            "degrees": keys[signature(s)],
            "board": index[s],
            "size": len(legal[s]),
            "parity": len(legal[s]) % 2,
        }[mode]
        c = color[i]
        signs[key] = c
        for x in legal[s]:
            row = c, x
            slot, y = next(
                (slot, y)
                for slot, y in sorted(slots[row].items())
                if y in legal[s | {x}]
            )
            chosen.setdefault(row, {})[slot] = y
            play(s | {x, y})

    play(a)
    play(b)
    return {
        "mode": mode,
        "colors": k,
        "width": w,
        "signs": sorted(signs.items()),
        "rows": [
            [c, x, [y for _, y in sorted(d.items())]]
            for (c, x), d in sorted(chosen.items())
        ],
    }


if __name__ == "__main__":
    if sys.argv[1:] not in (["--check"], ["--write"]):
        raise SystemExit("use --check or --write")
    for mode, n, w in [("pair", 3, 2), ("size", 5, 2), ("size", 2, 3)]:
        assert test(n, w, False, mode) is None
    results = [
        witness(*args)
        for args in [
            ("parity", 2, 4),
            ("size", 3, 3),
            ("size", 6, 2),
            ("degrees", 2, 3),
            ("degrees", 4, 2),
            ("board", 3, 2),
        ]
    ]
    path = Path(__file__).with_name("policies.json")
    data = json.dumps(results, sort_keys=True) + "\n"
    if sys.argv[1] == "--write":
        path.write_text(data)
    else:
        assert path.read_text() == data
