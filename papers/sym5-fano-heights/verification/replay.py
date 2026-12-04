"""Portable independent arithmetic replay on the retained native output."""
from fractions import Fraction
from pathlib import Path
from itertools import permutations
import lzma
import subprocess
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"


def wall_sum():
    group = {("".join(map(str, p)), mask)
             for p in permutations(range(5)) for mask in range(32)}
    expected = {"ZZ": 0, "ZW": 0, "WW": 329121792}
    seen = {name: set() for name in expected}
    totals = dict.fromkeys(expected, 0)
    with lzma.open(DATA / "full-anchors.txt.xz","rt") as stream:
        for line in stream:
            fields = line.split()
            kind, name, perm = fields[:3]
            mask, sign, *data = map(int, fields[3:])
            assert kind == "g" and len(data) == 37
            assert (perm, mask) not in seen[name]
            seen[name].add((perm, mask))
            inversions = sum(a > b for i, a in enumerate(perm) for b in perm[i+1:])
            assert sign == (-1)**(mask.bit_count()+inversions)
            totals[name] += sign*sum((1 << support.bit_count()) * value
                                     for support, value in enumerate(data[6:], 1))
    assert all(values == group for values in seen.values())
    assert totals == expected
    assert Fraction(totals["WW"], 4*243*4*7680) == Fraction(496,45)
    print("Finite table: 11520 rows, 357120 supports, coefficients 0, 0, 496/45")


def rank31(table):
    pivots = {}
    for row in table:
        v = row.copy()
        for col in sorted(pivots):
            if v[col]:
                v = [(a-v[col]*b)%31 for a,b in zip(v,pivots[col])]
        if any(v):
            col = next(j for j,a in enumerate(v) if a)
            scale = pow(v[col], -1, 31)
            pivots[col] = [a*scale%31 for a in v]
    return len(pivots)


def theta_ranks():
    columns = [0, 1, 3, 4, 5, 6, 8, 10, 11, 16, 18, 20, 36, 38, 40]
    lines = {
        "z": [4, 27, 30, 23, 27, 23, 10, 7, 10, 7, 11, 14, 5, 3, 1],
        "w": [28, 14, 13, 27, 24, 12, 13, 15, 21, 0, 23, 21, 26, 17, 1],
    }
    for name, sheet in [("section-rows.txt", 2), ("other-sheet-rows.txt", 1)]:
        rows = iter((DATA / name).read_text().splitlines())
        ranks = {}
        for header in rows:
            key, branch, nr, nc = header.split()
            assert key not in ranks and int(branch) == sheet
            table = [list(map(int, next(rows).split())) for _ in range(int(nr))]
            assert all(len(row)==int(nc) and all(0<=a<31 for a in row) for row in table)
            ranks[key] = rank31(table)
            if sheet == 2:
                selected = [[row[i] for i in columns] for row in table]
                assert rank31(selected) == ranks[key]
                candidate = lines[key.split("-")[0]]
                values = [sum(a*b for a, b in zip(row, candidate)) % 31 for row in selected]
                assert any(values) == key.endswith("-ambient")
        assert ranks == {"z":14 if sheet==2 else 15, "w":14 if sheet==2 else 15,
                         "z-ambient":15, "w-ambient":15}
    print("Theta ranks: 14 on both selected sums, 15 with ambient rows and on the other sheet")


def main():
    wall_sum()
    theta_ranks()
    period = subprocess.check_output([sys.executable, HERE / "period.py"])
    assert period == (DATA / "period.txt").read_bytes()
    print("AGM period and kappa enclosure reproduced from the imported derivative interval")
    cm = subprocess.check_output([sys.executable, DATA/"self_reciprocal_check.py"])
    assert cm == (DATA/"self_reciprocal_check.json").read_bytes()
    print("CM fibre: both characteristic-23 smoothness certificates reproduced")
    subprocess.run([sys.executable, HERE/"recognize.py", "--controls"],
                   stdout=subprocess.DEVNULL, check=True)
    for height in [10, 100, 1000]:
        # A listed center at x=1 for all tiers.
        r = Fraction("11.7780049") / Fraction(810,1331)
        output = subprocess.check_output([sys.executable, HERE/"test-regulator.py",
                                          str(r), str(r), "--height", str(height)])
        assert output.startswith(b"HIT center = 810/1331")
    print("Recognition: boundary, overlap, negative and nested-tier controls passed")


if __name__ == "__main__":
    main()
