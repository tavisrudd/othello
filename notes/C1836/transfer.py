import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from functools import cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "C1835"))
from scout import bits, menu

A = (0, 24, 58, 77, 98, 237, 333, 410)
B = (0, 24, 58, 77, 237, 410, 423, 496)


@cache
def moves(s):
    return tuple(bits(menu(s)))


def step(s, *xs):
    return tuple(sorted(s + xs))


@cache
def losing(s):
    return all(not losing(step(s, x)) for x in moves(s))


@cache
def good(s):
    return {
        x: tuple(y for y in moves(step(s, x)) if losing(step(s, x, y)))
        for x in moves(s)
    }


def phase(s, mode):
    if mode == "static":
        return 0
    if mode == "bit":
        return ((len(s) - 8) // 2) % 2
    assert mode == "depth"
    return len(s)


def build(width, mode, marked, roots):
    todo = [A, B]
    seen = set()
    clauses = ["(set-logic QF_LIA)"]
    variables = set()

    def condition(t):
        return "p" + "_".join(map(str, t))

    def combine(op, terms):
        return (
            "(" + op + " " + " ".join(terms) + ")"
            if terms
            else ("true" if op == "and" else "false")
        )

    while todo:
        s = todo.pop()
        if s in seen:
            continue
        seen.add(s)
        demands = []
        for x, ys in good(s).items():
            children = {y: step(s, x, y) for y in ys}
            todo.extend(children.values())
            label = f"r{phase(s, mode)}_{x}_"
            allowed = ys
            if marked and len(roots) == 2 and len(s) == 8:
                must = {171: 389, 389: 171, 164: 476, 476: 164, 98: 333, 496: 171}.get(
                    x
                )
                if must is not None:
                    allowed = [must]
            if marked and len(roots) == 2 and mode == "bit" and len(s) == 10:
                if s in (step(A, 171, 389), step(B, 171, 389)):
                    must = {
                        131: 199,
                        199: 131,
                        255: 199,
                        304: 476,
                        476: 304,
                        423: 496,
                        496: 423,
                        98: 333,
                        333: 98,
                    }.get(x)
                    if must is not None:
                        allowed = [must]
                if s == step(B, 98, 333) and x == 199:
                    allowed = [171]
            expr = "false"
            for i in reversed(range(width)):
                r = label + str(i)
                variables.add(r)
                available = combine("or", [f"(= {r} {y})" for y in moves(step(s, x))])
                ok = combine(
                    "or",
                    [f"(and (= {r} {y}) {condition(children[y])})" for y in allowed],
                )
                expr = f"(ite {available} {ok} {expr})"
            demands.append(expr)
        clauses.append(f"(assert (=> {condition(s)} {combine('and', demands)}))")
    decl = [f"(declare-const {condition(t)} Bool)" for t in sorted(seen)]
    decl += [f"(declare-const {r} Int)" for r in sorted(variables)]
    return "\n".join(
        clauses[:1]
        + decl
        + clauses[1:]
        + [f"(assert {condition(t)})" for t in roots]
        + ["(check-sat)"]
        + (["(get-value (" + " ".join(sorted(variables)) + "))"] if marked else [])
    )


HERE = Path(__file__).resolve().parent


def solve(width, mode, marked, roots=(A, B)):
    text = build(width, mode, marked, roots)
    solver = os.environ.get("Z3", "z3")
    result = subprocess.run(
        [solver, "-in"], input=text, text=True, capture_output=True, check=True
    ).stdout
    verdict = result.splitlines()[0]
    print(mode, width, verdict, flush=True)
    if not marked:
        assert verdict == "unsat"
        return
    assert verdict == "sat"
    slots = defaultdict(dict)
    for a, x, i, v in re.findall(r"\(r(\d+)_(\d+)_(\d+) (\d+)\)", result):
        slots[int(a), int(x)][int(i)] = int(v)
    used = defaultdict(set)
    seen = set()

    def visit(s):
        if s in seen:
            return
        seen.add(s)
        for x in moves(s):
            k = phase(s, mode), x
            y = next(y for _, y in sorted(slots[k].items()) if y in moves(step(s, x)))
            assert y in good(s)[x]
            used[k].add(y)
            visit(step(s, x, y))

    for root in roots:
        visit(root)
    return [
        [
            a,
            x,
            list(
                dict.fromkeys(
                    y for _, y in sorted(slots[a, x].items()) if y in used[a, x]
                )
            ),
        ]
        for a, x in sorted(used)
    ]


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in (["--write"], ["--check"]):
        raise SystemExit("use --write or --check with assertions")
    solve(5, "static", False)
    solve(4, "depth", False)
    data = {"static": solve(6, "static", True), "bit": solve(5, "bit", True)}
    for name, root, mode in [("A", A, "bit"), ("B", B, "depth")]:
        for kind, width in [("static", 4), (mode, 3)]:
            data[name + kind] = solve(width, kind, True, (root,))
    path = HERE / "policies.json"
    contents = json.dumps(data, indent=None, sort_keys=True) + "\n"
    if sys.argv[1] == "--write":
        path.write_text(contents)
    else:
        assert path.read_text() == contents
