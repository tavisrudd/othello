#!/usr/bin/env python3
"""local.py: local monodromy of the torsor at the four singular fibres t = 0, oo, -27, 5:
fixed-point fractions and the Riemann-Hurwitz bound for the curve of sections over the j-line
(exact, standard library only).

Inputs: the linear parts of the local monodromy tuple,
  g_0 = [[1,1],[0,1]], g_inf = [[1,0],[-3,1]], g_-27 = [[-1,1],[-3,2]], g_5 = -1, all in SL_2(F_7),
acting on V = Sym^5 F_7^2 (det^-2 is trivial on SL_2).  An affine map u(v) = g v + b of V is
conjugate to g when b lies in (g-1)V; when g has no eigenvalue 1 that is every b.

Checks (each asserted):
  R1  For each point, enumerate all 7^6 vectors and the orbit lengths of u (for t = 0 and t = oo
      both translation classes: b = 0 and one b outside (g-1)V).  The number of orbits equals the
      Burnside count (16813 / 16807, 58825, 19625).
  R2  The fraction f of points of V not in an orbit of maximal length n:
      t = 0 and t = oo: at most 7 / 7^6 = 7^-5 (n = 7); t = -27: 49 / 7^6 = 7^-4 (n = 6);
      t = 5: 1 / 7^6 = 7^-6 (n = 2).  Cross-check 19625 = (7^6 + 1 + 49 + 1 + 49 + 1) / 6.
  R3  The bound 2g - 2 >= beta D with
      beta = (6/7)(1 - 7^-5) + (5/6)(1 - 7^-4) + (1/2)(1 - 7^-6) - 2, an exact rational;
      beta > 0.190; with D >= 7^6 this gives g >= 11182.
Run: python3 local.py   (prints one line per result)
"""
from fractions import Fraction
from math import comb, ceil

P = 7
DIM = 6
NV = P ** DIM


def sym5(g):
    """Matrix of Sym^5 g on the basis x^(5-i) y^i, i = 0..5, mod 7 (x -> a x + c y, y -> b x + d y)."""
    (a, b), (c, d) = g
    # g acts on column vectors; the image of x is a x + c y, of y is b x + d y.
    m = [[0] * DIM for _ in range(DIM)]
    for i in range(DIM):
        # (a x + c y)^(5-i) (b x + d y)^i, coefficient of x^(5-k) y^k goes to row k, column i
        poly = [0] * DIM
        for r in range(5 - i + 1):
            cr = comb(5 - i, r) * pow(a, 5 - i - r) * pow(c, r)
            for s in range(i + 1):
                cs = comb(i, s) * pow(b, i - s) * pow(d, s)
                poly[r + s] += cr * cs
        for k in range(DIM):
            m[k][i] = poly[k] % P
    return m


def matvec(m, v):
    return tuple(sum(m[k][i] * v[i] for i in range(DIM)) % P for k in range(DIM))


def matmul(m1, m2):
    return [[sum(m1[i][k] * m2[k][j] for k in range(DIM)) % P for j in range(DIM)] for i in range(DIM)]


def rank(m):
    m = [row[:] for row in m]
    r = 0
    for col in range(DIM):
        piv = next((i for i in range(r, DIM) if m[i][col] % P), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = pow(m[r][col], P - 2, P)
        m[r] = [x * inv % P for x in m[r]]
        for i in range(DIM):
            if i != r and m[i][col]:
                f = m[i][col]
                m[i] = [(x - f * y) % P for x, y in zip(m[i], m[r])]
        r += 1
    return r


def vectors():
    for n in range(NV):
        v = []
        for _ in range(DIM):
            v.append(n % P)
            n //= P
        yield tuple(v)


def orbit_lengths(m, b):
    """Orbit-length histogram of u(v) = m v + b on V."""
    seen = set()
    hist = {}
    for v in vectors():
        if v in seen:
            continue
        orbit = [v]
        seen.add(v)
        w = tuple((x + y) % P for x, y in zip(matvec(m, v), b))
        while w != v:
            orbit.append(w)
            seen.add(w)
            w = tuple((x + y) % P for x, y in zip(matvec(m, w), b))
        hist[len(orbit)] = hist.get(len(orbit), 0) + 1
    return dict(sorted(hist.items()))


def image_basis_complement(m):
    """A basis vector not in the image of m - 1 (exists when m has eigenvalue 1)."""
    mm1 = [[(m[i][j] - (1 if i == j else 0)) % P for j in range(DIM)] for i in range(DIM)]
    r = rank(mm1)
    for k in range(DIM):
        e = [0] * DIM
        e[k] = 1
        aug = [mm1[i] + [e[i]] for i in range(DIM)]
        # rank of [mm1 | e] as a 6 x 7 matrix: transpose trick via column count
        cols = [[aug[i][j] for i in range(DIM)] for j in range(DIM + 1)]
        if rank_rows(cols) > r:
            return tuple(e)
    raise AssertionError("m - 1 surjective")


def rank_rows(rows):
    rows = [row[:] for row in rows]
    r = 0
    ncol = len(rows[0])
    for col in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][col] % P), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][col], P - 2, P)
        rows[r] = [x * inv % P for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col]:
                f = rows[i][col]
                rows[i] = [(x - f * y) % P for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def main():
    tup = {
        "t=0": [[1, 1], [0, 1]],
        "t=oo": [[1, 0], [-3 % P, 1]],
        "t=-27": [[-1 % P, 1], [-3 % P, 2]],
        "t=5": [[-1 % P, 0], [0, -1 % P]],
    }
    burnside = {"t=0": {16813, 16807}, "t=oo": {16813, 16807}, "t=-27": {19625}, "t=5": {58825}}
    zero = (0,) * DIM
    frac = {}
    for name, g in tup.items():
        m = sym5(g)
        # order of m and kernel dimensions of m^k - 1
        k, mk, dims = 1, m, []
        while True:
            dims.append(DIM - rank([[(mk[i][j] - (1 if i == j else 0)) % P for j in range(DIM)]
                                    for i in range(DIM)]))
            if dims[-1] == DIM:
                break
            mk = matmul(mk, m)
            k += 1
        n = k
        bs = [zero] if dims[0] == 0 else [zero, image_basis_complement(m)]
        worst = Fraction(0)
        for b in bs:
            hist = orbit_lengths(m, b)
            norb = sum(hist.values())
            assert norb in burnside[name], (name, norb)
            short = sum(L * c for L, c in hist.items() if L != n)
            assert max(hist) == n
            worst = max(worst, Fraction(short, NV))
            print(f"R1 ok {name}: order {n}, dim ker(g^k - 1) for k = 1..{n}: {dims}; "
                  f"translation {'0' if b == zero else 'outside (g-1)V'}: orbit lengths {hist}, "
                  f"{norb} orbits (Burnside count)")
        frac[name] = (n, worst)
        print(f"R2 ok {name}: fraction of points outside orbits of length {n} at most {worst}")
    assert frac["t=0"] == (7, Fraction(1, 7 ** 5)) and frac["t=oo"] == (7, Fraction(1, 7 ** 5))
    assert frac["t=-27"] == (6, Fraction(1, 7 ** 4)) and frac["t=5"] == (2, Fraction(1, 7 ** 6))
    assert Fraction(7 ** 6 + 1 + 49 + 1 + 49 + 1, 6) == 19625
    print("R2 ok fractions 7^-5 (t = 0, oo), 7^-4 (t = -27), 7^-6 (t = 5); "
          "19625 = (7^6 + 1 + 49 + 1 + 49 + 1)/6")
    # R3: j = oo uses the w = 0 coordinate (t = 0 class, n = 7); j = 0 the w = -27 coordinate
    # (n = 6); j = 16384/5 the w = 5 coordinate (n = 2).  Contribution at a point >= (1 - 1/n)(1 - f) D.
    beta = Fraction(-2)
    for name in ["t=0", "t=-27", "t=5"]:
        n, f = frac[name]
        beta += (1 - Fraction(1, n)) * (1 - f)
    assert beta > Fraction(190, 1000)
    D = 7 ** 6
    gmin = ceil(beta * D / 2 + 1)
    print(f"R3 ok beta = {beta} = {float(beta):.6f} > 0.190; with D >= 7^6: 2g - 2 >= {float(beta * D):.1f}, "
          f"g >= {gmin}")
    print("done")


if __name__ == "__main__":
    main()
