"""Recheck the C1467 row-one arithmetic and the four-prime sieve."""

import ast
import json
import subprocess
import sys
import warnings
from math import gcd, isqrt
from pathlib import Path

import sympy as s
from sympy.utilities.exceptions import SymPyDeprecationWarning

warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)

h = s.Symbol("h")
A = h**2 + 27
Q = (
    25 * h**6
    + 4320 * h**5
    + 670761 * h**4
    + 6018624 * h**3
    + 18110547 * h * h
    + 3149280 * h
    + 492075
)
P = A * Q
w = (h + 3) ** 3 - 27
N = (w + 27) * (w + 3) ** 3
c = 12288000


def B(j):
    return (
        (48828125 * j - 2905405697713962414326169600) * j
        - 1103478004447658994263213998080
    ) * j - 247046233292997838215327351046144


ROOT = Path(__file__).resolve().parent


def padic():
    J = s.Symbol("J")
    assert s.resultant(A, N - J * w, h) == s.expand(3**10 * (J + c) ** 2)
    assert s.expand(s.resultant(Q, N - J * w, h) - 3**36 * B(J) ** 2) == 0
    assert s.discriminant(P, h) == 2**72 * 3**114 * 5**4 * 11**2 * 31**8 * 251**2
    assert s.resultant(w, P, h) == 3**46 * 5**4
    assert (
        s.expand(
            N
            - 1728 * w
            - (h**6 + 18 * h**5 + 135 * h**4 + 504 * h**3 + 891 * h**2 + 486 * h - 27)
            ** 2
        )
        == 0
    )
    num = (
        24403878646895480515182592 * h**2
        + 30746960406303630125285376 * h
        + 38738742636186165524348928
    )
    assert s.rem(s.expand(B(num / 5**9)), h**3 - 2, h) == 0
    assert s.Poly(B(h), h).is_irreducible
    for p, root in [(41, 5), (47, 41)]:
        assert B(root) % p == 0 and B(h).diff(h).subs(h, root) % p
    U = s.Poly(s.expand(P.subs(h, 3 * h - 3)) / 3**8, h, domain=s.ZZ)
    assert U.LC() % 3 == U.TC() % 3 == 1
    assert s.expand(N.subs(h, 3 * h - 3) - 27**2 * h**3 * (9 * h**3 - 8) ** 3) == 0
    assert not B(41) % 47 and (41 + c) % 47 and B(-c) * pow(41 + c, -1, 47) % 47 == 45

    def vals(f, p):
        return [int(s.multiplicity(p, n)) for n in reversed(s.Poly(f, h).all_coeffs())]

    assert vals(B(h), 5) == [0, 1, 2, 11] and vals(B(h), 2) == [42, 28, 14, 0]
    assert c % 65536 == 32768
    for p, g, j, f in [
        (
            11,
            h * h + 2 * h + 2,
            0,
            (h - 4) ** 2 * (h * h + 2 * h + 2) * (h * h + 5 * h - 4),
        ),
        (
            251,
            h * h + 32 * h + 10,
            232,
            (h - 23) ** 2 * (h * h - 14 * h + 98) * (h * h + 32 * h + 10),
        ),
    ]:

        def F(t, p=p):
            return s.Poly(t, h, modulus=p)

        assert F(Q - 25 * f).is_zero and F(g).is_irreducible
        assert F(P).diff().rem(F(g)) and not F(N - j * w).rem(F(g))
        assert not F(B(h)).rem(F((h - j) ** 2))
        assert F(B(h)).exquo(F((h - j) ** 2)).eval(j)
        step = 3 if p == 11 else 1
        split = s.Poly(s.expand(B(j + p**step * h)) / p ** (2 * step), h, domain=s.ZZ)
        assert F(split.as_expr()).degree() == 2 and F(split.as_expr()).is_irreducible
    assert s.Poly(B(h), h, modulus=5).degree() == 0
    assert all(int(x) % 5 == 0 for x in s.Poly(Q, h).all_coeffs()[:2])
    assert s.Poly(A, h, modulus=5).gcd(s.Poly(Q * w, h, modulus=5)).degree() == 0
    p = 31
    assert s.Poly(
        Q - 25 * (h - 2) * (h + 2) * (h + 9) ** 2 * (h + 3) ** 2, h, modulus=p
    ).is_zero
    assert s.Poly(B(h) - 5**11 * h * (h - 28) ** 2, h, modulus=p).is_zero
    js = []
    for t in [219, 711]:
        assert not Q.subs(h, t) % p**2
        js.append(int(N.subs(h, t)) * pow(int(w.subs(h, t)), -1, p**2) % p**2)
    assert js == [741, 555] and (-c) % p**2 == 307 and not N.subs(h, -3)
    assert int((N - 28 * w).subs(h, -9)) % p == 0
    T = s.Poly(s.expand(P.subs(h, 2 * h - 3)) / 256, h, domain=s.ZZ)
    # Pair a+b*zeta, zeta^2+zeta+1=0. u=59 mod 64 solves u^3=3.
    u = 59
    assert (u**3 - 3) % 64 == 0
    z = s.Symbol("z")
    R = s.Poly(T.as_expr().subs(h, h + u * z).expand(), h)
    residues = []
    for i in range(9):
        r = s.Poly(s.rem(R.nth(i), z * z + z + 1, z), z)
        residues.append([int(r.nth(k)) % 64 for k in (0, 1)])
    assert residues == [
        [0, 56],
        [28, 32],
        [16, 32],
        [8, 40],
        [5, 32],
        [28, 16],
        [38, 24],
        [4, 24],
        [25, 0],
    ]
    # Unit classes for v2(j) <= 11, and v2(j) = 12.
    assert (5**11) % 8 == 5
    for r in range(13):
        for t in range(1, 8, 2):
            j = 2**r * t
            assert (j + c) * B(j) % (8 * 2 ** (4 * r)) == (1 if r == 12 else 5) * 2 ** (
                4 * r
            )
    return {
        "T": list(map(int, reversed(T.all_coeffs()))),
        "shift64": residues,
        "J31": js,
    }


def pari():
    proc = subprocess.run(
        ["gp", "-fq", "twists.gp"], cwd=ROOT, capture_output=True, text=True, check=True
    )
    out = proc.stdout.splitlines()
    assert out[-1] == "complete" and out[0] == "field [Mod(-x + 1, x^3 - 2)]"

    def rows(tag, lines=out):
        return [x[len(tag) :] for x in lines if x.startswith(tag)]

    dbg = proc.stderr.splitlines()
    assert rows("Selmer rank: ", dbg) == ["3", "1", "2", "0"]
    assert rows("rank ") == ["[1, 1, 2]", "[1, 1, 0]", "[0, 0, 2]", "[0, 0, 0]"]
    assert len(rows("local41 ")) == 3
    forms = rows("basis ")
    assert len(forms) == 3 and forms == rows("  reduced quartic: Y^2 = ", dbg)[:3]
    pairing = rows("Cassels Pairing: ", dbg)
    assert pairing == ["[0, 1, 0; 1, 0, 1; 0, 1, 0]", "[0, 1; 1, 0]"]
    assert len(rows("twist ")) == 4 and len(rows("local47 ")) == 3
    return {"transcript": out, "pairing": pairing}, [
        ast.literal_eval(x) for x in rows("reduce ")
    ]


def coeff(d):
    f = s.Poly(s.expand(d * h**3 * B(1 / h - c)), h)
    a, b, u, v = map(int, f.all_coeffs())
    return a, b, a * u, a * a * v


def add(A, T, b, u, p):
    if A is None:
        return T
    if T is None:
        return A
    x, y = A
    z, t = T
    if x == z:
        if (y + t) % p == 0:
            return None
        m = (3 * x * x + 2 * b * x + u) * pow(2 * y, -1, p) % p
    else:
        m = (y - t) * pow(x - z, -1, p) % p
    X = (m * m - b - x - z) % p
    return X, (m * (x - X) - y) % p


def table(d, p):
    a, b, u, v = (z % p for z in coeff(d))
    k = pow(1728 + c, -1, p)
    T = a * k % p, a * k * k * isqrt(d * (1728 + c) * B(1728)) % p
    assert (T[1] ** 2 - T[0] ** 3 - b * T[0] ** 2 - u * T[0] - v) % p == 0
    A = None
    js = []
    while True:
        js.append(
            -c % p if A is None else (a * pow(A[0], -1, p) - c) % p if A[0] else None
        )
        A = add(A, T, b, u, p)
        if A is None:
            return js


def chi(n, p):
    return int(s.legendre_symbol(int(n), p))


def factors(p, j):
    f = s.Poly(N - j * w, h, modulus=p)
    return f.factor_list()[1]


def witness(p, j):
    for g, e in factors(p, j):
        if chi(g.resultant(s.Poly(P, h, modulus=p)), p) != -1:
            continue
        if e == 1:
            return list(map(int, g.all_coeffs()))
        if p == 71 and j == 24 and g.as_expr() == h**2 + 4 * h + 7:
            assert e == 2 and chi(g.resultant(s.Poly(w, h, modulus=p)), p) == 1
            return list(map(int, g.all_coeffs()))
    return None


def modpow(base, n, g):
    v = s.Poly(1, h, modulus=g.get_modulus())
    while n:
        if n % 2:
            v = (v * base).rem(g)
        n //= 2
        base = (base * base).rem(g)
    return v


def verify(p, j, cs):
    # Recheck every exclusion without resultants or factor_list.
    g = s.Poly.from_list(cs, h, modulus=p)
    assert g.is_irreducible
    f = s.Poly(N - j * w, h, modulus=p)
    assert not f.rem(g)
    n = (p ** g.degree() - 1) // 2
    assert modpow(s.Poly(P, h, modulus=p), n, g).as_expr() == -1
    if not f.diff().rem(g):
        assert (p, j, cs) == (71, 24, [1, 4, 7])
        assert modpow(s.Poly(w, h, modulus=p), n, g).as_expr() == 1
        assert (
            s.Poly(
                h**6 + 18 * h**5 + 135 * h**4 + 504 * h**3 + 891 * h**2 + 486 * h - 27,
                h,
                modulus=p,
            )
            .diff()
            .rem(g)
        )


def sieve(reductions):
    for p, card, order in [(7, 5, 5), (263, 282, 47)]:
        _a, b, u, v = coeff(-3)
        assert len(table(-3, p)) == order
        assert card == 1 + p + sum(
            chi(x**3 + b * x * x + u * x + v, p) for x in range(p)
        )
    allowed = set(range(36))
    data = []
    assert [p for p, _, _ in reductions] == [83, 557, 59, 71]
    for p, card, js in reductions:
        assert table(-3, p) == js and None not in js and 36 % len(js) == 0
        _a, b, u, v = coeff(-3)
        assert card == 1 + p + sum(
            chi(x**3 + b * x * x + u * x + v, p) for x in range(p)
        )
        assert set(s.factorint(card)) <= {2, 3, 5, 47}
        if p == 557:
            assert card == 564 and len(js) == 12 and gcd(card // len(js), 36) == 1
        rejected = {}
        for j in sorted(set(js)):
            g = witness(p, j)
            if g:
                verify(p, j, g)
                rejected[str(j)] = g
        allowed = {i for i in allowed if str(js[i % len(js)]) not in rejected}
        data.append(
            {
                "p": p,
                "order": len(js),
                "rejected": rejected,
                "remaining": sorted(allowed),
            }
        )
    assert not allowed
    return data


def main():
    if (
        not __debug__
        or s.__version__ != "1.14.0"
        or sys.argv[1:] not in (["--write"], ["--check"])
    ):
        raise SystemExit("run unoptimized with SymPy 1.14.0 and --write or --check")
    results, red = pari()
    results.update(arithmetic=padic(), sieve=sieve(red), schema=1)
    data = (json.dumps(results, sort_keys=True, indent=2) + "\n").encode()
    path = ROOT / "certificate.json"
    if sys.argv[1] == "--write":
        path.write_bytes(data)
    else:
        assert data == path.read_bytes()
    print(
        "Verified branch and twist arithmetic, Selmer pairing and 0/36 surviving classes."
    )


if __name__ == "__main__":
    main()
