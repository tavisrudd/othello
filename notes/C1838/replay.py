"""Replay rules with separate Python code, then certify winners with Ergodis."""

import runpy
import sys
from pathlib import Path

from game import bits, parents, start

CAP = Path.home() / "src/ergodis-private/analysis/projective-cap"
MODULE = Path.home() / ".cache/ergodis/target/ergodis/release"


def parse(text):
    return [(t.lstrip("-"), -1 if t[0] == "-" else 1) for t in text.split(",")]


def first(g, rule, replies):
    for name, sign in rule:
        low = min(sign * g.features(r)[name] for r in replies)
        replies = [r for r in replies if sign * g.features(r)[name] == low]
    return replies


def play(g, text):
    """Positions left by the rule mapped to its replies, or None if it loses."""
    rule, todo, seen = parse(text), [(0, g.full)], {}
    while todo:
        s = todo.pop()
        if s in seen:
            continue
        seen[s] = []
        for x in bits(s[1]):
            t = g.step(s, x)
            if not t[1]:
                return None
            replies = first(g, rule, [g.step(t, y) for y in bits(t[1])])
            seen[s].append(replies)
            todo.extend(replies)
    return seen


def controls():
    """Match the state, loss and obligation counts recorded by the kernel."""
    states, lost, rows = set(), set(), []
    for g in parents():
        todo, seen, duties, contested, hard = [(0, g.full)], set(), 0, 0, 0
        while todo:
            s = todo.pop()
            if s in seen:
                continue
            seen.add(s)
            name = frozenset(g.arc) | {g.cells[i] for i in bits(s[0])}
            states.add(name)
            p = g.loses(s)
            if p:
                lost.add(name)
            for x in bits(s[1]):
                t = g.step(s, x)
                todo.append(t)
                if p:
                    rs = [g.step(t, y) for y in bits(t[1])]
                    won = [r for r in rs if g.loses(r)]
                    assert won
                    duties += 1
                    if len(won) < len(rs):
                        contested += 1
                        hard += all(g.features(r)["unguarded"] for r in won)
        rows.append([len(seen), duties, contested, hard])
    assert (len(states), len(lost)) == (1903, 708)
    assert rows == [[799, 537, 47, 1], [1161, 839, 87, 0]]
    print("controls", rows)


def certify(strategy):
    """Ergodis derives that the mover loses at every position of the strategy."""
    sys.path.insert(0, str(CAP))
    native = runpy.run_path(str(CAP / "native.py"))
    solve = runpy.run_path(str(CAP / "game.py"))["solve_types"]
    provider = native["open_provider"](MODULE / "libergodis_datalog_module.so")
    ids, types = {}, []

    def kind(children):
        # Nodes with the same successor types have the same value.
        children = tuple(sorted(set(children)))
        if children not in ids:
            ids[children] = len(types)
            types.append(children)
        return ids[children]

    node = {}
    # Later positions have more cells played, so build from the end.
    for s in sorted(strategy, key=lambda s: -s[0].bit_count()):
        # One reply proves a challenge winning. Every tied reply is itself a
        # position of the strategy, so ties are certified separately.
        node[s] = kind(kind([node[rs[0]]]) for rs in strategy[s])
    win, digest = solve(provider, types)
    assert win.isdisjoint(node.values())
    ends = {s[0].bit_count() for s in strategy if not s[1]}
    return len(types), "ends after", sorted(ends), digest


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    controls()
    for q, text, size in (
        (11, "cells", 601),
        (11, "cells odd", None),
        (13, "even degrees,conflicts", 8195),
        (13, "isolated any,degree max,-pairs", 6207),
        (13, "isolated,unguarded", None),
        (13, "cells", None),
    ):
        strategy = play(start(q, [(0, 0), (1, 1)]), text)
        assert (strategy and len(strategy)) == size, (q, text)
        cert = certify(strategy) if strategy else ()
        print(q, text, size or "loses", *cert, flush=True)
