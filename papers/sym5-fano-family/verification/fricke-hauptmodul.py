#!/usr/bin/env python3
"""The parameter z is the Hauptmodul of X_0(3) and z -> 729/z is the Fricke involution.

Exact integer and rational arithmetic only (standard library).  Ergodis has no
power-series layer, so the q-expansion identities are checked here directly.

Checks (rem:fricke in the manuscript):
 1. With t = (eta(tau)/eta(3 tau))^12 = q^-1 prod (1-q^n)^12/(1-q^(3n))^12 and
    j = E4^3/Delta,
        j(tau)   = (t+27)(t+243)^3/t^3,   j(3 tau) = (t+27)(t+3)^3/t.
    Each difference is a rational function of t with poles only at t = oo and
    t = 0 (the two cusps), of the shape a t + ... + e t^-3 for the first and
    a t^3 + ... + e t^-1 for the second.  Its q-expansion is triangular in
    these terms, so vanishing through q^3 (first) and q^1 (second) forces it to
    be zero.  We check NTERMS coefficients, far beyond those bounds.
 2. j(E_u) = (z+27)(z+243)^3/z^3 (the closed form of cm-exclusion.py) is the
    first expression at t = z, and the root curve R_z of the companion paper
    has j = (z+27)(z+3)^3/z, the second.  Under z -> 729/z the two closed forms
    are exchanged (identity of rational functions, checked as polynomials).
 3. Writing z = (5u^2-729)/(u^2-5): (5z-729)/(z-5) = u^2 and
    delta(z) = 9(5z-729)/(z^2(z-5)) = c^2 with c = 3u/z.  So the u-line is the
    double cover of the z-line branched over z = 5 and z = 729/5, a Fricke
    orbit.
Replay (paper root):
  python3 -I verification/fricke-hauptmodul.py | cmp - verification/fricke-hauptmodul.txt
"""
from fractions import Fraction as Fr

NTERMS = 40


def mul(a, b):
    out = [0] * NTERMS
    for i, x in enumerate(a):
        if x:
            for j in range(NTERMS - i):
                out[i + j] += x * b[j]
    return out


def inv(a):
    assert a[0] == 1
    out = [0] * NTERMS
    out[0] = 1
    for n in range(1, NTERMS):
        out[n] = -sum(a[k] * out[n - k] for k in range(1, n + 1))
    return out


def power(a, e):
    out = [1] + [0] * (NTERMS - 1)
    for _ in range(e):
        out = mul(out, a)
    return out


def euler(step):
    """prod_{n>=1} (1 - q^(step*n)) truncated."""
    out = [1] + [0] * (NTERMS - 1)
    for n in range(1, NTERMS):
        if step * n >= NTERMS:
            break
        f = [0] * NTERMS
        f[0] = 1
        f[step * n] = -1
        out = mul(out, f)
    return out


def sigma3(n):
    return sum(d ** 3 for d in range(1, n + 1) if n % d == 0)


def subst_q3(a):
    out = [0] * NTERMS
    for i, x in enumerate(a):
        if 3 * i < NTERMS:
            out[3 * i] = x
    return out


def lin(a, c):
    """a + c*q."""
    out = list(a)
    out[1] += c
    return out


E4 = [1] + [240 * sigma3(n) for n in range(1, NTERMS)]
J = mul(power(E4, 3), inv(power(euler(1), 24)))      # q * j(tau)
assert J[:4] == [1, 744, 196884, 21493760]
P = mul(power(euler(1), 12), inv(power(euler(3), 12)))  # q * t
assert P[:3] == [1, -12, 54]

out = []
# j(tau) t^3 = (t+27)(t+243)^3, both sides times q^4
lhs = mul(J, power(P, 3))
rhs = mul(lin(P, 27), power(lin(P, 243), 3))
assert lhs == rhs
out.append(f"check1a j(tau) = (t+27)(t+243)^3/t^3 through q^{NTERMS - 5}: ok")
# j(3 tau) t = (t+27)(t+3)^3, both sides times q^4
lhs = mul(subst_q3(J), P)
rhs = mul(lin(P, 27), power(lin(P, 3), 3))
assert lhs == rhs
out.append(f"check1b j(3tau) = (t+27)(t+3)^3/t through q^{NTERMS - 5}: ok")


def jE(z): return (z + 27) * (z + 243) ** 3 / z ** 3
def jR(z): return (z + 27) * (z + 3) ** 3 / z


# Both sides of each identity in check 2 are rational functions of degree at
# most 4 in z; cross-multiplied numerators have degree at most 8, so agreement
# at more than 8 points is an identity.
samples = [Fr(k, 7) for k in range(1, 40)]
for z in samples:
    assert jE(Fr(729) / z) == jR(z)
    assert jR(Fr(729) / z) == jE(z)
out.append("check2 jE(729/z) = jR(z) and jR(729/z) = jE(z) at 39 points (degree <= 8): ok")


def z_of(u): return (5 * u * u - 729) / (u * u - 5)


# (5z-729)/(z-5) and c^2 are rational functions of u of degree at most 8 in u;
# agreement at more than 16 points proves the identities.
for k in range(1, 60):
    u = Fr(k, 11)
    if u * u == 5 or 5 * u * u == 729:
        continue
    z = z_of(u)
    assert (5 * z - 729) / (z - 5) == u * u
    c = 3 * u / z
    assert 9 * (5 * z - 729) / (z * z * (z - 5)) == c * c
out.append("check3 (5z-729)/(z-5) = u^2 and delta(z) = (3u/z)^2 at 59 points (degree <= 16): ok")
out.append("branch points of u -> z: z = 5 and z = 729/5, exchanged by z -> 729/z")
print("\n".join(out))
