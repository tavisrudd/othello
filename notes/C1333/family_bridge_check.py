"""Exact small checks for the reciprocal family; Python standard library only."""
from fractions import Fraction as Q
from math import comb
import json


def rank(rows):
    a = [[Q(x) for x in row] for row in rows]
    r = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        a[r] = [v / a[r][col] for v in a[r]]
        for i in range(len(a)):
            if i != r:
                c = a[i][col]
                a[i] = [v - c*w for v, w in zip(a[i], a[r])]
        r += 1
    return r

# Basis x^(5-i)y^i. Substitute (x+y,y) and (x,x+y).
upper = [[comb(5-j, i-j) if j <= i else 0 for j in range(6)] for i in range(6)]
lower = [[comb(j, i) if i <= j else 0 for j in range(6)] for i in range(6)]
for i in range(6):
    upper[i][i] -= 1
    lower[i][i] -= 1
assert rank(upper) == rank(lower) == 5
assert rank(upper + lower) == 6


def z_of(u):
    return (5*u*u-729)/(u*u-5)


def quotient(z):
    d = z-5
    return (-27*d*d*(z+27)*(z+243),
            54*d**3*(z+27)*(z*z-486*z-19683))


def root(z):
    d = z-5
    return (-27*d*d*(z+3)*(z+27),
            54*d**3*(z+27)*(z*z+18*z-27))

# These are independent exact evaluations, not a symbolic identity proof.
for n in range(1, 33):
    u = Q(n)
    z = z_of(u)
    w = 729/z
    c = 3*u/z
    a, b = quotient(z)
    assert root(w) == (a*c**4, b*c**6)
    assert z_of(27/u) == w
    assert z_of(-u) == z
    assert (5*z-729)/(z-5) == u*u

def j_of(u):
    z = z_of(Q(u))
    return (z+27)*(z+243)**3/z**3

assert j_of(7) != j_of(4)
assert z_of(Q(7)) == -11
assert (0*0-1*3) % 7 == 4
print(json.dumps({"fixed_space_dimensions": [1, 1, 0],
                  "rational_parameters_checked": list(range(1, 33)),
                  "j_at_7": str(j_of(7)), "j_at_4": str(j_of(4)),
                  "seed_minor_mod_7": 4}, sort_keys=True, indent=2))
