"""Independent bounded replay, after native and Evolve."""

from fractions import Fraction as F
from pathlib import Path


def red(x, p):
    x = F(x)
    return x.numerator * pow(x.denominator, -1, p) % p


def model(z, p):
    d = z - 5
    return (
        -27 * d**2 * (z + 27) * (z + 243) % p,
        54 * d**3 * (z + 27) * (z * z - 486 * z - 19683) % p,
    )


def val(x):
    n, d = x.numerator, x.denominator
    v = 0
    while n % 11 == 0:
        n //= 11
        v += 1
    while d % 11 == 0:
        d //= 11
        v -= 1
    return v


lines = []
for a, b in [(s, 1) for s in range(7)] + [(1, 0)]:
    d, n, q = (
        (a * a - 5 * b * b) % 7,
        (5 * a * a - 729 * b * b) % 7,
        (a * a - 27 * b * b) % 7,
    )
    assert d * n * q != 0
    lines.append(f"projective7 {a} {b} {d} {n} {q}")
u0 = F(78, 25)


def parameter(u):
    return (5 * u * u - 729) / (u * u - 5)


for p, expected in [(7, 9), (11, 18), (23, 21), (97, 105)]:
    a, b = model(red(parameter(u0), p), p)
    n = 1 + sum(
        (y * y - x * x * x - a * x - b) % p == 0 for x in range(p) for y in range(p)
    )
    assert n == expected
    lines.append(f"count {p} {a} {b} {n}")
s = [2, -6]
for i in range(2, 6):
    s.append(-6 * s[-1] - 11 * s[-2])
det = 1
for j in range(3):
    det = det * (12 - pow(11, j - 2, 7) * s[5 - 2 * j]) % 7
assert det == 4
lines.append(f"det11 {det}")
assert red(u0, 23) == 16 and red(u0, 97) == 7
# Imported graph rows; this does not replay line enumeration.
assert (0 * 0 - (-1) * 3) % 7 != 0
lines.append("imported rows: (0,-1),(3,0); rank=2; u residues=-7,7")
lines.append("disk,j,t,v,d,z,a,b,defined,seed")
residues = set()
labels = {True: 0, False: 0}
for j in range(11):
    for t in range(11):
        u = u0 + 11 * j + 121 * t
        d = (u * u - 5) / 11
        assert parameter(u) == 5 - 64 / d
        v, dd = val(u * u - 5), red(d, 11)
        defined = dd != 0
        z = red(parameter(u), 11) if defined else -1
        a, b = model(z, 11) if defined else (-1, -1)
        seed = defined and z == 2
        assert seed == (j == 0)
        if j == 0:
            assert (v, dd, z, a, b) == (1, 3, 2, 1, 3)
        if j == 1:
            assert v > 1 and not defined
        residues.add(dd)
        labels[seed] += 1
        lines.append(f"disk,{j},{t},{v},{dd},{z},{a},{b},{int(defined)},{int(seed)}")
assert residues == set(range(11)) and labels == {True: 11, False: 110}
assert "\n".join(lines) + "\n" == Path("native.txt").read_text()
print(
    "PASS: four counts, determinant, imported row rank, eight projective points; 121 disjoint local parameters, all eleven d residues, 11 seed labels and 110 controls"
)
