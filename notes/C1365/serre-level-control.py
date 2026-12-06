#!/usr/bin/env python3
"""Evolve control for the projective 3-torsion test at 13."""
from itertools import product
from pathlib import Path
import runpy
import sys

sys.dont_write_bytecode = True
directory = Path(__file__).resolve().parent
evolve = runpy.run_path(str(directory.parent / "C1320" / "crowded-ten-ergodis.py"))["evolve"]
bindir = Path(sys.argv[1]) if len(sys.argv) == 2 else Path.home()/".cache/ergodis/target/ergodis-private/debug"
rows = []
for a,b,c,d in product(range(3), repeat=4):
    if (a*d-b*c) % 3 == 0:
        continue
    fixed = sum((x*(c*x+d*y) - y*(a*x+b*y)) % 3 == 0
                for x,y in [(1,0),(0,1),(1,1),(1,2)])
    rows.append(dict(id=len(rows), weight=1, expected=(b == c == 0 and a == d),
                     values=[fixed]))
header = dict(schema="ergodis-campaign-data-v0", presentation="c1365-projective-3",
              problem="scalar action on 3-torsion", fields=["fixed_lines"], rows=len(rows))
seed = dict(schema="ergodis-attack-plan-v0", name="four-fixed-lines", role="diagnostic",
            expr=dict(op="eq",left=dict(op="field",name="fixed_lines"),
                      right=dict(op="const",value=4)))
evaluation = evolve(bindir, header, rows, seed)[0]["result"]["evaluation"]
assert len(rows) == 48 and sum(r["expected"] for r in rows) == 2
assert evaluation["weighted_correct"] == 48 and evaluation["first_mismatch"] is None
print("Evolve: 48/48 elements of GL2(F3); exactly the two scalars fix all four lines.")
