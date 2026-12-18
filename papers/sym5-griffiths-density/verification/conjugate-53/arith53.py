"""Exact finite facts at 53 used by the manuscript for the certificate (53, 2).

Run with no argument to print the certificate (canonical JSON) to stdout, or with
--check to compare a fresh computation with arith53.json byte for byte.
Standard library only.

Conventions are those of arithmetic/density23.py and conjugate-47/arith47.py:
F_{53^2} = F_53[a]/(a^2 - 2) (53 = 1 mod 4, 2 is a non-square mod 53).
"""
import json
from pathlib import Path
import sys

P = 53
W = 2
NSQ = 2
HERE = Path(__file__).resolve().parent


def chi(a):
    a %= P
    if a == 0:
        return 0
    return 1 if pow(a, (P - 1) // 2, P) == 1 else -1


def inv(a):
    return pow(a % P, P - 2, P)


def root_model(t):
    d = t - 5
    return (-27 * d * d * (t + 3) * (t + 27)) % P, (54 * d ** 3 * (t + 27) * (t * t + 18 * t - 27)) % P


def trace(a, b):
    return -sum(chi(x ** 3 + a * x + b) for x in range(P))


def j_inv(a, b):
    den = (4 * a ** 3 + 27 * b * b) % P
    return (1728 * 4 * a ** 3 * inv(den)) % P


def j3(t):
    return ((t + 27) * (t + 3) ** 3 * inv(t)) % P


# ---------- F_{p^2} = F_p[a]/(a^2 - NSQ) ----------
def add2(u, v):
    return ((u[0] + v[0]) % P, (u[1] + v[1]) % P)


def mul2(u, v):
    return ((u[0] * v[0] + NSQ * u[1] * v[1]) % P, (u[0] * v[1] + u[1] * v[0]) % P)


def chi2(u):
    # quadratic character of F_{p^2}: Legendre symbol of the norm u0^2 - NSQ*u1^2
    return chi(u[0] * u[0] - NSQ * u[1] * u[1])


def count2(a, b):
    total = P * P + 1
    for x0 in range(P):
        for x1 in range(P):
            x = (x0, x1)
            x3 = mul2(mul2(x, x), x)
            total += chi2(add2(add2(x3, mul2(a, x)), b))
    return total


def poly_eval(coeffs, x):
    r = 0
    for c in reversed(coeffs):
        r = (r * x + c) % P
    return r


def poly_eval2(coeffs, x):
    r = (0, 0)
    for c in reversed(coeffs):
        r = add2(mul2(r, x), (c % P, 0))
    return r


def quartic_Q(J):
    c = [1]
    for root in (27, 243, 243, 243):
        c = [((c[k - 1] if k else 0) + root * (c[k] if k < len(c) else 0)) % P for k in range(len(c) + 1)]
    c[3] = (c[3] - J) % P
    return c


def roots_fp(coeffs):
    return [x for x in range(P) if poly_eval(coeffs, x) == 0]


def roots_fp2(coeffs):
    return [(x0, x1) for x0 in range(P) for x1 in range(P) if x1 and poly_eval2(coeffs, (x0, x1)) == (0, 0)]


def forward(x):
    rts = roots_fp(quartic_Q(j3(x)))
    fr = (729 * inv(x)) % P
    assert len(rts) == 2 and fr in rts, (x, rts)
    return [r for r in rts if r != fr][0]


def certificate():
    cert = {"p": P, "w": W, "p mod 3": P % 3, "p mod 7": P % 7}
    cert["w nonsquare"] = chi(W) == -1
    cert["w(w+27)(w-5)(w+3) mod p"] = (W * (W + 27) * (W - 5) * (W + 3)) % P
    a = trace(*root_model(W))
    cert["trace R_w"] = a
    cert["#R_w(F_p)"] = P + 1 - a
    cert["7 exactly divides #R_w(F_p)"] = (P + 1 - a) % 7 == 0 and (P + 1 - a) % 49 != 0
    tr1728 = sorted({trace(c, 0) for c in range(1, P)})
    cert["traces of curves with j = 1728"] = tr1728
    cert["condition (T)"] = a % 3 == 0 and a != 0 and a not in tr1728
    cyc = [W]
    x = forward(W)
    while x != W:
        cyc.append(x)
        x = forward(x)
    u = cyc[-1]
    cert["cycle"] = cyc
    cert["cycle traces"] = [trace(*root_model(x)) for x in cyc]
    cert["cycle squares"] = [chi(x) for x in cyc]
    cert["predecessor"] = u
    sib = roots_fp2(quartic_Q(j3(u)))
    cert["siblings (a + b sqrt(2))"] = sorted(sib)
    counts = []
    for s in sorted(sib):
        d = add2(s, (-5, 0))
        s3, s27 = add2(s, (3, 0)), add2(s, (27, 0))
        A = mul2(mul2(mul2(mul2(d, d), s3), s27), (-27 % P, 0))
        q = add2(add2(mul2(s, s), mul2((18, 0), s)), (-27 % P, 0))
        B = mul2(mul2(mul2(mul2(mul2(d, d), d), s27), q), (54, 0))
        counts.append(count2(A, B))
    cert["sibling counts over F_{p^2}"] = counts
    cert["twisted target p^2+1+(a^2-2p)"] = P * P + 1 + (a * a - 2 * P)
    cert["condition (5)"] = all(c == P * P + 1 + (a * a - 2 * P) for c in counts) and len(counts) == 2
    S = sorted({j3(x) for x in cyc})
    cert["J_3 on the cycle"] = [j3(x) for x in cyc]
    hensel = {}
    for j in S:
        c = [1]
        for root in (27, 3, 3, 3):
            c = [((c[k - 1] if k else 0) + root * (c[k] if k < len(c) else 0)) % P for k in range(len(c) + 1)]
        c[1] = (c[1] - j) % P
        pj = c
        dpj = [(k * pj[k]) % P for k in range(1, 5)]
        rts = roots_fp(pj)
        hensel[str(j)] = {"roots": rts, "roots on the cycle": [r for r in rts if r in cyc],
                          "derivative at the roots": [poly_eval(dpj, r) for r in rts]}
    cert["Hensel data for P_j, j in J_3(cycle)"] = hensel
    nonsing = 0
    pm = []
    jmatch = []
    for a4 in range(P):
        for a6 in range(P):
            if (4 * a4 ** 3 + 27 * a6 * a6) % P == 0:
                continue
            nonsing += 1
            tr = trace(a4, a6)
            jj = j_inv(a4, a6)
            if abs(tr) == abs(a):
                pm.append((a4, a6))
            if jj in S:
                jmatch.append((a4, a6, tr))
    cert["census: nonsingular pairs"] = nonsing
    cert["census: pairs with trace +-a"] = len(pm)
    cert["census: j-values of pairs with trace +-a"] = sorted({j_inv(*q) for q in pm})
    cert["census: pairs with j in J_3(cycle)"] = len(jmatch)
    cert["census: traces of pairs with j in J_3(cycle)"] = sorted({t for _, _, t in jmatch})
    num, den = len(pm) * P ** 8, P ** 10 - 1
    cert["density of trace +-a (numerator, denominator)"] = [num, den]
    cert["density of trace +-a (10 decimals)"] = "%.10f" % (num / den)
    cm = [0, 1728, -3375, 8000, -32768, 54000, 287496, -884736, -12288000,
          16581375, -884736000, -147197952000, -262537412640768000]
    cert["rational CM j mod p"] = sorted({x % P for x in cm})
    cert["rational CM j meeting J_3(cycle)"] = sorted({x % P for x in cm} & set(S))
    cert["v mod p with 1728 - 3v^2 in J_3(cycle)"] = [v for v in range(P) if (1728 - 3 * v * v) % P in S]
    cert["-3 is a square mod p"] = chi(-3) == 1
    return cert


def render():
    return json.dumps(certificate(), indent=1, sort_keys=True) + "\n"


def main():
    out = render()
    if sys.argv[1:] == ["--check"]:
        if out != (HERE / "arith53.json").read_text():
            raise SystemExit("arith53.json differs from a fresh computation")
        print("arith53.json verified")
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
