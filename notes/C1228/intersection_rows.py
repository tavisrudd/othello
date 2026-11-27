#!/usr/bin/env python3
"""Recompute the integral intersection rows of the q=13 elliptic scheme.

Replays every row of the intersection table in Section 4 of
papers/q13-passant-code/passant_code_q13.tex, including the rows A0*A1 and
A0*A3 added by C1228, and the number p^{10}_{3,9} used in Section 5.  Points
and the relation function rho come from the paper's own checker
verification/verify_hidden_field.py, so the relation labels are the paper's.

Row A_r*A_s, column t: the number of z with rho(x,z)=r and rho(z,y)=s, for
any (x,y) in relation t (I means x=y).  The script asserts that this number
is independent of the chosen pair, which is the transitivity statement the
paper uses, and compares every row with the printed table.

Replay from the repository root:
    python3 notes/C1228/intersection_rows.py
Expected last line: "C1228 intersection rows: CHECK OK".
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "papers/q13-passant-code/verification"))
import verify_hidden_field as paper  # noqa: E402

RELATIONS = ("I", 0, 1, 3, 9, 10, 12)
PRINTED = {
    (0, 0): (7, 0, 0, 0, 1, 1, 1),
    (0, 9): (0, 2, 2, 2, 0, 2, 0),
    (0, 10): (0, 2, 2, 0, 2, 0, 2),
    (0, 12): (0, 2, 0, 2, 0, 2, 2),
    (0, 1): (0, 0, 2, 1, 2, 2, 0),
    (0, 3): (0, 0, 1, 2, 2, 0, 2),
    (9, 9): (14, 0, 4, 2, 2, 1, 4),
    (10, 10): (14, 0, 2, 4, 2, 4, 1),
    (12, 12): (14, 4, 2, 2, 3, 2, 2),
}


def main() -> None:
    points = paper.internal_points()
    n = len(points)
    assert n == 78
    rel = [
        ["I" if i == j else paper.rho(a, b) for j, b in enumerate(points)]
        for i, a in enumerate(points)
    ]

    def intersection(r, s, t):
        values = {
            sum(1 for z in range(n) if rel[x][z] == r and rel[z][y] == s)
            for x in range(n)
            for y in range(n)
            if rel[x][y] == t
        }
        assert len(values) == 1, (r, s, t, values)
        return values.pop()

    for (r, s), printed in PRINTED.items():
        row = tuple(intersection(r, s, t) for t in RELATIONS)
        print(f"A{r}*A{s}: {row}")
        assert row == printed, (r, s, row, printed)

    p = intersection(3, 9, 10)
    print(f"p^10_(3,9) = {p}")
    assert p == 2
    print("C1228 intersection rows: CHECK OK")


if __name__ == "__main__":
    main()
