"""Lower bounds via played edges and conditional membership, without P pruning."""

from collections import defaultdict

from features import a, b, index, legal, states
from sat import most, solve


def prove(mode, k, w):
    names = set()
    clauses = []

    def var(s):
        names.add(s)
        return s

    def clause(*args):
        clauses.append("(or " + " ".join(args) + ")")

    def no(lit):
        return "(not " + lit + ")"

    def used(s):
        return var(f"u{index[s]}")

    for root in (a, b):
        clause(used(root))
    rows = defaultdict(set)
    signals = {}
    for s in states:
        if len(s) % 2 or not legal[s]:
            continue
        n = len(legal[s])
        key = n if mode == "size" else -1 if n == 2 else index[s]
        if key not in signals:
            signals[key] = [var(f"c{len(signals)}_{j}") for j in range(k)]
            clause(*signals[key])
        for x in legal[s]:
            answers = []
            for y in legal[s | {x}]:
                tag = var(f"r{index[s]}_{x}_{y}")
                answers.append(tag)
                clause(no(tag), used(s | {x, y}))
                for j, c in enumerate(signals[key]):
                    allow = var(f"m{j}_{x}_{y}")
                    rows[j, x].add(allow)
                    clause(no(tag), no(c), allow)
            clause(no(used(s)), *answers)
    # More than one symbol for a context only adds obligations. Pick one.
    if mode == "pair":
        clause(signals[-1][0])
    else:
        for i, key in enumerate(sorted(signals)):
            for j in range(1, k):
                clause(
                    no(signals[key][j]),
                    *(signals[old][j - 1] for old in sorted(signals)[:i]),
                )
    for (j, x), row in rows.items():
        extra, counter = most(w, sorted(row), f"n{j}_{x}")
        names.update(extra)
        clauses.extend(counter)
    refuted = solve(names, clauses) is None
    print(mode, k, w, "unsat" if refuted else "sat", flush=True)
    assert refuted


if __name__ == "__main__":
    for spec in [("size", 2, 3), ("size", 5, 2), ("pair", 3, 2)]:
        prove(*spec)
