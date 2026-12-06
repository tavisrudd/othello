"""Arithmetic on imported progression inputs; no geometric inference."""
from fractions import Fraction
assert 5 * 23 * 97 == 11155
rows = ((0, 1), (3, 0))
assert (rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0]) % 7 == 4
value = Fraction(10044,125)
assert value.numerator * pow(value.denominator,-1,7) % 7 == 1
print("progression modulus=11155=5*23*97; seed graph determinant=4 mod7; seed det(1-F5)=10044/125=1 mod7")
