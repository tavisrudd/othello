"""Boolean constraints decided by the Ergodis SMT command, certificates checked."""

import json
import os
import subprocess
from pathlib import Path


def most(w, xs, tag):
    """Sequential counter for at most w of xs. Returns new names and clauses."""
    xs = list(xs)
    if len(xs) <= w:
        return [], []

    def s(i, j):
        return f"{tag}_{i}_{j}"

    names = [s(i, j) for i in range(len(xs) - 1) for j in range(w)]
    out = []
    for i, x in enumerate(xs):
        if i:
            out.append(f"(or (not {x}) (not {s(i - 1, w - 1)}))")
        if i == len(xs) - 1:
            break
        out.append(f"(or (not {x}) {s(i, 0)})")
        for j in range(w):
            if i:
                out.append(f"(or (not {s(i - 1, j)}) {s(i, j)})")
                if j:
                    out.append(f"(or (not {x}) (not {s(i - 1, j - 1)}) {s(i, j)})")
    return names, out


def solve(names, formulas):
    """Return None on a checked refutation, else the set of true names."""
    source = "\n".join(
        ["(set-logic QF_UF)"]
        + [f"(declare-const {i} Bool)" for i in sorted(names)]
        + [f"(assert {f})" for f in formulas]
        + ["(check-sat)"]
    )
    exe = os.environ.get(
        "ERGODIS", str(Path.home() / "src/ergodis/target/release/ergodis")
    )
    run = subprocess.run(
        [exe, "smt", "--format", "json"],
        input=source,
        capture_output=True,
        text=True,
        check=False,
    )
    if run.returncode:
        raise RuntimeError(run.stderr[-2000:])
    (check,) = json.loads(run.stdout)["checks"]
    assert check["certificate_checked"]
    if check["answer"] == "unsat":
        return None
    assert check["answer"] == "sat", check
    return {name for name, value in check["model"].items() if value}
