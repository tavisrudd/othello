"""Exact finite facts at 23 used by the manuscript, in standard-library Python.

Run with no argument to print the certificate (canonical JSON) to stdout, or
with --check to compare a fresh computation with density23.json byte for byte.

Conventions. F_23 is the prime field; F_529 = F_23[i]/(i^2 + 1). For a short
Weierstrass model y^2 = x^3 + A x + B the trace is a = q + 1 - #points, and the
point count is q + 1 + sum_x chi(x^3 + A x + B) with chi the quadratic
character (Euler's criterion). The root model R_t is that of the manuscript,
eq. (root-model): A = -27 d^2 (t+3)(t+27), B = 54 d^3 (t+27)(t^2+18t-27),
d = t - 5. J_3(t) = (t+27)(t+3)^3 / t and J_1(t) = (t+27)(t+243)^3 / t^3.
"""
from fractions import Fraction
import json
from pathlib import Path
import sys

P = 23
HERE = Path(__file__).resolve().parent


# ---------- F_23 and F_529 ----------
def chi(a):
    a %= P
    if a == 0:
        return 0
    return 1 if pow(a, (P - 1) // 2, P) == 1 else -1


def inv(a):
    return pow(a % P, P - 2, P)


def j_inv(a, b):
    d = (4 * a ** 3 + 27 * b ** 2) % P
    return 1728 * 4 * a ** 3 * inv(d) % P


def trace(a, b):
    return -sum(chi(x ** 3 + a * x + b) for x in range(P))


def root_model(t):
    d = t - 5
    a = -27 * d * d * (t + 3) * (t + 27)
    b = 54 * d ** 3 * (t + 27) * (t * t + 18 * t - 27)
    return a, b


def add(u, v):
    return ((u[0] + v[0]) % P, (u[1] + v[1]) % P)


def mul(u, v):
    return ((u[0] * v[0] - u[1] * v[1]) % P, (u[0] * v[1] + u[1] * v[0]) % P)


def gpow(u, n):
    r = (1, 0)
    while n:
        if n & 1:
            r = mul(r, u)
        u = mul(u, u)
        n >>= 1
    return r


def c(x):
    return (x % P, 0)


def chi529(u):
    if u == (0, 0):
        return 0
    return 1 if gpow(u, (P * P - 1) // 2) == (1, 0) else -1


def show(u):
    return str(u[0]) if u[1] == 0 else f"{u[0]}+{u[1]}i"


def root_model529(t):
    d = add(t, c(-5))
    a = mul(c(-27), mul(mul(d, d), mul(add(t, c(3)), add(t, c(27)))))
    t2 = mul(t, t)
    b = mul(c(54), mul(gpow(d, 3), mul(add(t, c(27)), add(add(t2, mul(c(18), t)), c(-27)))))
    return a, b


def trace529(a, b):
    s = 0
    for x0 in range(P):
        for x1 in range(P):
            x = (x0, x1)
            s += chi529(add(add(gpow(x, 3), mul(a, x)), b))
    return -s


ELEMENTS529 = [(x0, x1) for x0 in range(P) for x1 in range(P)]


def quartic_roots(j):
    """Roots in F_529 of Q_J(X) = (X+27)(X+243)^3 - J X^3."""
    jj = c(j)
    return [x for x in ELEMENTS529
            if add(mul(add(x, c(27)), gpow(add(x, c(243)), 3)),
                   mul(c(-1), mul(jj, gpow(x, 3)))) == (0, 0)]


def j3(t):
    return (t + 27) * (t + 3) ** 3 * inv(t) % P


# ---------- exact polynomial algebra over Q ----------
def det(m):
    m = [row[:] for row in m]
    n, sign, result = len(m), 1, Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if m[r][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            sign = -sign
        result *= m[col][col]
        for r in range(col + 1, n):
            f = m[r][col] / m[col][col]
            for k in range(col, n):
                m[r][k] -= f * m[col][k]
    return sign * result


def discriminant(coeffs):
    """coeffs descending, Fraction entries; returns disc via the Sylvester resultant."""
    n = len(coeffs) - 1
    der = [coeffs[k] * (n - k) for k in range(n)]
    size = 2 * n - 1
    rows = []
    for k in range(n - 1):
        rows.append([Fraction(0)] * k + coeffs + [Fraction(0)] * (size - n - 1 - k))
    for k in range(n):
        rows.append([Fraction(0)] * k + der + [Fraction(0)] * (size - n - k))
    res = det(rows)
    return (-1) ** (n * (n - 1) // 2) * res / coeffs[0]


def poly_from_roots_expand(factors):
    """Product of polynomials given descending; returns descending coefficients."""
    out = [Fraction(1)]
    for f in factors:
        new = [Fraction(0)] * (len(out) + len(f) - 1)
        for i, a in enumerate(out):
            for k, b in enumerate(f):
                new[i + k] += a * b
        out = new
    return out


def quartic_Q(J):
    base = poly_from_roots_expand([[1, 27], [1, 243], [1, 243], [1, 243]])
    base = [Fraction(x) for x in base]
    base[1] -= J
    return base


def quartic_P(J):
    base = [Fraction(x) for x in poly_from_roots_expand([[1, 27], [1, 3], [1, 3], [1, 3]])]
    base[3] -= J
    return base


def identities():
    out = {}
    q_ok = all(discriminant(quartic_Q(Fraction(J))) == -Fraction(3) ** 39 * J ** 2 * (J - 1728) ** 2
               for J in range(-3, 4))
    p_ok = all(discriminant(quartic_P(Fraction(J))) == -27 * J ** 2 * (J - 1728) ** 2
               for J in range(-3, 4))
    m_ok = True
    for t in range(-6, 7):
        d = t - 5
        a = -27 * d * d * (t + 3) * (t + 27)
        b = 54 * d ** 3 * (t + 27) * (t * t + 18 * t - 27)
        m_ok &= 4 * a ** 3 + 27 * b ** 2 == -(2 ** 8) * 3 ** 12 * d ** 6 * t * (t + 27) ** 2
    f_ok = True
    for t in [Fraction(k) for k in (1, 2, 3, 4, 6, 7, 8, 9, 10, 11)]:
        s = 729 / t
        f_ok &= (s + 27) * (s + 243) ** 3 / s ** 3 == (t + 27) * (t + 3) ** 3 / t
    out["disc_X (X+27)(X+243)^3 - J X^3 = -3^39 J^2 (J-1728)^2"] = q_ok
    out["disc_X (X+27)(X+3)^3 - J X = -27 J^2 (J-1728)^2"] = p_ok
    out["4A^3+27B^2 of R_t = -2^8 3^12 (t-5)^6 t (t+27)^2"] = m_ok
    out["J_1(729/t) = J_3(t)"] = f_ok
    # Model identities kappa_w: R_w -> E_{-11}, kappa_0: E_{-11} -> E.
    w, cc, t = Fraction(-729, 11), Fraction(-21, 11), Fraction(-11)
    d = w - 5
    ar = -27 * d * d * (w + 3) * (w + 27)
    br = 54 * d ** 3 * (w + 27) * (w * w + 18 * w - 27)
    d = t - 5
    ae = -27 * d * d * (t + 27) * (t + 243)
    be = 54 * d ** 3 * (t + 27) * (t * t - 486 * t - 19683)
    kw_ok = ar / cc ** 4 == ae and br / cc ** 6 == be
    k0_ok = all((x + 192) ** 3 - 576 * (x + 192) ** 2 - 77 * 576 ** 2 * (x + 192) + 289 * 576 ** 3
                == x ** 3 + ae * x + be for x in [Fraction(k) for k in range(5)])
    out["kappa_w: (A,B)(R_w) = (c^4,c^6)(A,B)(E_-11), c=-21/11"] = kw_ok
    out["kappa_0: E_-11 -> E, X=(x+192)/24^2, Y=y/24^3 (cubic identity at five x)"] = k0_ok
    out["evaluation points"] = "J in -3..3 (degree <= 6); t in -6..6 (degree <= 12); ten t for the rational identity (degree <= 4 after clearing t^4)"
    return out


def certificate():
    cert = {}
    # Census of all short Weierstrass pairs over F_23.
    nonsingular, by_trace, j_by_sign, trace_by_j = 0, {}, {"3": {}, "-3": {}}, {}
    for a in range(P):
        for b in range(P):
            if (4 * a ** 3 + 27 * b ** 2) % P == 0:
                continue
            nonsingular += 1
            tr, j = trace(a, b), j_inv(a, b)
            by_trace[tr] = by_trace.get(tr, 0) + 1
            if tr in (3, -3):
                bucket = j_by_sign[str(tr)]
                bucket[j] = bucket.get(j, 0) + 1
            if j in (12, 15, 21):
                trace_by_j.setdefault(j, {})
                trace_by_j[j][tr] = trace_by_j[j].get(tr, 0) + 1
    cert["census_F23"] = {
        "nonsingular_pairs": nonsingular,
        "pairs_trace_+3": by_trace.get(3, 0),
        "pairs_trace_-3": by_trace.get(-3, 0),
        "j_counts_trace_+3": {str(k): v for k, v in sorted(j_by_sign["3"].items())},
        "j_counts_trace_-3": {str(k): v for k, v in sorted(j_by_sign["-3"].items())},
        "traces_for_j_in_12_15_21": {str(j): {str(t): n for t, n in sorted(v.items())}
                                     for j, v in sorted(trace_by_j.items())},
    }
    # Curves at 23.
    def count_general(a1, a2, a3, a4, a6, q=P):
        n = 1
        for x in range(q):
            for y in range(q):
                if (y * y + a1 * x * y + a3 * y - (x ** 3 + a2 * x * x + a4 * x + a6)) % q == 0:
                    n += 1
        return n
    cert["E_176c2_points_F23"] = count_general(0, -1, 0, -77, 289)
    cert["E_176c1_points_F23"] = count_general(0, -1, 0, 3, 1)
    jE = Fraction(-199794688, 1331)
    cert["j(E) mod 23"] = jE.numerator * inv(jE.denominator) % P
    cert["w = -729/11 mod 23"] = -729 * inv(11) % P
    # Root models on and off the cycle.
    models = {}
    for t in (9, 1, 13, 16, 3, 12):
        a, b = root_model(t)
        models[str(t)] = {"A": a % P, "B": b % P,
                          "nonsingular": (4 * a ** 3 + 27 * b ** 2) % P != 0,
                          "j": j_inv(a % P, b % P), "trace": trace(a % P, b % P),
                          "J_3(t)": j3(t)}
    cert["root_models_F23"] = models
    # Forward chain and siblings over F_529.
    chain = []
    for t in (9, 1, 13):
        roots = quartic_roots(j3(t))
        fricke = c(729 * inv(t))
        assert len(roots) == 4 and fricke in roots
        forward = [r for r in roots if r != fricke]
        rational = [r for r in forward if r[1] == 0]
        siblings = [r for r in forward if r[1] != 0]
        entry = {"t": t, "fricke": show(fricke), "forward_F23": [show(r) for r in rational],
                 "siblings": []}
        for s in siblings:
            a, b = root_model529(s)
            disc = add(mul(c(4), gpow(a, 3)), mul(c(27), mul(b, b)))
            tr = trace529(a, b)
            entry["siblings"].append({"t": show(s), "nonsingular": disc != (0, 0),
                                      "points_F529": P * P + 1 - tr, "trace_F529": tr})
        chain.append(entry)
    cert["forward_chain"] = chain
    cert["trace of E over F_529 = 3^2 - 2*23"] = 9 - 2 * P
    # Hensel lifts: P_j(X) = (X+27)(X+3)^3 - j X.
    hensel = {}
    for j, right in ((12, 9), (21, 1), (15, 13)):
        roots = [x for x in range(P) if ((x + 27) * (x + 3) ** 3 - j * x) % P == 0]
        deriv = {str(x): ((x + 3) ** 3 + 3 * (x + 27) * (x + 3) ** 2 - j) % P for x in roots}
        hensel[str(j)] = {"F23_roots": roots, "derivative_at_roots": deriv, "cycle_root": right}
    cert["hensel_J3_equals_j"] = hensel
    # Unit scalars at the markings s = 3, -3 of the residue 9.
    units = {}
    for s in (3, -3):
        th = 6 * inv(s - 1) % P
        m = (th * th + 3 * th + 9) % P
        cub = (th ** 3 + 3 * th ** 2 - 27 * th - 54) % P
        units[str(s)] = {"theta": th, "m": m, "theta^3+3theta^2-27theta-54": cub}
    cert["marking_scalars"] = units
    # Frobenius and splitting data at 23.
    cert["frobenius_23"] = {
        "-11 is a square mod 23": chi(-11) == 1,
        "23 mod 12": P % 12,
        "X^2-3X+23 mod 3 (coefficients)": [1, -3 % 3, P % 3],
        "a_23 mod 7": 3 % 7,
    }
    # Rational CM j-invariants (list from the cited source) modulo 23.
    cm = [0, 1728, -3375, 8000, -32768, 54000, 287496, -884736, -12288000,
          16581375, -884736000, -147197952000, -262537412640768000]
    cert["rational_CM_j_mod_23"] = sorted({x % P for x in cm})
    cert["CM_meets_12_15_21"] = sorted({x % P for x in cm} & {12, 15, 21})
    # Densities.
    num, den = 66 * 23 ** 8, 23 ** 10 - 1
    cert["density_naive_height"] = {
        "fraction": f"{num}/{den}",
        "decimal_10": f"{num * 10 ** 10 // den}e-10",
    }
    cert["density_j_height"] = "3/24 = 1/8"
    cert["identities"] = identities()
    return cert


def render():
    return json.dumps(certificate(), indent=1, sort_keys=False) + "\n"


def main():
    text = render()
    if sys.argv[1:] == ["--check"]:
        if (HERE / "density23.json").read_text() != text:
            raise SystemExit("density23.json differs from a fresh computation")
        print("density23 certificate verified")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
