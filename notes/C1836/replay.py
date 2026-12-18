"""Check the whole residual game independently, with no synthesis imports."""

import json
import os
import subprocess
from collections import Counter
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("assertions required")
here = Path(__file__).resolve().parent
g = run_path(str(here.parent / "2026-08-30-c80-hall-helper.py"))["Game"](23)
a = frozenset((0, 24, 58, 77, 98, 237, 333, 410))
b = frozenset((0, 24, 58, 77, 237, 410, 423, 496))


def cells(s):
    return frozenset(divmod(x, 23) for x in s)


legal = {}


def expand(s, possible):
    if s in legal:
        return
    points = cells(s)
    legal[s] = sorted(x for x in possible if g.legal_point(points, divmod(x, 23)))
    for x in legal[s]:
        expand(s | {x}, legal[s])


for s in (a, b):
    assert all(g.legal_point(cells(s - {x}), divmod(x, 23)) for x in s)
    expand(s, range(529))
states = sorted(legal, key=lambda t: (len(t), sorted(t)))
index = {s: i for i, s in enumerate(states)}


def block(group, known):
    # p(2i) says previous player wins, p(2i+1) says next player wins.
    rules = []
    facts = []

    def atom(i):
        return {"relation": "p", "terms": [{"constant": i // 12}, {"constant": i % 12}]}

    def emit(i, *js):
        rules.append({"head": atom(i), "body": [atom(j) for j in js]})

    outside = {s | {x} for s in group for x in legal[s]} - set(group)
    index = {
        s: i for i, s in enumerate(group + sorted(outside, key=lambda t: sorted(t)))
    }
    size = 2 * len(index)
    for s, i in index.items():
        if s in outside:
            facts.append(
                {
                    "relation": "p",
                    "tuple": list(divmod(2 * i + int(s not in known), 12)),
                    "cost": 1,
                }
            )
            continue
        if not legal[s]:
            facts.append({"relation": "p", "tuple": list(divmod(2 * i, 12)), "cost": 1})
            continue
        children = [2 * index[s | {x}] for x in legal[s]]
        for j in children:
            emit(2 * i + 1, j)
        acc = children[0] + 1
        for j in children[1:]:
            emit(size, acc, j + 1)
            acc = size
            size += 1
        emit(2 * i, acc)
    assert size <= 144
    prog = {
        "schema": "finite-min-plus-rules.v1",
        "semiring": "boolean",
        "stability": 0,
        "domain": 12,
        "relations": [{"name": "p", "arity": 2, "input": False}],
        "facts": facts,
        "rules": rules,
        "symmetries": [],
    }
    exe = os.environ.get(
        "ERGODIS", str(Path.home() / "src/ergodis/target/release/ergodis")
    )
    result = subprocess.run(
        [exe, "rules-cert", "--support"],
        input=json.dumps(prog),
        text=True,
        stdout=subprocess.PIPE,
        check=True,
    )
    v = json.loads(result.stdout)["values"]
    assert all(v[2 * i] + v[2 * i + 1] == 1 for i in index.values())
    p = {s for s, i in index.items() if v[2 * i]}
    return p


def native():
    p = set()
    group = []
    cost = 0
    for s in reversed(states):
        cost += len(legal[s]) + 1
        if cost > 40:
            p.update(block(group, p))
            group = []
            cost = len(legal[s]) + 1
        group.append(s)
    if group:
        p.update(block(group, p))
    for s in states:
        assert (s in p) == all(s | {x} not in p for x in legal[s])
    return p


def policy(name, rows, p):
    roots = {"A": [a], "B": [b]}.get(name[0], [a, b])
    mode = name if len(roots) == 2 else name[1:]
    table = {(phase, x): ys for phase, x, ys in rows}
    assert len(table) == len(rows)
    assert max(map(len, table.values())) == (
        {"bit": 5, "static": 6}[mode]
        if len(roots) == 2
        else 4
        if mode == "static"
        else 3
    )
    seen = set()
    edges = {}
    used = set()
    drops = Counter()

    def visit(s):
        if s in seen:
            return
        seen.add(s)
        assert s in p
        phase = (
            ((len(s) - 8) // 2) % 2
            if mode == "bit"
            else len(s)
            if mode == "depth"
            else 0
        )
        for x in legal[s]:
            y = next(j for j in table[phase, x] if j in legal[s | {x}])
            edges[s, x] = y
            used.add((phase, x, y))
            t = s | {x, y}
            if g.omega(cells(s)):
                drops[g.omega(cells(s)) > g.omega(cells(t))] += 1
            visit(t)

    for root in roots:
        visit(root)
    assert sum(map(len, table.values())) == len(used)
    if len(roots) == 1:
        return
    for root in roots:
        for x, y in [(171, 389), (389, 171), (164, 476), (476, 164)]:
            assert edges[root, x] == y
    assert edges[a, 496] == 171 and edges[b, 98] == 333
    assert sum(map(len, table.values())) == len(used)
    if mode == "bit":
        for s, r, t in [(a, 423, 496), (b, 98, 333)]:
            u = s | {171, 389}
            for x, y in [
                (131, 199),
                (255, 199),
                (199, 131),
                (304, 476),
                (476, 304),
                (r, t),
                (t, r),
            ]:
                assert edges[u, x] == y
            assert u | {r, t} == a | b | {171, 389}
            assert legal[u | {r, t}] == [131, 199, 255, 304]
        assert edges[b | {98, 333}, 199] == 171
    assert not drops[False]
    print(
        mode,
        len(table),
        len(used),
        len(seen),
        len(edges),
        drops,
        Counter(len(s) for s in seen if not legal[s]),
    )


def verify_sets(mode, rows):
    table = {(k, x): set(ys) for k, x, ys in rows}
    assert max(map(len, table.values())) == {"static": 5, "depth": 4}[mode]
    won = set()
    for s in reversed(states):
        if len(s) % 2:
            continue
        k = len(s) if mode == "depth" else 0
        if all(
            any(
                s | {x, y} in won
                for y in table.get((k, x), set()).intersection(legal[s | {x}])
            )
            for x in legal[s]
        ):
            won.add(s)
    assert a in won and b in won
    # Forced precedence cycle inside each saved set policy.
    row = table[8 if mode == "depth" else 0, 164]
    for root, y in [(a, 389), (b, 131)]:
        available = row.intersection(legal[root | {164}])
        assert {131, 389} <= available
        assert {j for j in available if root | {164, j} in won} == {y}


def check():
    p = native()
    print("all states", len(states), "P", len(p))
    joint = {
        x: sorted(
            y
            for y in set(legal[a | {x}]) & set(legal[b | {x}])
            if a | {x, y} in p and b | {x, y} in p
        )
        for x in set(legal[a]) & set(legal[b])
    }
    assert max(map(len, states)) == 14
    assert len(joint) == 14
    assert {x: ys for x, ys in joint.items() if ys} == {
        164: [389, 476],
        171: [389, 476],
        389: [164, 171],
        476: [164, 171],
    }
    for root, x in [(a, 496), (b, 98)]:
        assert all(legal[root | {x, y}] for y in legal[root | {x}])
    ordered = json.loads((here / "policies.json").read_text())
    assert set(ordered) == {"Astatic", "Abit", "Bstatic", "Bdepth", "static", "bit"}
    for mode, rows in ordered.items():
        policy(mode, rows, p)
    unordered = json.loads((here / "sets.json").read_text())
    assert set(unordered) == {"depth", "static"}
    for mode, rows in unordered.items():
        verify_sets(mode, rows)


if __name__ == "__main__":
    check()
