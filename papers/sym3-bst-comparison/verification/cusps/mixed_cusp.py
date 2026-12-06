"""Frobenius and iterated-integral enclosure at t=+1 on the upper a-path."""

from math import comb, factorial
from pathlib import Path
import os, sys, json
import sympy as sp
from flint import acb, arb, acb_mat, acb_series, ctx

old = Path(__file__).resolve().parent.parent / "stage2d" / "transport"
os.chdir(old)
sys.path.insert(0, str(old))
import transport as T
import mixed as M

MATCH = 20 if "--control" in sys.argv else 16
N = 480 if "--control" in sys.argv else 500
rho = sp.Rational(1, MATCH)
R = acb_mat([[-1, -1], [1, 1]]) * acb("0.25")


def fl(q):
    n, d = sp.fraction(q)
    return acb(int(n)) / int(d)


def matnorm(A):
    return max(sum(T.mag(A[i, j]) for j in range(2)) for i in range(2))


def ser(v):
    return acb_series(v, prec=N)


def radius(v, bound):
    return [x + T.err(bound) for x in v]


def endpoint(S):
    return [sum(p.coeffs(), acb(0)) for p in S]


def model(reflected):
    x, z = sp.symbols("x z")
    a = -3 - 1 / x if reflected else 1 / x
    D = 4 * (a - 2) * (a + 1) * (a + 2)
    A = (
        sp.Matrix(
            [[-3 * a * (a + 2), 1], [-(((a - 2) * (a + 2)) ** 2), 3 * a * (a + 2)]]
        )
        / D
    )
    scale = sp.diag(a, 1 / a)
    connection = (
        scale.diff(x) * scale.inv() + a.diff(x) * scale * A * scale.inv()
    ).applyfunc(sp.cancel)
    res = sp.Matrix([[-1, -1], [1, 1]]) / 4
    assert all(sp.limit(x * entry, x, 0) == v for entry, v in zip(connection, res))
    B = (connection - res / x).applyfunc(sp.cancel)

    # Majorize the absolute Taylor series in x at |x|=1/8 from
    # its partial fractions. All denominators split at real rational poles.
    def weighted(q):
        total = sp.Integer(0)
        for term in sp.Add.make_args(sp.apart(q, x)):
            num, den = map(lambda p: sp.Poly(p, x), sp.fraction(term))
            val = sum(abs(c) * sp.Rational(1, 8) ** k[0] for k, c in num.terms())
            c, fac = sp.factor_list(den)
            for f, power in fac:
                low = abs(f.nth(0)) - abs(f.nth(1)) / 8
                assert f.degree() == 1 and low > 0
                val /= low**power
            total += val / abs(c)
        return total

    assert sum(weighted(B[i, j]) for i in range(2) for j in range(2)) < 50
    g = sp.cancel((4 * a**2 + 29 * a + 34) / (a - 2) * a.diff(x) / a**3)
    assert weighted(g) < 400
    B = (rho * B.subs(x, rho * z)).applyfunc(sp.cancel)
    den = sp.lcm([sp.denom(p) for p in B])
    den = sp.Poly(den / den.subs(z, 0), z)
    numer = [sp.Poly(sp.cancel(p * den.as_expr()), z) for p in B]
    dn = [fl(den.nth(i)) for i in range(den.degree() + 1)]
    ns = [
        acb_mat([[fl(numer[2 * r + j].nth(i)) for j in range(2)] for r in range(2)])
        for i in range(max(p.degree() for p in numer) + 1)
    ]
    G = sp.cancel(rho * g.subs(x, rho * z))
    pol = lambda p: ser([fl(t) for t in sp.Poly(p, z).all_coeffs()[::-1]])
    num, div = sp.fraction(G)
    return dn, ns, T.C * pol(num) / pol(div)


def source(reflected, Y):
    dn, ns, g = model(reflected)
    H = [acb_mat([[1, 0], [0, 1]])]
    ad = lambda A: R * A - A * R
    for n in range(1, N):
        b = acb_mat(2, 2)
        for k in range(1, min(n, len(dn) - 1) + 1):
            prev = H[n - k]
            b += (ad(prev) - prev * (n - k)) * dn[k]
        for k in range(min(n, len(ns))):
            b += ns[k] * H[n - 1 - k]
        c = ad(b)
        H.append(b / n + c / (n * n) + ad(c) / (n**3))
    MH = (arb(3) * 50 / 8).exp()
    tail = arb(2) ** (1 - N)
    at1 = acb_mat(
        [
            [sum((h[i, j] for h in H), acb(0)) + T.err(MH * tail) for j in range(2)]
            for i in range(2)
        ]
    )
    C = at1.inv() * acb_mat(Y)
    w0, w1 = ([ser([(h * G)[0, j] for h in H]) for j in range(2)] for G in (C, R * C))
    S = [[ser([0]) for i in range(4)] for j in range(4)]
    for k in range(4):
        for i in range(4 - k):
            for j in range(k + 1):
                S[i + j][k] += (
                    g
                    * comb(3 - k, i)
                    * comb(k, j)
                    * w1[0] ** i
                    * w0[0] ** (3 - k - i)
                    * w1[1] ** j
                    * w0[1] ** (k - j)
                )
    bound = arb(3200) / 16 * (MH * matnorm(C)) ** 3
    return S, bound


def primitive(S):
    out = []
    for l in range(4):
        row = []
        for k in range(4):
            coeffs = [p[k].coeffs() for p in S]
            c = [acb(0)]
            for n in range(N - 1):
                c.append(
                    sum(
                        (
                            coeffs[j][n]
                            * ((-1) ** (j - l) * factorial(j))
                            / (factorial(l) * (n + 1) ** (j - l + 1))
                            for j in range(l, 4)
                            if n < len(coeffs[j])
                        ),
                        acb(0),
                    )
                )
            row.append(ser(c))
        out.append(row)
    return out


def moment(p, k):
    return sum(
        (
            v * ((-1) ** k * factorial(k)) / (n + 1) ** (k + 1)
            for n, v in enumerate(p.coeffs())
        ),
        acb(0),
    )


def calculate():
    Y, _, _ = T.initial_Y0()
    s = acb(2) / 5
    g, Y1, v, _, J, _ = T.first_segment(Y, s, 1.5)
    end = acb(0, (arb(7) / 2).sqrt())
    _, Y, v, _, _ = T.run_path((s, Y1, v, J, g), [acb(1), 1 + end, end], 0.2)
    Ya = [[y / end for y in Y[0]], [y * end for y in Y[1]]]
    transform = M.Tmat(((0, 1), (-4, 0)))
    st = (acb(-3) / 2, Ya, v, Ya, list(v), acb(0), transform)
    L0, _ = M.Lmixed(st)
    a, Ya, va, Yb, vb, J, _ = M.run_pair(
        st, [acb(-1.5, 1.5), acb(4, 1.5), acb(4), acb(MATCH)], maxh=1
    )
    minimal = lambda Y, c: [[y * c for y in Y[0]], [y / c for y in Y[1]]]
    ctx.cap = N + 10
    A, ma = source(False, minimal(Ya, a))
    B, mb = source(True, minimal(Yb, -3 - a))
    B = [M.apply(transform, row) for row in B]
    mb *= 64
    vb = M.apply(transform, vb)
    V, W = primitive(A), primitive(B)
    tail = arb(2) ** (1 - N)
    ia = radius(endpoint(V[0]), 32 * ma * tail)
    ib = radius(endpoint(W[0]), 32 * mb * tail)
    ca = [x - y for x, y in zip(va, ia)]
    cb = [x - y for x, y in zip(vb, ib)]
    E = (
        T.Qform(ca, [acb(x.real) for x in cb]) + T.Qform(cb, [acb(x.real) for x in ca])
    ) / 2
    integral = (T.Qform(ca, ib) + T.Qform(cb, ia)) / 2
    for l in range(4):
        for j in range(4):
            integral += moment((T.Qform(V[l], B[j]) + T.Qform(W[l], A[j])) / 2, l + j)
    integral += T.err(10**10 * ma * mb * tail)
    value = -48 * T.PI * (E - L0 + J - integral).imag
    assert value.rad() < arb("1e-19"), value
    print(
        json.dumps(
            {
                "log_abs_c_plus": value.str(65),
                "frobenius_order": N,
                "matching_a": MATCH,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    calculate()
