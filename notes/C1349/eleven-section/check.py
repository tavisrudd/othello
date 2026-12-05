"""Independent exact finite arithmetic; no local extension or height claim."""

from fractions import Fraction as F
from pathlib import Path
import json
import subprocess


def red(x):
    x = F(x)
    assert x.denominator % 11 != 0, "nonunit rational denominator"
    return x.numerator * pow(x.denominator, -1, 11) % 11


def ext_add(a, b):
    return ((a[0] + b[0]) % 11, (a[1] + b[1]) % 11)


def ext_mul(a, b):
    return ((a[0] * b[0] + 2 * a[1] * b[1]) % 11, (a[0] * b[1] + a[1] * b[0]) % 11)


def ext_pow(a, n):
    r = (1, 0)
    for _ in range(n):
        r = ext_mul(r, a)
    return r


source = (
    "papers/sym5-fano-heights/verification/exceptional-open/pencil-certificate.json"
)
certificate = json.loads(
    subprocess.check_output(
        [
            "git",
            "cat-file",
            "blob",
            "36fd39db5374ee1964a9fb2254f9b3b8263d18b5:" + source,
        ]
    )
)
coefficients = list(map(int, Path("minor-coefficients.txt").read_text().split()))
assert certificate["coordinate"] == "x=t-3" and certificate["field"] == 11
assert coefficients == certificate["minors"][0]["polynomial"]
assert len(certificate["minors"][0]["rows"]) == 210


lines = []


def show(name, x):
    x = F(x)
    lines.append(f"rational,{name},{x.numerator},{x.denominator}")


u = F(3, 2)
e = (u * u - 5) / 11
z = 5 - 64 / e
w = 729 / z
c = 3 * u / z
for name, x in [("u", u), ("e", e), ("z", z), ("w", w), ("c", c), ("scale", F(96))]:
    show(name, x)
    assert red(x) != 0
assert (e, z, w, c) == (F(-1, 4), 261, F(81, 29), F(1, 58))
a = -27 * (z - 5) ** 2 * (z + 27) * (z + 243)
b = 54 * (z - 5) ** 3 * (z + 27) * (z * z - 486 * z - 19683)
assert (a / 96**4, b / 96**6) == (-3024, -26136)
lines.append("model,quotient_A/96^4=-3024,quotient_B/96^6=-26136")
delta = -16 * (4 * (-3024) ** 3 + 27 * (-26136) ** 2)
assert delta == 1474709566464 and red(delta) != 0
show("discriminant", delta)
lines.append(f"scale_mod11,{red(96)},{red(96**2)},{red(96**3)}")
# F121 = F11[theta]/(theta²−2); exhaustive square enumeration.
assert all(a * a % 11 != 2 for a in range(11))
for name, t in [("z", z), ("w", w)]:
    domain = red(t * (t - 5) * (t + 27))
    assert domain != 0
    lines.append(f"domain,{name},{domain}")
    roots = [
        (a, b)
        for a in range(11)
        for b in range(11)
        if (a * a + 2 * b * b) % 11 == red(t) and 2 * a * b % 11 == 0
    ]
    assert len(roots) == 2
    for a, b in roots:
        assert (2 * a % 11, 2 * b % 11) != (0, 0)
        lines.append(f"root121,{name},{a},{b},two_root_unit=1")
        t = ext_mul((6, 0), ext_pow(ext_add((a, b), (10, 0)), 119))
        tt = ext_mul(t, t)
        left = ext_add(ext_add(tt, ext_mul((8, 0), t)), (2, 0))
        right = ext_add(ext_add(ext_mul((7, 0), tt), ext_mul((3, 0), t)), (9, 0))
        support = ext_mul(ext_mul(t, ext_add(t, (6, 0))), ext_mul(left, right))
        assert support != (0, 0)
        x = ext_add(t, (8, 0))
        witness = (0, 0)
        for coefficient in reversed(coefficients):
            witness = ext_add(ext_mul(witness, x), (coefficient, 0))
        assert witness != (0, 0)
        lines.append(
            f"minor_witness,{name},{a},{b},index=0,value={witness[0]}:{witness[1]}"
        )

        lines.append(
            f"macaulay,{name},{a},{b},t={t[0]}:{t[1]},support={support[0]}:{support[1]}"
        )

m = 17694720
nu = F(2 * m, 32)
assert nu == 1105920 and nu / 7680 == 144
lines.append(f"normalization,m={m},norm_degree=32,2N=7680,nu={int(nu)},coefficient=144")
lifts = set()
for sign, t in [(1, 0), (-1, 1)]:
    residues = set()
    for j in range(11):
        lift = sign * u + 11 * j + 121 * t
        assert lift not in lifts
        lifts.add(lift)
        ee = red((lift * lift - 5) / 11)
        residues.add(ee)
        zz = red(5 - F(64, ee)) if ee else -1
        ww = red(F(729, zz)) if zz > 0 else -1
        dz = zz >= 0 and zz not in [0, 5, 6]
        dw = ww >= 0 and ww not in [0, 5, 6]
        assert (dz and dw) == (ee not in [0, 2, 4])
        for candidate in [1, -1]:
            actual_sign = {7: 1, 4: -1}[red(lift)]
            assert actual_sign == sign
            signok = candidate == actual_sign
            assert signok == (candidate == sign)
            lines.append(
                f"selector,{sign},{j},{lift.numerator},{lift.denominator},{ee},{zz},{ww},{int(dz)},{int(dw)},{int(signok)},{int(dz and dw and signok)}"
            )
    assert residues == set(range(11))
assert (-u) ** 2 == u * u and -c == F(-1, 58)
negative_sign = {7: 1, 4: -1}[red(-u)]
assert (negative_sign * nu, negative_sign * nu / 7680) == (-1105920, -144)
lines.append("sheet_control,c_negative=-1/58,nu_negative=-1105920")
assert 5 - 64 / ((F(7) ** 2 - 5) / 11) == -11
lines.append("seed_control,u=7,z_mod11=0,excluded=1")
assert "\n".join(lines) + "\n" == Path("native.txt").read_text()
print(
    "PASS: named section units, F121 markings, model scaling, normalization and 44 finite signed-selector controls"
)
