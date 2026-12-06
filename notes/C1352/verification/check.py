"""Check the arithmetic after the fixed-line and modular-symbol enumerations."""
import json
from math import comb
from pathlib import Path

base = Path(__file__).resolve().parent
data = json.loads((base / "residue.json").read_text())
p, ell = data["p"], data["ell"]
a, b = -1815, -29282


def add(left, right):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u and (y + v) % p == 0:
        return None
    slope = ((3*x*x + a) * pow(2*y, -1, p) if x == u
             else (v-y) * pow(u-x, -1, p)) % p
    z = (slope*slope - x - u) % p
    return [z, (slope*(x-z) - y) % p]


def times(n, point):
    acc = None
    for _ in range(n):
        acc = add(acc, point)
    return acc


assert p == 97 and ell == 7
points = 1 + sum((y*y-x**3-a*x-b) % p == 0 for x in range(p) for y in range(p))
assert points == 84 and p + 1 - points == 14 and 7**2 + 3*4**2 == p
r = data["coefficient_idempotent"]
assert r % ell == 1 and r % (points//ell) == 0
P = [209 * pow(4, -1, p) % p, 1089 * pow(8, -1, p) % p]
assert times(r, P) == data["projected_P"] and times(7, P) is None
assert sorted(m["mark"] for m in data["markings"]) == [s for s in range(p) if s*s % p == 27]
for marking in data["markings"]:
    logs = [c["logs"] for c in marking["classes"]]
    u, v, a5, b5, w = marking["raw"]
    assert logs == [[u,u,v,v,0], [a5,0,0,0,0], [b5,0,0,0,0], [w,w,w,0,0]]
    assert 8 * sum(i*j for i,j in zip(marking["raw"],data["weights"],strict=True)) % ell == marking["root_log"]
    for row in marking["classes"]:
        assert sum(int(d)*n for d,n in row["closed_points"].items()) == row["count"]
assert times(16, data["cm_point"]) == data["frobenius_point"]
assert times(data["coefficient_mod_7"], data["projected_P"]) == data["cm_point"] != None
assert data["coefficient_mod_7"] == 6 and 144*5 == 72*comb(5,2)
assert json.loads((base/"twist.json").read_text()) == {
    "D": -95, "curve": "4356c2", "minus_symbol_sum": "16", "split": [1,1,1]}
print("PASS: marked graph logs, good reduction, CM comparison and generator residue")
