from fractions import Fraction
from math import factorial

# Conservative rational form of the C1345 rotated-contour tail bound.
N = 317499070821433344
assert 564000000**2 > N
assert 564000000 * 100**3 < 2300000 * (2 * 314)**3
assert 1 - Fraction(11, 70)**2 / 2 > Fraction(49, 50)

# At 29 the reduced cubic has a double root at 15, with distinct rational tangents.
prime, root = 29, 15
assert (root**3 - 3024*root - 26136) % prime == 0
assert (3*root**2 - 3024) % prime == 0
assert 3*root % prime == 4**2 % prime != 0

def bound(m, c):
    return Fraction(1080 * 2300000**c * factorial(c) * factorial(c+1)
                    * factorial(c+2) * 50**(3*c+6),
                    2 * c * 49**(3*c+6) * m**(c-1))

b = bound(24000000000, 20)
assert b < Fraction(15, 10**10)
print('L(3) truncation error < 1.5e-9 at 24,000,000,000 terms')
print('Rational upper bound:', b)
