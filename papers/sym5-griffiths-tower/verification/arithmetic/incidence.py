#!/usr/bin/env python3
"""Symbolic identities of the incidence construction, as identities of rational functions.

Exact polynomial arithmetic over Q in the Python standard library.  All quantities
are written over Q(theta) with denominators theta^i m^j, m = theta^2 + 3 theta + 9,
and every identity is checked by expanding both sides over a common denominator, so
it holds as an identity of rational functions.  The marking enters through
s = (theta + 6)/theta, the inverse of theta = 6/(s-1), which identifies Q(s) with
Q(theta); the inverses of s - 1 and s^2 + 3 are checked, not assumed.
Identities certified:
  m                 m = 9 (s^2+3)/(s-1)^2;
  phi_leading       the leading coefficient of Phi_s is
                    theta (theta^3+3 theta^2-27 theta-54)/m^3
                    = -4 s (s-1)^2 (s^2-5) / (9 (s^2+3)^3);
  phi_constant      Phi_s(0) = 4 s (s-1)^2 (s^2-5) / (9 (s^2+3)^3);
  phi_discriminant  disc Phi_s = (s-1)^8 (s^2-5)^4 (s^2+27)^2 / (6^8 (s^2+3)^6);
  residual_conic    over the point of Q_0 with L_z = 1 and u = theta x, the cubic
                    p_3 + theta g_3 restricted to the plane lambda (a,b,x) + (y,z)
                    is 2 lambda ((z+u y)^2 - Phi_s(u^2) lambda^2);
  rho_on_root_curve rho_s(u,r) = (k^2 (c_3 u^2 + c_2/3), k^3 c_3 r) lies on R_t
                    whenever r^2 = Phi_s(u^2), with k = 18 (s^2+3)/(s-1), t = s^2;
  kappa             the model identities kappa_w : R_w -> E_{-11}, (x,y) -> (x/c^2, y/c^3)
                    with c = -21/11 and w = -729/11, and kappa_0 : E_{-11} -> E,
                    (x,y) -> ((x+192)/24^2, y/24^3), E : y^2 = x^3 - x^2 - 77x + 289,
                    in exact rational arithmetic.
"""
import argparse
from fractions import Fraction
import itertools
import json
from pathlib import Path

VARS = ("th", "v", "u", "lam", "y", "z")


class P:
    """Polynomial over Q: dict from exponent tuples (indexed by VARS) to Fractions."""

    def __init__(self, terms=None):
        self.t = {k: Fraction(c) for k, c in (terms or {}).items() if c}

    @staticmethod
    def const(c):
        return P({(0,) * len(VARS): c})

    @staticmethod
    def var(name):
        e = [0] * len(VARS)
        e[VARS.index(name)] = 1
        return P({tuple(e): 1})

    def __add__(self, o):
        o = lift(o)
        r = dict(self.t)
        for k, c in o.t.items():
            r[k] = r.get(k, 0) + c
        return P(r)

    __radd__ = __add__

    def __neg__(self):
        return P({k: -c for k, c in self.t.items()})

    def __sub__(self, o):
        return self + (-lift(o))

    def __rsub__(self, o):
        return lift(o) - self

    def __mul__(self, o):
        o = lift(o)
        r = {}
        for (k1, c1), (k2, c2) in itertools.product(self.t.items(), o.t.items()):
            k = tuple(a + b for a, b in zip(k1, k2))
            r[k] = r.get(k, 0) + c1 * c2
        return P(r)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = P.const(1)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        return self.t == lift(o).t


def lift(x):
    return x if isinstance(x, (P, R)) else P.const(x)


class R:
    """N / (theta^i m^j) with m = theta^2 + 3 theta + 9; theta and m are nonzero polynomials,
    so equality after bringing both sides to common exponents is equality of rational
    functions."""

    def __init__(self, n, i=0, j=0):
        self.n, self.i, self.j = lift(n), i, j

    def _at(self, i, j):
        return self.n * TH ** (i - self.i) * M ** (j - self.j)

    def __add__(self, o):
        o = rlift(o)
        i, j = max(self.i, o.i), max(self.j, o.j)
        return R(self._at(i, j) + o._at(i, j), i, j)

    __radd__ = __add__

    def __neg__(self):
        return R(-self.n, self.i, self.j)

    def __sub__(self, o):
        return self + (-rlift(o))

    def __rsub__(self, o):
        return rlift(o) - self

    def __mul__(self, o):
        o = rlift(o)
        return R(self.n * o.n, self.i + o.i, self.j + o.j)

    __rmul__ = __mul__

    def __truediv__(self, c):
        """Division by a nonzero rational constant only."""
        return R(self.n * P.const(Fraction(1) / Fraction(c)), self.i, self.j)

    def over_theta(self, k=1):
        return R(self.n, self.i + k, self.j)

    def over_m(self, k=1):
        return R(self.n, self.i, self.j + k)

    def __pow__(self, n):
        return R(self.n ** n, self.i * n, self.j * n)

    def __eq__(self, o):
        o = rlift(o)
        i, j = max(self.i, o.i), max(self.j, o.j)
        return self._at(i, j) == o._at(i, j)


TH = P.var("th")
M = TH * TH + 3 * TH + 9


def rlift(x):
    return x if isinstance(x, R) else R(lift(x))


def phi_parts(th, v):
    """A(v), B(v) and Phi_s(v) of the incidence construction over Q(theta)."""
    a = (-3 * v - th - 3).over_m()
    b = ((th + 3) * v + th).over_m()
    pab = th * (a ** 3 + a * a * b - 2 * a * b * b - b ** 3) - 3 * a * b * (a + b)
    return a, b, -pab - ((3 * a - th * b) * v).over_theta(2)


def coefficients(th):
    """c_3, c_2, c_1, c_0 of Phi_s, by evaluation at v = 0, 1, -1, 2 and interpolation;
    the identity phi_is_cubic below confirms the result."""
    f0, f1, fm1, f2 = (phi_parts(th, R(x))[2] for x in (0, 1, -1, 2))
    c0 = f0
    c2 = (f1 + fm1) / 2 - c0
    odd = (f1 - fm1) / 2
    c3 = ((f2 - c0 - 4 * c2) / 2 - odd) / 3
    return c3, c2, odd - c3, c0


def a5_orbit():
    """The A_5 = PSL_2(F_5)-orbit of {inf, 0, 1} on 3-subsets of P^1(F_5)."""
    def mob(mat, q):
        a, b, c, d = mat
        if q == "inf":
            return "inf" if c % 5 == 0 else a * pow(c, -1, 5) % 5
        den = (c * q + d) % 5
        return "inf" if den == 0 else (a * q + b) * pow(den, -1, 5) % 5
    mats = [m for m in itertools.product(range(5), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 5 == 1]
    return sorted({tuple(sorted(str(mob(mt, q)) for q in ("inf", 0, 1))) for mt in mats})


def models(t):
    """Short Weierstrass coefficients of the root and quotient models at a rational t."""
    t = Fraction(t)
    d = t - 5
    root = (-27 * d * d * (t + 3) * (t + 27), 54 * d ** 3 * (t + 27) * (t * t + 18 * t - 27))
    quot = (-27 * d * d * (t + 27) * (t + 243), 54 * d ** 3 * (t + 27) * (t * t - 486 * t - 19683))
    return root, quot


def kappa():
    (ar, br), _ = models(Fraction(-729, 11))
    _, (aq, bq) = models(-11)
    c = Fraction(-21, 11)
    first = ar / c ** 4 == aq and br / c ** 6 == bq
    # y'^2 = ((24^2 x' - 192)^3 + aq (24^2 x' - 192) + bq) / 24^6, expanded in x'.
    h, e = Fraction(24 ** 2), Fraction(-192)
    cubic = [e ** 3 + aq * e + bq, 3 * h * e * e + aq * h, 3 * h * h * e, h ** 3]
    second = [x / 24 ** 6 for x in cubic] == [289, -77, -1, 1]
    return first and second


def certificate():
    th = R(TH)
    v = R(P.var("v"))
    m = R(M)
    s = (th + 6).over_theta()
    inv_s1 = th / 6                                   # 1/(s-1)
    inv_s2p3 = (th * th / 4).over_m()                 # 1/(s^2+3)
    out = {"inverses": (s - 1) * inv_s1 == 1 and (s * s + 3) * inv_s2p3 == 1,
           "theta": th == 6 * inv_s1,
           "m": m == 9 * (s * s + 3) * inv_s1 ** 2}

    c3, c2, c1, c0 = coefficients(th)
    phi_v = phi_parts(th, v)[2]
    out["phi_is_cubic"] = phi_v == c3 * v ** 3 + c2 * v * v + c1 * v + c0
    target = -4 * s * (s - 1) ** 2 * (s * s - 5) * inv_s2p3 ** 3 / 9
    out["phi_leading"] = (c3 == target and
                          c3 == (th * (th ** 3 + 3 * th * th - 27 * th - 54)).over_m(3))
    out["phi_constant"] = c0 == -target
    disc = (18 * c3 * c2 * c1 * c0 - 4 * c2 ** 3 * c0 + c2 * c2 * c1 * c1
            - 4 * c3 * c1 ** 3 - 27 * c3 * c3 * c0 * c0)
    out["phi_discriminant"] = disc == ((s - 1) ** 8 * (s * s - 5) ** 4 * (s * s + 27) ** 2
                                       * inv_s2p3 ** 6 / 6 ** 8)

    # Root curve R_t, t = s^2, and rho_s.
    t = s * s
    d = t - 5
    ar = -27 * d * d * (t + 3) * (t + 27)
    br = 54 * d ** 3 * (t + 27) * (t * t + 18 * t - 27)
    k = 18 * (s * s + 3) * inv_s1
    x = k * k * (c3 * v + c2 / 3)
    y2 = k ** 6 * c3 * c3 * phi_v  # Y^2 for Y = k^3 c_3 r with r^2 = Phi_s(v), v = u^2
    out["rho_on_root_curve"] = y2 == x ** 3 + ar * x + br

    # Residual conic over the point of Q_0 with L_z = 1, L_y = u^2, x = u/theta.
    u, lam, yy, zz = (R(P.var(n)) for n in ("u", "lam", "y", "z"))
    a, b, phi_u = phi_parts(th, u * u)
    xx = u.over_theta()
    out["Q0_point"] = (th * a + (th + 3) * b == u * u and -(th + 3) * a - 3 * b == 1
                       and (th * a + (th + 3) * b) * (-(th + 3) * a - 3 * b) == th * th * xx * xx)
    pa, pb, px = lam * a, lam * b, lam * xx
    coords = {"inf": pa + px, "0": pa - px, "1": pb + yy, "4": pb - yy,
              "2": -pa - pb + zz, "3": -pa - pb - zz}
    p3 = R(0)
    for c in coords.values():
        p3 = p3 + c ** 3
    g3 = R(0)
    orbit = a5_orbit()
    for triple in orbit:
        g3 = g3 + coords[triple[0]] * coords[triple[1]] * coords[triple[2]]
    out["residual_conic"] = p3 + th * g3 == 2 * lam * ((zz + u * yy) ** 2 - phi_u * lam * lam)
    out["orbit_size"] = len(orbit)
    out["kappa"] = kappa()
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    cert = certificate()
    if cert.pop("orbit_size") != 10 or not all(value is True for value in cert.values()):
        raise SystemExit("Incidence identity failed: " + json.dumps(cert, sort_keys=True))
    cert["orbit_size"] = 10
    result = json.dumps(cert, indent=1, sort_keys=True) + "\n"
    if args.check:
        if result != Path(__file__).with_suffix(".json").read_text():
            raise SystemExit("Incidence certificate mismatch")
        print("Incidence certificate verified")
    else:
        print(result, end="")
