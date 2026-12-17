"""Lift the unique simple common place of D+3E modulo 13 to precision 169."""

from flint import nmod_poly as Poly

from even import psi


def lift(modulus, x0, y0, z0, j, ratio=False, full=False):
    q = 13

    def up(x):
        return Poly([int(c) for c in x], 169)

    h = up(modulus)

    def inv(u):
        r = u.pow_mod(q**14 - 2, h)
        r = r * (2 - u * r) % h
        assert r * u % h == 1
        return r

    def fix(a, f):
        a = up(a.to_list())
        b = (a - f(a) * inv(f.derivative()(a) % h)) % h
        assert f(b) % h == 0
        return b

    t = Poly([0, 1], 169)
    z = fix(z0, t**29 - 1)
    x = fix(x0, Poly([int(c % 169) for c in psi(29)], 169)(t - 19))
    g = (x**3 - x * x - 77 * x + 289) % h
    y = up(y0.to_list())
    y = (y - (y * y - g) * inv(2 * y)) % h
    assert y * y % h == g
    a, b = x, y
    pts = {1: (x, y)}
    for k in range(2, 29):
        s = (
            (3 * x * x - 2 * x - 77) * inv(2 * y) if k == 2 else (b - y) * inv(a - x)
        ) % h
        a = (s * s + 1 - a - x) % h
        b = (s * (x - a) - y) % h
        pts[k] = a, b
    assert pts[28] == (x, -y)
    ds = [t * 0 for _ in range(14)]
    e = t * 0
    alt = [t * 0 for _ in range(14 if full else 1)]
    for u in range(1, 29):
        k = pow(u, -5, 29)
        a, b = pts[k]
        c, d = pts[2 * k % 29]
        slope = (b - d) * inv(a - c) % h
        for i in range(14):
            ds[i] += z.pow_mod(u * pow(2, 19 * (j + i), 29) % 29, h) * slope
        factor = z.pow_mod(u * pow(2, 19 * j, 29) % 29, h) - 1
        e += factor * (a - c) ** 3
        if ratio:
            val = (a - 19) * inv(a - c) % h
            for i in range(len(alt)):
                alt[i] += (z.pow_mod(u * pow(2, 19 * (j + i), 29) % 29, h) - 1) * val
    denom = inv(e % h)
    rr = [v * denom % h for v in ds + (alt if ratio else [e])]
    assert all(v.degree() <= 0 for v in rr)
    return [int(v[0]) for v in rr]
