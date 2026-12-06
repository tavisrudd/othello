"""Independent exact arithmetic, after native and Evolve."""

from fractions import Fraction as F
from pathlib import Path


def val(x, p):
    n, d = x.numerator, x.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def residue(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


lines = []


def show(name, x):
    lines.append(f"rational,{name},{x.numerator},{x.denominator}")


u = F(3, 2)
d, n, q = u * u - 5, 5 * u * u - 729, u * u - 27
z = n / d
w, c = 729 / z, 3 * u / z
values = [
    ("u", u, F(3, 2)),
    ("z", z, F(261)),
    ("w", w, F(81, 29)),
    ("c", c, F(1, 58)),
    ("u2-5", d, F(-11, 4)),
    ("5u2-729", n, F(-2871, 4)),
    ("u2-27", q, F(-99, 4)),
    ("z+27", z + 27, F(288)),
    ("w+27", w + 27, F(864, 29)),
]
for name, x, expected in values:
    assert x == expected
    show(name, x)
for p, a, b, ea, eb in [(2, z + 27, w + 27, 5, 5), (3, z, w, 2, 4), (29, z, w, 1, -1)]:
    assert (val(a, p), val(b, p)) == (ea, eb)
    lines.append(f"valuation,{p},{ea},{eb}")
assert tuple(residue(x, 11) for x in [u, z, w]) == (7, 8, 10)
lines.append("residue11,7,8,10")
a, b = F(-3024), F(-26136)
delta = -16 * (4 * a**3 + 27 * b**2)
assert val(delta, 29) == 3
show("delta_min", delta)
lines.append("delta29,3")
jt = (-48 * a) ** 3 / delta
jc = (z + 243) ** 3 * (z + 27) / z**3
jr = (w + 3) ** 3 * (w + 27) / w
assert jt == jc == jr
show("j_target", jt)
show("j_Rw_common_target", jr)
jw = (w + 243) ** 3 * (w + 27) / w**3
jrz = (z + 3) ** 3 * (z + 27) / z
assert jw == jrz and jt != jw
show("j_Ew", jw)
for p in [2, 3]:
    assert val(jt, p) >= 0 and val(jr, p) >= 0
    assert (val(jt, p), val(jw, p)) == ((14, 14) if p == 2 else (2, 3))
    lines.append(f"jvaluation,{p},{val(jt,p)},{val(jw,p)}")
lifts = set()
for t in range(2):
    for j in range(11):
        lift = u + 11 * j + 121 * t
        assert lift not in lifts
        lifts.add(lift)
        e = (lift * lift - 5) / 11
        er = residue(e, 11)
        zr = residue(5 - 64 / e, 11) if er else -1
        label = er != 0 and zr == 8
        assert label == (er == 8) == (j == 0)
        lines.append(
            f"control,{t},{j},{lift.numerator},{lift.denominator},{er},{zr},{int(label)}"
        )
negative = F(7)
ne = (negative * negative - 5) / 11
nz = 5 - 64 / ne
assert (residue(negative, 11), residue(ne, 11), residue(nz, 11)) == (7, 4, 0)
lines.append("same_residue_control,u=7,u_mod11=7,e_mod11=4,z_mod11=0")
assert "\n".join(lines) + "\n" == Path("native.txt").read_text()
print(
    "PASS: rational chart routing, valuations, matching j invariants, and finite exceptional-branch controls only"
)
