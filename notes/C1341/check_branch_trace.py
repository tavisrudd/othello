"""Check the two absolute branch coefficients in the marked de Rham convention."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from sympy import Matrix, Poly, Rational, cancel, symbols

p, q = symbols("p q")
slots = tuple(range(5))
quartic = Matrix([
    sum(comb(2, j) * comb(2, i - j) * p**j * q**(i-j)
        for j in range(max(i - 2, 0), min(i, 2) + 1)) / comb(4, i)
    for i in slots
])
columns = Matrix.hstack(quartic, Matrix([p**i for i in slots]),
                        Matrix([q**i for i in slots]))
coefficient_sum = F(0)
for triple in combinations(slots, 3):
    l, m = [i for i in slots if i not in triple]
    minor = columns.extract(triple, range(3)).det()
    test = Poly(cancel(2 * minor / (q-p)**2), p, q)
    assert test.degree(p) <= 4 and test.degree(q) <= 4
    assert (test.as_expr() + test.as_expr().xreplace({p:q, q:p})).expand() == 0
    indices = triple + (l, m)
    inversions = sum(i > j for i, j in combinations(indices, 2))
    coefficient = F(test.coeff_monomial(p**(4-l)*q**(4-m)))
    coefficient_sum += (-1)**(inversions+l+m) * coefficient / (comb(4,l)*comb(4,m))
assert coefficient_sum == F(-25,24)
t = symbols("t")
k = -t/48
det = Rational(1280,243)*t - Rational(2048,81)
lam = 9*(t+3)/2
assert Poly(k*det*lam**2+36,t).rem(Poly(t**2-3*t-9,t)).is_zero
cup = 4
chordal = 2 * (-36) * coefficient_sum / cup**3
cusp = 2 * 10 * F(-9,4) / cup**3
leading = 8*2880**3 * chordal
at27 = cusp / (4*F(-1,5184)**3) * F(704*22**4,3)
assert (chordal,cusp) == (F(75,64), F(-45,64))
assert (leading,at27) == (223948800000, 1346200212461322240)
ratio = at27/leading
assert ratio == F(3756997728,625)
print(f"Contraction {coefficient_sum}; marked jets {chordal}, {cusp}")
print(f"Leading coefficient {leading}; value at 27 {at27}; ratio {ratio}")
