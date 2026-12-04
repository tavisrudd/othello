"""Arithmetic and local monodromy controls for the sunrise comparison."""
from fractions import Fraction as F
from math import comb
import subprocess
import sys

# Act on homogeneous monomials X^(5-j)Y^j by Y -> Y + X.
sym = [[(comb(j, i) if i < j else 0) for j in range(6)] for i in range(6)]
conifold = [[int(i == 0 and j == 1) for j in range(6)] for i in range(6)]
commands = []
for matrix in [sym, conifold]:
    commands.append('7 6 6 ' + ' '.join(str(v % 7) for row in matrix for v in row))
native = subprocess.run([sys.argv[1]], input='\n'.join(commands)+'\n',
                        capture_output=True, text=True, check=True)
assert list(map(int, native.stdout.split())) == [5, 1]
print("Ergodis ranks mod 7: Sym^5(T)-1 = 5, conifold T-1 = 1")

def z(t):
    return 729*(t-1)/(t**2*(t-9))

def short(a, b):
    # Complete the cube in y^2 = x^3 + ax^2 + bx.
    return b-a*a/3, 2*a**3/27-a*b/3

def pencil(s):
    return (-27*(s-5)**2*(s+27)*(s+243),
            54*(s-5)**3*(s+27)*(s*s-486*s-19683))

def delta(t):
    return -2916*(t-3)*(z(t)-5)/(t**2*(t-9))

# These rational identities have only the denominator powers listed in the
# README. Distinct exact evaluations exceed the numerator degree bounds.
for i in range(10, 74):
    t=F(i)
    s=z(t)
    a,b=short((t*t-6*t-3)/4,t)
    assert pencil(s) == (delta(t)**2*a, delta(t)**3*b)
    assert (s+27)*(s+243)**3/s**3 == ((t-3)*(t**3-9*t*t+3*t-3))**3/((t-9)*(t-1)**3*t*t)
    assert delta(t)*(t-3)**2 == -108*(s-5)*(s+27)
print("j-map, both short coefficients and twist square class: exact rational identities")

f = lambda x: x**3-x*x-77*x+289
n = 1 + sum((y*y-f(x)) % 5 == 0 for x in range(5) for y in range(5))
assert n == 9
values=[(11*t**3-99*t*t+729*t-729)%5 for t in range(5)]
assert 0 not in values
print("176c2 at 5: group order =", n, "; target cover cubic mod 5 values =", *values)
t=F(-3)
assert z(t)==27 and delta(t)==-11*18**2
for s in [F(-11), F(27)]:
    square_class = -3*(s-5)*(s+27)
    if s == -11:
        assert square_class == 3*16**2
    else:
        assert square_class == -11*18**2
for n in range(4):
    assert n**3-9*n*n-27*n+27 == (n+3)*(n*n-12*n+9)
assert short(F(6),F(-3)) == (-15,22)
print("target marked field: cubic root plus sqrt(3); CM t=-3, twist class -11")
print("CM sunrise short model: y^2 = x^3 - 15x + 22")
