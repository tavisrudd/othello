"""Portable checks of the recorded arithmetic and final prime coefficients."""
import csv
from fractions import Fraction
import json
from pathlib import Path

def read(name):
    return json.loads(Path(name).read_text())

with Path("native.csv").open() as stream:
    rows = list(csv.reader(stream))
for p in (97,101):
    residues = [list(map(int,row[1:])) for row in rows if row[0] == str(p)]
    assert len(residues) == p
    for a,x,y,z,pole in residues:
        assert (x,y,z) == ((a+1)%p,(a+2)%p,(a-2)%p)
        assert (288*y*z-216*x*z-72*x*y+864)%p == 0
        assert pole == (x*y*z%p == 0)
assert all(item["holdout_perfect"] == 1 for item in read("evolve.json").values())
mean = Fraction(read("profile.json")["identity_normalized_mean"])
algebra = read("algebra.json")
assert Fraction(algebra["dual_differential"]) == -Fraction(2,1)/Fraction(5,2)
diagonals = algebra["horizontal_log_coefficients_A_B"]
assert Fraction(2304,24)-diagonals[0]["3"] == -288
assert Fraction(2304,24)-diagonals[1]["3"] == -288
assert -diagonals[0]["13"] == 288 and mean/24-diagonals[1]["13"] == -216
assert (diagonals[0]["2"],diagonals[1]["2"]) == (384,-1536)
print("PASS: cusp residues, Tate quadrature, isogeny orientation and diagonal coefficients")
