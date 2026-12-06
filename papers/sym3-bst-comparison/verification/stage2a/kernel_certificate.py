"""C1354 Stage 2a, Task 1: certified (ball-arithmetic) monodromy system for the
BST Sym^3 source on the a-line.

Rigorous version of the Stage 1 pilot.  Every quantity is an arb/acb ball
(python-flint); Taylor tails are bounded by Cauchy estimates on discs of twice
the step radius (the same scheme as the heights note's verification/green
periods.py, adapted to this family).

Family (BST (4.1) rescaled): Y^2 = X^3 + A2 X^2 + A4 X, A2 = 2a(a-2),
A4 = (a-2)^2 (a+2)^2.  Gauss-Manin on (dX/Y, X dX/Y), verified exactly in
exact_checks.py:
    d/da Y = (1/D) [[-3a(a+2), 1], [-(a-2)^2(a+2)^2, 3a(a+2)]] Y,
    D = 4 (a-2)(a+1)(a+2).
Columns of Y: periods on two integral cycles (twice the integrals between
real roots at the base point a0 = -3/2).

Outputs, all certified:
  (1) integer monodromies at -2, -1, 2;
  (2) a 6x6 minor of the imaginary-part (twist 2) system in the columns
      (c0, c1, b1..b4) is invertible, so the 12x7 system has rank >= 6 and
      its kernel has dimension <= 1, and any kernel vector has c2 != 0;
  (3) the enclosure of the kernel ratios (c0/c2, c1/c2) when c2 = 1, from
      that minor, contains (17/2, 29/4) with the printed radius;
  (4) the real-part (twist 3) control system has rank 7 (a 7x7 minor is
      invertible), so it has no kernel;
  (5) Tate integrality: for g0 = (4a^2+29a+34)/(a-2), the real loop cocycle
      minus the coboundary fixed at the loop around 2, divided by 4 pi^2,
      is enclosed by balls containing the printed integers.

Replay: uv run -q --with python-flint==0.9.0 python kernel_certificate.py
"""
import itertools
from math import comb

from flint import acb, acb_series, arb, arb_mat, ctx

ctx.prec = 700
ctx.cap = 600  # series cap must exceed ORDER (python-flint default is small)
ORDER = 330
I = acb(0, 1)
POLES = [acb(-2), acb(-1), acb(2)]


def poly_mul(p, q):
    r = [acb(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def lin(c, h, shift):
    """Coefficients in t of (c + h t - shift)."""
    return [c - shift, h]


def connection(c, h):
    """Denominator D(t) and numerator entries (times h) as coefficient lists in t."""
    am2, ap1, ap2 = lin(c, h, 2), lin(c, h, -1), lin(c, h, -2)
    a = [c, h]
    D = [4 * x for x in poly_mul(poly_mul(am2, ap1), ap2)]
    p11 = [-3 * x for x in poly_mul(a, ap2)]
    p12 = [acb(1)]
    sq = poly_mul(am2, ap2)
    p21 = [-x for x in poly_mul(sq, sq)]
    p22 = [3 * x for x in poly_mul(a, ap2)]
    A = [[[h * x for x in p11], [h * x for x in p12]],
         [[h * x for x in p21], [h * x for x in p22]]]
    return D, A


def mag(z):
    return abs(z).abs_upper()


def coeff_sum_bound(poly, R):
    return sum((mag(x) * arb(R) ** k for k, x in enumerate(poly)), arb(0))


def add_err(z, e):
    e = arb(0, e.abs_upper())
    return z + acb(e, e)


def advance(c, h, Y0, sources):
    """Transport Y over a -> a + h and integrate sources(a) * w(a) da."""
    D, A = connection(c, h)
    ser = [[[Y0[r][j]] for j in range(2)] for r in range(2)]
    for n in range(ORDER - 1):
        for j in range(2):
            new = []
            for r in range(2):
                tot = acb(0)
                for s in range(2):
                    poly = A[r][s]
                    for k in range(min(n, len(poly) - 1) + 1):
                        tot += poly[k] * ser[s][j][n - k]
                for k in range(1, min(n + 1, len(D) - 1) + 1):
                    tot -= D[k] * (n - k + 1) * ser[r][j][n - k + 1]
                new.append(tot / ((n + 1) * D[0]))
            for r in range(2):
                ser[r][j].append(new[r])
    R = 2
    delta = mag(h) * R
    gaps = [abs(c - p).abs_lower() - delta for p in POLES]
    assert all(g > 0 for g in gaps)
    Dlow = 4 * gaps[0] * gaps[1] * gaps[2]
    B = max(coeff_sum_bound(A[r][0], R) + coeff_sum_bound(A[r][1], R) for r in range(2)) / Dlow
    init = max(mag(Y0[r][0]) + mag(Y0[r][1]) for r in range(2))
    V = init * (R * B).exp()
    tail = 2 * arb(2) ** (-ORDER)
    Y1 = [[add_err(sum(ser[r][j], acb(0)), V * tail) for j in range(2)] for r in range(2)]
    # integrals
    p = acb_series(ser[0][0], prec=ORDER)
    q = acb_series(ser[0][1], prec=ORDER)
    w = [p ** 3, p ** 2 * q, p * q ** 2, q ** 3]
    aser = acb_series([c, h], prec=ORDER)
    inv = h / acb_series([c - 2, h], prec=ORDER)
    out = []
    for k in sources:
        src = inv * aser ** k
        Sk = (mag(c) + delta) ** k / gaps[2]
        M = mag(h) * Sk * V ** 3
        row = []
        for wj in w:
            f = src * wj
            row.append(add_err(sum((v / (n + 1) for n, v in enumerate(f.coeffs())), acb(0)), 2 * M * arb(2) ** (-ORDER)))
        out.append(row)
    return Y1, out


def integrate(vertices, Y0, sources):
    Y = Y0
    tot = [[acb(0)] * 4 for _ in sources]
    steps = 0
    todo = [(vertices[i], vertices[i + 1]) for i in range(len(vertices) - 1)][::-1]
    while todo:
        s, e = todo.pop()
        h = e - s
        dist = min(abs(s - p).abs_lower() for p in POLES)
        if mag(h) * 4 > dist:
            m = (s + e) / 2
            todo.extend([(m, e), (s, m)])
            continue
        Y, loc = advance(s, h, Y, sources)
        tot = [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(tot, loc)]
        steps += 1
    return Y, tot, steps


def initial_periods():
    s2 = arb(2).sqrt()
    e1, e2, e3 = arb(0), (-21 + 14 * s2) / 4, (-21 - 14 * s2) / 4
    d = (e1 - e3).sqrt()
    m = acb((e2 - e3) / (e1 - e3))
    K, E = m.elliptic_k(), m.elliptic_e()
    Kp, Ep = (1 - m).elliptic_k(), (1 - m).elliptic_e()
    pw = 4 * K / d
    qw = 4 * I * Kp / d
    pe = 4 / d * (e1 * K - (e1 - e3) * E)
    qe = 4 * I / d * (e3 * Kp + (e1 - e3) * Ep)
    return [[pw, qw], [pe, qe]]


def sym3(M):
    """N with w_end = N w_start for w = (p^3, p^2 q, p q^2, q^3), (p,q) -> (p,q)M."""
    # p' = p M00 + q M10, q' = p M01 + q M11 ; expand monomials p'^(3-i) q'^i
    N = [[0] * 4 for _ in range(4)]
    for i in range(4):
        for a_ in range(3 - i + 1):
            for b_ in range(i + 1):
                coef = comb(3 - i, a_) * comb(i, b_) * M[0][0] ** (3 - i - a_) * M[1][0] ** a_ \
                    * M[0][1] ** (i - b_) * M[1][1] ** b_
                # p-degree: (3-i-a_) + (i-b_)
                pdeg = (3 - i - a_) + (i - b_)
                N[i][3 - pdeg] += coef
    return N


def loop_vertices(name):
    a0 = acb(-3) / 2
    h = acb(1) / 2
    if name == "-2":
        return [a0, a0 + I * h, a0 - 1 + I * h, a0 - 1 - I * h, a0 - I * h, a0]
    if name == "-1":
        return [a0, a0 - I * h, a0 + 1 - I * h, a0 + 1 + I * h, a0 + I * h, a0]
    stem = [a0, a0 + 3 * I * h, acb(2) + 3 * I * h, acb(2) + I * h]
    sq = [acb(2) + I * h, acb(3) / 2 + I * h, acb(3) / 2 - I * h, acb(5) / 2 - I * h, acb(5) / 2 + I * h, acb(2) + I * h]
    return stem + sq[1:] + stem[::-1][1:]


def main():
    Y0 = initial_periods()
    print("initial periods p, q:", Y0[0][0].str(20), Y0[0][1].str(20))
    det = Y0[0][0] * Y0[1][1] - Y0[0][1] * Y0[1][0]
    inv = [[Y0[1][1] / det, -Y0[0][1] / det], [-Y0[1][0] / det, Y0[0][0] / det]]
    sources = [0, 1, 2]
    data = {}
    for name in ("-2", "-1", "2"):
        Y1, J, steps = integrate(loop_vertices(name), Y0, sources)
        Mg = [[sum((inv[i][k] * Y1[k][j] for k in range(2)), acb(0)) for j in range(2)] for i in range(2)]
        Mint = []
        for row in Mg:
            r = []
            for x in row:
                z = x.real.unique_fmpz()
                assert z is not None and x.imag.contains(0), x
                r.append(int(z))
            Mint.append(r)
        assert Mint[0][0] * Mint[1][1] - Mint[0][1] * Mint[1][0] == 1
        N = sym3(Mint)
        data[name] = (N, J)
        radius = max(mag(x).mid() for x in itertools.chain.from_iterable(row for row in Mg))
        print(f"loop {name}: steps {steps}, monodromy {Mint}")

    def system(part):
        rows = []
        for name in ("-2", "-1", "2"):
            N, J = data[name]
            for j in range(4):
                vals = [getattr(J[k][j], part) for k in range(3)]
                rows.append(vals + [arb(-(N[j][l] - (j == l))) for l in range(4)])
        return rows

    A = system("imag")
    # Columns: 0,1,2 = c0,c1,c2 ; 3..6 = b1..b4.  Fix c2 = 1.
    cols = [0, 1, 3, 4, 5, 6]
    found = None
    for rows in itertools.combinations(range(12), 6):
        M6 = arb_mat([[A[r][c] for c in cols] for r in rows])
        d = M6.det()
        if not d.contains(0):
            rhs = arb_mat([[-A[r][2]] for r in rows])
            try:
                sol = M6.solve(rhs)
            except ZeroDivisionError:
                continue
            found = (rows, d, sol)
            break
    assert found is not None
    rows, d, sol = found
    print("twist-2 system: invertible 6x6 minor on rows", rows, "det", d.str(10))
    c0, c1 = sol[0, 0], sol[1, 0]
    print("kernel ratio c0/c2 enclosure:", c0.str(40))
    print("kernel ratio c1/c2 enclosure:", c1.str(40))
    print("contains 17/2:", c0.contains(arb(17) / 2), " contains 29/4:", c1.contains(arb(29) / 4))
    print("|c0/c2 - 17/2| <=", (c0 - arb(17) / 2).abs_upper().str(5),
          " |c1/c2 - 29/4| <=", (c1 - arb(29) / 4).abs_upper().str(5))
    # Consistency of the remaining rows at the solution (necessary condition only).
    vec = [c0, c1, arb(1)] + [sol[i, 0] for i in range(2, 6)]
    vec = [vec[0], vec[1], vec[2], vec[3], vec[4], vec[5], vec[6]]
    worst = max((abs(sum((A[r][c] * vec[c] for c in range(7)), arb(0))).upper() for r in range(12)), key=float)
    print("max residual over all 12 rows at the enclosed vector:", arb(worst).str(5))

    B = system("real")
    best = None
    for rows7 in itertools.combinations(range(12), 7):
        d7 = arb_mat([[B[r][c] for c in range(7)] for r in rows7]).det()
        if not d7.contains(0):
            best = (rows7, d7)
            break
    assert best is not None
    print("twist-3 control: invertible 7x7 minor on rows", best[0], "det", best[1].str(10), "(no kernel)")

    # Tate integrality for g0 = 34 g_0 + 29 g_1 + 4 g_2.
    coef = [34, 29, 4]
    re = {name: [sum((coef[k] * data[name][1][k][j].real for k in range(3)), arb(0)) for j in range(4)]
          for name in data}
    a_vec = [-x / 2 for x in re["2"]]  # (N_2 - I) = -2 I
    fourpi2 = 4 * arb.pi() ** 2
    for name in ("-1", "-2"):
        N = data[name][0]
        dvec = [(re[name][j] - sum((arb(N[j][l] - (j == l)) * a_vec[l] for l in range(4)), arb(0))) / fourpi2
                for j in range(4)]
        ints = [x.unique_fmpz() for x in dvec]
        rad = max(float((x - x.mid()).abs_upper()) for x in dvec)
        print(f"Tate cocycle loop {name}: integers {[int(z) if z is not None else None for z in ints]}, ball radius <= {rad:.2e}")


if __name__ == "__main__":
    main()
