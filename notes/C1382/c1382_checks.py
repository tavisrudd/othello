"""C1382 finite checks for the Chebotarev propagation of the certificate (47, 40).

Standard library only.  Run with no argument to print canonical JSON to stdout,
or with --check to compare a fresh computation with c1382_checks.json byte for
byte.  Replay (from the repository root):

    nix develop ./papers/sym5-griffiths-density#detector --command \
        python3 notes/C1382/c1382_checks.py --check

Conventions are those of papers/sym5-griffiths-density/verification/
conjugate-47/arith47.py: R_t: y^2 = x^3 + A x + B with A = -27 d^2 (t+3)(t+27),
B = 54 d^3 (t+27)(t^2+18t-27), d = t - 5; E_t has j = J_1(t);
J_3(t) = (t+27)(t+3)^3/t, J_1(t) = (t+27)(t+243)^3/t^3,
Q_J(X) = (X+27)(X+243)^3 - J X^3, delta(x) = -2(x-5)(x^2-486x-19683)/(x+243).
For q = 3 mod 4, F_{q^2} = F_q[i]/(i^2+1).  Traces a_q = q + 1 - #points.

What this certifies: the polynomial identities, the exact rational values for
t0 = -1323, the residues at 47, and the listed facts at the listed small primes.
What it does not certify: anything about the field Q_b, condition (4) at any
prime other than 47 (which is Theorem cert47 of the paper), or the Chebotarev
class of any prime in M_47.  The small-prime section is a consistency check.
"""
import json
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- polynomials
def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def padd(a, b):
    n = max(len(a), len(b))
    a = a + [0] * (n - len(a))
    b = b + [0] * (n - len(b))
    return [x + y for x, y in zip(a, b)]


def pscale(a, c):
    return [c * x for x in a]


def ppow(a, e):
    out = [1]
    for _ in range(e):
        out = pmul(out, a)
    return out


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def identities():
    t = [0, 1]
    # t (J_3(t) - 1728) = (t+27)(t+3)^3 - 1728 t  vs  (t^2+18t-27)^2
    lhs = padd(pmul([27, 1], ppow([3, 1], 3)), [0, -1728])
    rhs = ppow([-27, 18, 1], 2)
    id3 = trim(lhs) == trim(rhs)
    # y^3 (J_1(y) - 1728) = (y+27)(y+243)^3 - 1728 y^3  vs  (y^2-486y-19683)^2
    lhs1 = padd(pmul([27, 1], ppow([243, 1], 3)), [0, 0, 0, -1728])
    rhs1 = ppow([-19683, -486, 1], 2)
    id1 = trim(lhs1) == trim(rhs1)
    # with t = -3c^2: 9 c^2 (1728 - J_3(t))/3 * ... i.e.
    # -3t * (t^2+18t-27)^2 / (3t)^2 ... check (1728 - J_3(t))/3 = ((t^2+18t-27)/(3c))^2
    # as the polynomial identity  -(t^2+18t-27)^2 * 9c^2 = 3t (t^2+18t-27)^2 at t=-3c^2.
    c = [0, 1]
    tc = [0, 0, -3]                      # t = -3c^2
    g = padd(padd(pmul(tc, tc), pscale(tc, 18)), [-27])
    lhs2 = pscale(pmul(pmul(g, g), pmul(c, c)), -9)
    rhs2 = pscale(pmul(tc, pmul(g, g)), 3)
    id_v = trim(lhs2) == trim(rhs2)
    return {
        "J3_minus_1728_square_over_t": id3,
        "J1_minus_1728_square_over_y3": id1,
        "t_eq_minus3c2_gives_rational_v": id_v,
    }


# -------------------------------------------------------------- exact values
def J3(t):
    return (t + 27) * (t + 3) ** 3 / t


def J1(t):
    return (t + 27) * (t + 243) ** 3 / t ** 3


def factor(n):
    n = abs(n)
    out = []
    d = 2
    while d * d <= n and d < 10 ** 6:
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        if e:
            out.append([d, e])
        d += 1 if d == 2 else 2
    if n > 1:
        out.append([n, 1] if d * d > n else [n, "unfactored"])
    return out


def frac(x):
    return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator)


def exact_values():
    c = Fraction(21)
    t0 = -3 * c * c
    v0 = (t0 * t0 + 18 * t0 - 27) / (3 * c)
    j0 = J3(t0)
    J = J1(t0)
    J15 = J1(Fraction(5))
    d = t0 - 5
    disc = -(2 ** 8) * 3 ** 12 * d ** 6 * t0 * (t0 + 27) ** 2
    return {
        "c": frac(c),
        "t0": frac(t0),
        "t0_mod_47": int(t0 % 47),
        "v0": frac(v0),
        "j0_J3_t0": frac(j0),
        "j0_equals_1728_minus_3v0sq": j0 == 1728 - 3 * v0 * v0,
        "j0_num_factor": factor(j0.numerator),
        "j0_den_factor": factor(j0.denominator),
        "J_J1_t0": frac(J),
        "J1_5": frac(J15),
        "J_minus_J1_5_num_factor": factor((J - J15).numerator),
        "model_disc_factor": factor(int(disc)),
    }


# ---------------------------------------------------------- finite fields
def legendre(a, q):
    a %= q
    if a == 0:
        return 0
    return 1 if pow(a, (q - 1) // 2, q) == 1 else -1


def inv(a, q):
    return pow(a % q, q - 2, q)


def model(t, q):
    d = (t - 5) % q
    A = (-27 * d * d * (t + 3) * (t + 27)) % q
    B = (54 * d ** 3 * (t + 27) * (t * t + 18 * t - 27)) % q
    return A, B


def trace_Fq(A, B, q):
    s = sum(legendre(x * x * x + A * x + B, q) for x in range(q))
    return -s  # a = q + 1 - #E = -sum chi


def roots_Fq(A, B, q):
    return sum(1 for x in range(q) if (x * x * x + A * x + B) % q == 0)


def j3(x, q):
    return (x + 27) * pow(x + 3, 3, q) * inv(x, q) % q


def j1(x, q):
    return (x + 27) * pow(x + 243, 3, q) * inv(pow(x, 3, q), q) % q


def qroots(J, q):
    return [x for x in range(q) if ((x + 27) * pow(x + 243, 3, q) - J * pow(x, 3, q)) % q == 0]


def fmap(x, q):
    """f(x) on T_q, or None if x is not in T_q."""
    if x % q in (0, (-27) % q):
        return None
    J = j3(x, q)
    if J in (0, 1728 % q):
        return None
    rts = qroots(J, q)
    if len(rts) != 2:
        return None
    fr = 729 * inv(x, q) % q
    other = [r for r in rts if r != fr]
    return other[0] if len(other) == 1 else None


def cycle(w, q):
    seq = [w]
    x = w
    for _ in range(q + 1):
        x = fmap(x, q)
        if x is None:
            return None
        if x == w:
            return seq
        seq.append(x)
    return None


def delta(x, q):
    return (-2 * (x - 5) * (x * x - 486 * x - 19683) * inv(x + 243, q)) % q


# F_{q^2} = F_q[i], i^2 = -1, q = 3 mod 4
def fmul(a, b, q):
    return ((a[0] * b[0] - a[1] * b[1]) % q, (a[0] * b[1] + a[1] * b[0]) % q)


def fadd(a, b, q):
    return ((a[0] + b[0]) % q, (a[1] + b[1]) % q)


def fsqrt_nonsquare(D, q):
    """sqrt of a nonsquare D in F_q, inside F_q[i]: i * sqrt(-D)."""
    m = (-D) % q
    r = next(x for x in range(q) if x * x % q == m)
    return (0, r)


def sibling_roots(J, rts, q):
    # Q_J / ((X - r1)(X - r2)) = X^2 + beta X + gamma
    # coefficients of Q_J: expand (X+27)(X+243)^3 - J X^3
    poly = [x % q for x in padd(pmul([27, 1], ppow([243, 1], 3)), [0, 0, 0, -J])]
    for r in rts:  # synthetic division
        n = len(poly) - 1
        out = [0] * n
        acc = 0
        for k in range(n, 0, -1):
            acc = (acc * r + poly[k]) % q
            out[k - 1] = acc
        assert (acc * r + poly[0]) % q == 0
        poly = out
    gamma, beta = poly[0], poly[1]
    D = (beta * beta - 4 * gamma) % q
    assert legendre(D, q) == -1
    sq = fsqrt_nonsquare(D, q)
    h = inv(2, q)
    s1 = (((-beta) * h) % q, (sq[1] * h) % q)
    return s1, D


def trace_Fq2_model(s, q):
    """a_{q^2}(R_s) for s in F_q[i]."""
    # coefficients as elements of F_q[i]
    one = (1, 0)

    def c(n):
        return (n % q, 0)

    d = fadd(s, c(-5), q)
    d2 = fmul(d, d, q)
    d3 = fmul(d2, d, q)
    A = fmul(fmul(fmul(c(-27), d2, q), fadd(s, c(3), q), q), fadd(s, c(27), q), q)
    ss = fmul(s, s, q)
    quad = fadd(fadd(ss, fmul(c(18), s, q), q), c(-27), q)
    B = fmul(fmul(fmul(c(54), d3, q), fadd(s, c(27), q), q), quad, q)
    total = 0
    for x0 in range(q):
        for x1 in range(q):
            x = (x0, x1)
            x2 = fmul(x, x, q)
            val = fadd(fadd(fmul(x2, x, q), fmul(A, x, q), q), B, q)
            nrm = (val[0] * val[0] + val[1] * val[1]) % q
            total += legendre(nrm, q)
    del one
    return -total


def at_47():
    q = 47
    t = 40
    A, B = model(t, q)
    a = trace_Fq(A, B, q)
    J = j3(23, q)
    J15 = 2 ** 14 * 31 ** 3 * inv(125, q) % q
    rts = sorted(qroots(j1(40, q), q))
    s1, D = sibling_roots(j1(40, q), rts, q)
    y0bar = 729 * inv(23, q) % q
    leg1 = legendre(5 * J * (J - J15), q)
    leg2 = legendre(delta(40, q) * delta(y0bar, q), q)
    v0 = Fraction(191832, 7)
    v0bar = v0.numerator * inv(v0.denominator, q) % q
    twelve = sorted({x % q for x in (2, 12, 14, 15, 17, 22, -2, -12, -14, -15, -17, -22)})
    return {
        "trace_R40": a,
        "points_R40": q + 1 - a,
        "p_mod_4": q % 4,
        "a_mod_2_3_7": [a % 2, a % 3, a % 7],
        "two_torsion_roots": roots_Fq(A, B, q),
        "J1_40": j1(40, q),
        "J3_23": J,
        "J3_40": j3(40, q),
        "J1_5": J15,
        "1728_mod_47": 1728 % q,
        "QJ_roots_in_F47": rts,
        "y0bar_729_over_23": y0bar,
        "sibling_root": list(s1),
        "legendre_5J_J_minus_J15": leg1,
        "legendre_delta_delta": leg2,
        "varsigma": leg1 * leg2,
        "a_q2_sibling": trace_Fq2_model(s1, q),
        "a2_minus_2p": a * a - 2 * q,
        "40_is_square": legendre(40, q) == 1,
        "minus3_is_square": legendre(-3, q) == 1,
        "cycle_from_40": cycle(40, q),
        "v0_mod_47": v0bar,
        "pm_v0_in_twelve_classes": v0bar in twelve and (-v0bar) % q in twelve,
        "v_residues_for_j_equiv_J3_40": sorted(v for v in range(q) if (1728 - 3 * v * v - j3(40, q)) % q == 0),
    }


def cm_family():
    cm = [0, 1728, -3375, 8000, -32768, 54000, 287496, -884736, -12288000,
          16581375, -884736000, -147197952000, -262537412640768000]
    out = []
    for j in cm:
        r = Fraction(1728 - j, 3)
        if r < 0:
            continue
        n = r.numerator
        s = int(round(n ** 0.5)) if n < 10 ** 30 else None
        while s is not None and s * s > n:
            s -= 1
        while s is not None and (s + 1) * (s + 1) <= n:
            s += 1
        if r.denominator == 1 and s is not None and s * s == n:
            out.append({"j": j, "v": s})
    return out


def small_primes(limit=800):
    """Consistency data at primes q <= limit with q = 11 mod 12, q not in S_bad,
    and a_q(R_t0) = 6 mod 42 (the division-field part of the Frobenius class)."""
    c = 21
    t0 = -3 * c * c
    bad = {2, 3, 5, 7, 83}
    rows = []
    q = 13
    while q <= limit:
        if all(q % d for d in range(2, int(q ** 0.5) + 1)) and q % 12 == 11 and q not in bad:
            tb = t0 % q
            A, B = model(tb, q)
            a = trace_Fq(A, B, q)
            if a % 42 == 6 % 42 and roots_Fq(A, B, q) == roots_Fq(*model(40, 47), 47):
                J = j1(tb, q)
                J15 = 2 ** 14 * 31 ** 3 * inv(125, q) % q
                rts = qroots(J, q)
                row = {"q": q, "a_q": a, "t0bar": tb, "t0bar_square": legendre(tb, q) == 1}
                cyc = cycle(tb, q)
                row["cycle_period"] = len(cyc) if cyc else None
                if len(rts) == 2 and J not in (0, 1728 % q) and J != J15:
                    y0 = [r for r in rts if r != tb][0]
                    leg1 = legendre(5 * J * (J - J15), q)
                    leg2 = legendre(delta(tb, q) * delta(y0, q), q)
                    s1, _ = sibling_roots(J, sorted(rts), q)
                    row["varsigma_formula"] = leg1 * leg2
                    row["frobenius_match_Mprime"] = [leg1, leg2]
                    row["a_q2_sibling_direct"] = trace_Fq2_model(s1, q)
                    row["a2_minus_2q"] = a * a - 2 * q
                v0n, v0d = 191832, 7
                v0b = v0n * inv(v0d, q) % q
                row["v_residues"] = sorted({v0b, (-v0b) % q})
                row["v_residues_brute"] = sorted(
                    v for v in range(q) if (1728 - 3 * v * v - j3(tb, q)) % q == 0)
                rows.append(row)
        q += 1
    return rows


def compute():
    return {
        "schema": "c1382-checks-v1",
        "identities": identities(),
        "exact": exact_values(),
        "at_47": at_47(),
        "cm_members_of_family_j_1728_minus_3v2": cm_family(),
        "small_primes_consistency": small_primes(),
    }


def render():
    return json.dumps(compute(), sort_keys=True, indent=1) + "\n"


if __name__ == "__main__":
    text = render()
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        ref = (HERE / "c1382_checks.json").read_text()
        if ref != text:
            sys.exit("c1382_checks.json differs from a fresh computation")
        print("c1382_checks.json OK")
    else:
        sys.stdout.write(text)
