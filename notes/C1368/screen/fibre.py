"""Orientation and marked charts for the third comparison."""
from fractions import Fraction

U = Fraction(3)
Z = (5*U*U - 729)/(U*U - 5)
W = 729/Z
C = 3*U/Z
TARGET = (26136, 20555964)
SCALE = 24
PRIMES = (349, 359)


def mod(q, p):
    q = Fraction(q)
    return q.numerator * pow(q.denominator, -1, p) % p


def small_root(q, p):
    roots = [i for i in range(1, (p+1)//2) if i*i % p == mod(q, p)]
    root, = roots
    return root


MARKINGS = {p: {name: small_root(q, p) for name, q in (("z", Z), ("w", W))}
            for p in PRIMES}
