"""Test the x-coordinate action on the entire nonzero 29-torsion."""
import csv
import sys
from math import isqrt
from functools import cache
from flint import nmod_poly


def witness(p, a):
    x = nmod_poly([0, 1], p)
    b2, b4, b6, b8 = -4, -154, 1156, -7085
    d = 4*x**3 + b2*x**2 + 2*b4*x + b6
    initial = [0*x, x**0, x**0,
               3*x**4+b2*x**3+3*b4*x**2+3*b6*x+b8,
               2*x**6+b2*x**5+5*b4*x**4+10*b6*x**3+10*b8*x**2
               +(b2*b8-b4*b6)*x+(b4*b8-b6**2)]

    @cache
    def f(n):
        # Divide even division polynomials by 2y.
        if n < 5:
            return initial[n]
        m = n//2
        if n % 2 == 0:
            return f(m)*(f(m+2)*f(m-1)**2-f(m-2)*f(m+1)**2)
        left = f(m+2)*f(m)**3
        right = f(m-1)*f(m+1)**3
        return left-d**2*right if m % 2 else d**2*left-right

    h = f(29)
    assert h.degree() == 420 and int(h[420]) == 29 and h.gcd(h.derivative()).degree() == 0
    # Frobenius to the seventh power fixes either one line or the full plane.
    fixed = (x.pow_mod(p**7, h)-x).gcd(h).degree()
    assert fixed in (14, 420)
    b = min(a, 29-a)
    den = f(b)**2 * (1 if b % 2 else d)
    num = f(b-1)*f(b+1) * (d if b % 2 else 1)
    assert den.gcd(h).degree() == 0
    matches = ((x.pow_mod(p, h)-x)*den + num).gcd(h).degree()
    assert fixed == matches
    return fixed, matches


print("prime,trace,root,fixed_x,matched_x")
for row in csv.reader(open(sys.argv[1])):
    p, ap, a = map(int, row)
    fixed, matches = witness(p, a)
    print(f"{p},{ap},{a},{fixed},{matches}")
    if fixed == 420:
        assert (p, ap, a) == (12862609, -766, 23)
        assert all(p % j for j in range(2, 1 + isqrt(p)))
        assert all(pow(d, (p-1)//2, p) == 1 for d in (5, -33, 3))
        assert pow(a, 7, 29) == 1 and a != 1 and (ap-2*a) % 29 == 0 and (p-a*a) % 29 == 0
        break
else:
    raise ValueError("no witness")
