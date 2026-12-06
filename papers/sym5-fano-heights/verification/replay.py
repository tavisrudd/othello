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


def main():
    wall_sum()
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
