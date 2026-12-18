"""Relax reply order. Bound the number of distinct usable replies per row."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

from replay import a, b, index, legal, states


def solve(width, depth, roots, want=False, tournament=False):
    clauses = []
    symbols = set()
    groups = {}

    def var(v):
        symbols.add(v)
        return v

    def visit(s):
        return var("v" + str(index[s]))

    for s in roots:
        clauses.append("(assert " + visit(s) + ")")
    for s in states:
        if len(s) % 2:
            continue
        for x in legal[s]:
            k = len(s) if depth == "depth" else int(len(s) == depth)
            group = groups.setdefault((k, x), set())
            options = []
            for y in legal[s | {x}]:
                slot = var(f"b{k}_{x}_{y}")
                group.add(slot)
                wins = []
                if tournament:
                    for z in legal[s | {x}]:
                        if z == y:
                            continue
                        other = var(f"b{k}_{x}_{z}")
                        edge = var(f"e{k}_{x}_{min(y, z)}_{max(y, z)}")
                        before = edge if y < z else f"(not {edge})"
                        wins.append(f"(or (not {other}) {before})")
                options.append(f"(and {slot} {visit(s | {x, y})} {' '.join(wins)})")
            clauses.append(
                "(assert (or (not " + visit(s) + ") " + " ".join(options) + "))"
            )
    for group in groups.values():
        if len(group) > width:
            clauses.append(
                f"(assert ((_ at-most {width}) " + " ".join(sorted(group)) + "))"
            )
    data = "\n".join(
        ["(set-logic QF_FD)"]
        + [f"(declare-const {v} Bool)" for v in sorted(symbols)]
        + clauses
        + ["(check-sat)"]
    )
    if want:
        data += (
            "\n(get-value ("
            + " ".join(sorted(v for v in symbols if v.startswith("b")))
            + "))"
        )
    result = subprocess.run(
        [os.environ.get("Z3", "z3"), "-in"],
        text=True,
        input=data,
        capture_output=True,
        check=True,
    )

    verdict = result.stdout.splitlines()[0]
    assert verdict == ("sat" if want else "unsat")
    if want:
        table = {}
        for k, x, y in re.findall(r"\(b(\d+)_(\d+)_(\d+) true\)", result.stdout):
            table.setdefault((int(k), int(x)), []).append(int(y))
        return [[k, x, sorted(ys)] for (k, x), ys in sorted(table.items())]


if __name__ == "__main__":
    if sys.argv[1:] not in (["--write"], ["--check"]):
        raise SystemExit("use --write or --check")
    for root in (a, b):
        solve(3, 0, [root])
        solve(2, "depth", [root])
    solve(5, 0, [a, b], tournament=True)
    solve(4, "depth", [a, b], tournament=True)
    solve(4, 0, [a, b])
    solve(3, "depth", [a, b])
    for k in [8, 10, 12]:
        solve(3, k, [b])
        solve(4, k, [a, b])
    data = {
        "static": solve(5, 0, [a, b], True),
        "depth": solve(4, "depth", [a, b], True),
    }
    out = Path(__file__).with_name("sets.json")
    content = json.dumps(data, sort_keys=True) + "\n"
    if sys.argv[1] == "--write":
        out.write_text(content)
    else:
        assert content == out.read_text()
    print("12 set and 2 tournament lower bounds, 2 shared upper bounds")
