"""Boolean obstruction replay on ALL states, with no winner oracle."""

import os
import subprocess
from itertools import combinations

from replay import a, b, index, legal, states


def solve(width, depth):
    clauses = []
    symbols = set()
    groups = {}

    def var(v):
        symbols.add(v)
        return v

    def clause(*xs):
        clauses.append("(assert (or " + " ".join(xs) + "))")

    def neg(x):
        return "(not " + x + ")"

    def visit(s):
        return var("v" + str(index[s]))

    for s in (a, b):
        clause(visit(s))
    for s in states:
        if len(s) % 2:
            continue
        for x in legal[s]:
            k = len(s) if depth else 0
            earlier = []
            options = []
            for i in range(width):
                group = groups.setdefault((k, x, i), set())
                row = []
                for y in legal[s | {x}]:
                    slot = var(f"b{k}_{x}_{i}_{y}")
                    row.append(slot)
                    group.add(slot)
                    witness = var(f"e{index[s]}_{x}_{i}_{y}")
                    options.append(witness)
                    clause(neg(witness), slot)
                    clause(neg(witness), visit(s | {x, y}))
                    for other in earlier:
                        clause(neg(witness), neg(other))
                earlier.extend(row)
            clause(neg(visit(s)), *options)
    for group in groups.values():
        for x, y in combinations(sorted(group), 2):
            clause(neg(x), neg(y))
    data = "\n".join(
        ["(set-logic QF_FD)"]
        + [f"(declare-const {v} Bool)" for v in sorted(symbols)]
        + clauses
        + ["(check-sat)"]
    )
    result = subprocess.run(
        [os.environ.get("Z3", "z3"), "-in"],
        text=True,
        input=data,
        capture_output=True,
        check=True,
    )
    assert result.stdout.strip() == "unsat"
    print(width, len(symbols), len(clauses), "unsat", flush=True)


if __name__ == "__main__":
    solve(5, False)
    solve(4, True)
