"""Sibling sign: exact checks of the closed form and the data at 23 and 653.

Run with no argument to print the certificate (canonical JSON) to stdout, or
with --check to compare a fresh computation with sibling.json byte for byte.
Standard-library Python, exact integer and rational arithmetic only.

Conventions (those of the manuscript). Short Weierstrass models
y^2 = x^3 + A x + B; trace a = q + 1 - #points over F_q, computed as
-sum_x chi(x^3 + A x + B) with chi the quadratic character of F_q. The root
model R_x and the quotient model E_x are
  R_x: A = -27 d^2 (x+3)(x+27),   B = 54 d^3 (x+27)(x^2+18x-27),
  E_x: A = -27 d^2 (x+27)(x+243), B = 54 d^3 (x+27)(x^2-486x-19683),
d = x - 5; J_3(x) = (x+27)(x+3)^3/x, J_1(x) = (x+27)(x+243)^3/x^3,
Q_J(X) = (X+27)(X+243)^3 - J X^3, delta(x) = -2(x-5)(x^2-486x-19683)/(x+243)
(the ratio B/A of E_x), J_1(5) = 2^14 31^3 / 5^3.

Part 1 checks the polynomial identities behind the closed form.
Part 2 checks, for every prime 7 <= p <= BOUND and every J in F_p with
J not in {0, 1728, J_1(5)} for which Q_J has exactly two roots x1, x2 in F_p,
at a root s of Q_J outside F_p:
  a_{p^2}(R_s) = (5 J (J - J_1(5)) / p) * chi_p(delta(x1) delta(x2)) * (a^2 - 2p),
where a^2 = a(R_x1)^2 = a(R_x2)^2, and chi_p(delta(x1) delta(x2)) equals the
sign of a(R_x1) a(R_x2) whenever a != 0.
At p = 7 no J satisfies these conditions, so that row records zero cases.
Part 3 records the cycle data at 23 and the failure of the sibling condition
at 653 for the residues of w = -729/11 and of -11, and tabulates around both
cycles of period 20 at 653, for every residue x with predecessor u: the two
factors of the sibling sign, the direct sibling count over F_{p^2} (checked
against the closed form), whether condition (5) holds, whether x is a square,
and whether Frobenius on Sym^5 T_7(-2) mod 7 has eigenvalue 1 (a necessary
condition for a nonzero class in H^1(F_p, T_7) mod 7). Conditions (2) and (4)
of a certificate are not tested.
"""
from fractions import Fraction
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BOUND = 199
J15 = Fraction(2 ** 14 * 31 ** 3, 5 ** 3)  # J_1(5)


# ---------- Part 1: identities over Q and Q(sqrt 3) ----------
def q_poly(j, x):
    return (x + 27) * (x + 243) ** 3 - j * x ** 3


def j1(x):
    return (x + 27) * (x + 243) ** 3 / x ** 3


def identities():
    out = {}
    js = [Fraction(n, 7) for n in range(-5, 6) if n] + [Fraction(1729), J15 + 1]
    out["Q_J(-243) = 3^15 J"] = all(q_poly(j, Fraction(-243)) == 3 ** 15 * j for j in js)
    out["Q_J(5) = -5^3 (J - J_1(5))"] = all(q_poly(j, Fraction(5)) == -125 * (j - J15) for j in js)
    # roots of X^2 - 486 X - 19683 are 243 +- 162 sqrt(3); work in Q(sqrt 3) as pairs (u, v) = u + v sqrt 3
    def m(a, b):
        return (a[0] * b[0] + 3 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def qr(j, r):
        x3 = m(m(r, r), r)
        s1 = (r[0] + 27, r[1])
        s2 = (r[0] + 243, r[1])
        first = m(s1, m(s2, m(s2, s2)))
        return (first[0] - j * x3[0], first[1] - j * x3[1])

    ok = True
    for j in js:
        prod = m(qr(j, (Fraction(243), Fraction(162))), qr(j, (Fraction(243), Fraction(-162))))
        ok &= prod == (-(3 ** 27) * (j - 1728) ** 2, 0)
    out["Q_J(r1) Q_J(r2) = -3^27 (J - 1728)^2"] = ok
    xs = [Fraction(n, 3) for n in range(-20, 21) if n]
    out["J_1(x) - 1728 = (x^2-486x-19683)^2 / x^3"] = all(
        j1(x) - 1728 == (x * x - 486 * x - 19683) ** 2 / x ** 3 for x in xs)
    out["J_1(5) = 2^14 31^3 / 5^3"] = j1(Fraction(5)) == J15
    xs = [x for x in xs if x not in (5, -27, -243)]
    out["B/A of E_x = delta(x)"] = all(
        Fraction(54 * (x - 5) ** 3 * (x + 27) * (x * x - 486 * x - 19683),
                 -27 * (x - 5) ** 2 * (x + 27) * (x + 243))
        == -2 * (x - 5) * (x * x - 486 * x - 19683) / (x + 243) for x in xs)
    return out


# ---------- finite fields ----------
class Fp2:
    """F_p and F_{p^2} = F_p[r]/(r^2 - n), n the least non-residue."""

    def __init__(self, p):
        self.p = p
        self.leg = [0] * p
        for x in range(1, p):
            self.leg[x * x % p] = 1
        self.leg = [0] + [1 if self.leg[x] else -1 for x in range(1, p)]
        self.n = next(x for x in range(2, p) if self.leg[x] == -1)

    def chi(self, a):
        return self.leg[a % self.p]

    def inv(self, a):
        return pow(a % self.p, self.p - 2, self.p)

    def mul(self, u, v):
        p = self.p
        return ((u[0] * v[0] + self.n * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)

    def chi2(self, u):
        return self.leg[(u[0] * u[0] - self.n * u[1] * u[1]) % self.p]

    def sqrt2(self, a):
        """A square root in F_{p^2} of a in F_p."""
        p = self.p
        a %= p
        for x in range(p):
            if x * x % p == a:
                return (x, 0)
        for y in range(1, p):
            if self.n * y * y % p == a:
                return (0, y)
        raise ValueError


def models(K, x, which):
    """(A, B) of R_x or E_x at x in F_p (int) or F_{p^2} (pair)."""
    p = K.p
    if isinstance(x, int):
        x = (x % p, 0)
    one = lambda c: ((x[0] + c) % p, x[1])
    d = one(-5)
    d2 = K.mul(d, d)
    d3 = K.mul(d2, d)
    if which == "R":
        a = K.mul(K.mul(d2, one(3)), one(27))
        quad = (K.mul(x, x)[0] + 18 * x[0] - 27, K.mul(x, x)[1] + 18 * x[1])
    else:
        a = K.mul(K.mul(d2, one(27)), one(243))
        quad = (K.mul(x, x)[0] - 486 * x[0] - 19683, K.mul(x, x)[1] - 486 * x[1])
    b = K.mul(K.mul(d3, one(27)), quad)
    return ((-27 * a[0]) % p, (-27 * a[1]) % p), ((54 * b[0]) % p, (54 * b[1]) % p)


def trace1(K, ab):
    (a, _), (b, _) = ab
    p = K.p
    return -sum(K.leg[(x * x * x + a * x + b) % p] for x in range(p))


def trace2(K, ab):
    a, b = ab
    p = K.p
    total = 0
    for x0 in range(p):
        for x1 in range(p):
            x = (x0, x1)
            x2 = K.mul(x, x)
            f = K.mul(x2, x)
            ax = K.mul(a, x)
            total += K.chi2(((f[0] + ax[0] + b[0]) % p, (f[1] + ax[1] + b[1]) % p))
    return -total


def nonsingular(K, ab):
    a, b = ab
    a3 = K.mul(K.mul(a, a), a)
    b2 = K.mul(b, b)
    return ((4 * a3[0] + 27 * b2[0]) % K.p, (4 * a3[1] + 27 * b2[1]) % K.p) != (0, 0)


def roots_fp(K, j):
    p = K.p
    return [x for x in range(p) if ((x + 27) * pow(x + 243, 3, p) - j * x ** 3) % p == 0]


def conj_root(K, j, x1, x2):
    """A root of Q_J outside F_p when x1, x2 are the F_p-roots."""
    p = K.p
    # Q_J = (X - x1)(X - x2)(X^2 + c1 X + c0); compare coefficients of X^3 and X^0
    e3 = (27 + 3 * 243 - j) % p  # coefficient of X^3 in Q_J
    c1 = (e3 + x1 + x2) % p
    c0 = 3 ** 18 * K.inv(x1 * x2) % p
    disc = (c1 * c1 - 4 * c0) % p
    r = K.sqrt2(disc)
    h = K.inv(2)
    return ((-c1 * h + r[0] * h) % p, r[1] * h % p)


def delta(K, x):
    p = K.p
    return (-2 * (x - 5) * (x * x - 486 * x - 19683) * K.inv(x + 243)) % p


def primes(lo, hi):
    return [n for n in range(lo, hi + 1) if all(n % q for q in range(2, int(n ** 0.5) + 1))]


def closed_form(bound):
    rows = []
    for p in primes(7, bound):
        K = Fp2(p)
        j15 = J15.numerator * K.inv(J15.denominator) % p
        cases = agree = signs = 0
        for j in range(p):
            if j in (0, 1728 % p, j15):
                continue
            rts = roots_fp(K, j)
            if len(rts) != 2:
                continue
            x1, x2 = rts
            s = conj_root(K, j, x1, x2)
            a1 = trace1(K, models(K, x1, "R"))
            a2 = trace1(K, models(K, x2, "R"))
            assert a1 * a1 == a2 * a2
            rs = models(K, s, "R")
            assert nonsingular(K, rs)
            sib = trace2(K, rs)
            legendre = K.chi(5 * j * (j - j15))
            chi12 = K.chi(delta(K, x1) * delta(K, x2))
            cases += 1
            agree += sib == legendre * chi12 * (a1 * a1 - 2 * p)
            if a1:
                signs += chi12 == (1 if a1 * a2 > 0 else -1)
            else:
                signs += 1
        rows.append({"p": p, "cases": cases, "closed form holds": agree, "sign identity holds": signs})
    return rows


# ---------- Part 3: cycles at 23 and 653 ----------
def j3(K, x):
    p = K.p
    return (x + 27) * pow(x + 3, 3, p) * K.inv(x) % p


def forward(K, x):
    """f(x): the F_p-root of Q_{J_3(x)} other than 729/x, or None."""
    if x % K.p in (0, (-27) % K.p, 5):
        return None
    rts = roots_fp(K, j3(K, x))
    back = 729 * K.inv(x) % K.p
    if len(rts) != 2 or back not in rts:
        return None
    return rts[0] if rts[1] == back else rts[1]


def cycle_data(p, start, sibling_count=True):
    K = Fp2(p)
    a = trace1(K, models(K, start, "R"))
    seq = [start]
    while True:
        nxt = forward(K, seq[-1])
        assert nxt is not None
        if nxt == start:
            break
        assert nxt not in seq
        seq.append(nxt)
    pred = seq[-1]
    j = j3(K, pred)
    rts = roots_fp(K, j)
    s = conj_root(K, j, rts[0], rts[1])
    out = {"p": p, "residue": start, "trace of R at residue": a, "cycle": seq,
           "period": len(seq), "predecessor": pred,
           "traces on cycle": [trace1(K, models(K, x, "R")) for x in seq]}
    if sibling_count:
        sib = trace2(K, models(K, s, "R"))
        out["sibling root"] = list(s)
        out["sibling points over F_p^2"] = p * p + 1 - sib
        out["target-count p^2+1-(a^2-2p)"] = p * p + 1 - (a * a - 2 * p)
        out["twist-count p^2+1+(a^2-2p)"] = p * p + 1 + (a * a - 2 * p)
        out["sibling condition (5) holds"] = sib == -(a * a - 2 * p)
        j15 = J15.numerator * K.inv(J15.denominator) % p
        x1, x2 = rts
        out["J at predecessor"] = j
        out["Legendre (5J(J-J_1(5))/p)"] = K.chi(5 * j * (j - j15))
        out["chi(delta(x1) delta(x2))"] = K.chi(delta(K, x1) * delta(K, x2))
    return out


def trace2_fast(K, ab):
    """trace2 with the arithmetic of F_{p^2} written out (same convention)."""
    (a0, a1), (b0, b1) = ab
    p, n, leg = K.p, K.n, K.leg
    total = 0
    for x0 in range(p):
        for x1 in range(p):
            s0 = (x0 * x0 + n * x1 * x1) % p  # x^2
            s1 = 2 * x0 * x1 % p
            c0 = s0 * x0 + n * s1 * x1  # x^3
            c1 = s0 * x1 + s1 * x0
            f0 = (c0 + a0 * x0 + n * a1 * x1 + b0) % p
            f1 = (c1 + a0 * x1 + a1 * x0 + b1) % p
            total += leg[(f0 * f0 - n * f1 * f1) % p]
    return -total


def eigenvalue_one(p, a):
    """Whether Frobenius (char. poly X^2 - aX + p) has eigenvalue 1 on Sym^5 T_7(-2) mod 7.

    The roots of X^2 - aX + p are sought in F_7; returns None if they lie outside F_7.
    """
    roots = [z for z in range(7) if (z * z - a * z + p) % 7 == 0]
    if len(roots) == 1:
        roots = roots * 2
    if len(roots) != 2:
        return None
    al, be = roots
    pinv2 = pow(p % 7, 10, 7)  # p^{-2} mod 7, p^6 = 1
    return any(pow(al, 5 - i, 7) * pow(be, i, 7) * pinv2 % 7 == 1 for i in range(6))


def around_cycle(p, start):
    """Condition (5), its two factors, and the mod-7 test of condition (4) at every residue
    of the cycle of f through start: for the residue x with predecessor u, the siblings are
    the roots of Q_{J_3(u)} outside F_p, and (5) asks a_{p^2}(R_sibling) = -(a^2 - 2p)."""
    K = Fp2(p)
    seq = [start]
    while True:
        nxt = forward(K, seq[-1])
        assert nxt is not None
        if nxt == start:
            break
        seq.append(nxt)
    j15 = J15.numerator * K.inv(J15.denominator) % p
    rows = []
    for idx, x in enumerate(seq):
        u = seq[idx - 1]
        j = j3(K, u)
        rts = roots_fp(K, j)
        assert len(rts) == 2 and x in rts and 729 * K.inv(u) % p in rts
        sib = conj_root(K, j, rts[0], rts[1])
        a = trace1(K, models(K, x, "R"))
        sib_trace = trace2_fast(K, models(K, sib, "R"))
        legendre = K.chi(5 * j * (j - j15))
        c12 = K.chi(delta(K, rts[0]) * delta(K, rts[1]))
        assert sib_trace == legendre * c12 * (a * a - 2 * p)
        square = K.chi(x) == 1
        rows.append({
            "residue": x, "predecessor": u, "trace of R at residue": a,
            "Legendre (5J(J-J_1(5))/p)": legendre, "chi(delta(x1) delta(x2))": c12,
            "sibling sign": legendre * c12, "sibling trace over F_p^2": sib_trace,
            "sibling condition (5) holds": sib_trace == -(a * a - 2 * p),
            "residue is a square": square,
            "Frobenius has eigenvalue 1 on Sym^5 T_7(-2) mod 7": eigenvalue_one(p, a),
        })
    summary = {
        "cycle": seq, "period": len(seq),
        "residues satisfying (5)": [r["residue"] for r in rows if r["sibling condition (5) holds"]],
        "residues satisfying (5) with eigenvalue 1 and square residue": [
            r["residue"] for r in rows if r["sibling condition (5) holds"]
            and r["Frobenius has eigenvalue 1 on Sym^5 T_7(-2) mod 7"] and r["residue is a square"]],
        "rows": rows,
    }
    return summary


def e0_trace(p):
    K = Fp2(p)
    return -sum(K.leg[(x ** 3 - x * x - 77 * x + 289) % p] for x in range(p))


def class_number(D):
    """Number of reduced primitive positive definite forms of discriminant D < 0."""
    h = 0
    a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a):
                continue
            c = (b * b - D) // (4 * a)
            if c < a or (c == a and b < 0):
                continue
            from math import gcd
            if gcd(gcd(a, abs(b)), c) == 1:
                h += 1
        a += 1
    return h


def special():
    out = {}
    for p in (23, 653):
        K = Fp2(p)
        w = (-729 * K.inv(11)) % p
        a = e0_trace(p)
        rec = {"w mod p": w, "-11 mod p": (-11) % p, "p mod 12": p % 12,
               "a_p(176c2)": a, "a_p odd": a % 2 == 1, "3 | a_p": a % 3 == 0,
               "discriminant a^2-4p": a * a - 4 * p, "class number": class_number(a * a - 4 * p)}
        rec["cycle of w"] = cycle_data(p, w)
        if p == 653:
            rec["cycle of -11"] = cycle_data(p, (-11) % p)
            rec["around the cycle of w"] = around_cycle(p, w)
            rec["around the cycle of -11"] = around_cycle(p, (-11) % p)
            # the fast count agrees with the plain one at the two recorded siblings
            for key in ("cycle of w", "cycle of -11"):
                sroot = tuple(rec[key]["sibling root"])
                assert trace2_fast(K, models(K, sroot, "R")) == trace2(K, models(K, sroot, "R"))
        else:
            rec["steps"] = [cycle_data(p, x) for x in (1, 13)]
        out[str(p)] = rec
    # irreducibility over Q of the cubic Q_J / (X - w), J = J_1(w): no root modulo some prime
    w = Fraction(-729, 11)
    J = j1(w)
    for p in primes(13, 200):
        K = Fp2(p)
        if J.denominator % p == 0 or w.denominator % p == 0:
            continue
        jp = J.numerator * K.inv(J.denominator) % p
        wp = w.numerator * K.inv(w.denominator) % p
        rts = roots_fp(K, jp)
        disc_ok = jp not in (0, 1728 % p)
        if disc_ok and rts == [wp]:
            out["cubic Q_J/(X-w) has no root modulo"] = p
            break
    return out


def certificate():
    return {"identities": identities(), "closed form": closed_form(BOUND), "special": special(),
            "bound": BOUND}


def main():
    text = json.dumps(certificate(), indent=1, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--check"]:
        if text != (HERE / "sibling.json").read_text():
            raise SystemExit("sibling.json differs")
        print("Sibling-sign checks verified")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
