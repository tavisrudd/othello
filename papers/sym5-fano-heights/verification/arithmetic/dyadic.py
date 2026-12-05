"""Exact controls for the dyadic lattice quotient, model change and scalar accounting."""
import itertools
import subprocess
import sys
from fractions import Fraction
from math import comb, prod

from saturation import portable_rank


def rank(matrix):
    if sys.argv[1] == "--portable":
        return portable_rank(2, matrix)
    entries = " ".join(str(x % 2) for row in matrix for x in row)
    job = f"2 {len(matrix)} {len(matrix[0])} {entries}\n"
    return int(subprocess.run([sys.argv[1]], input=job, text=True,
                              check=True, capture_output=True).stdout)


def quotient():
    # g: x -> y, y -> x+y. Column i represents g(x^(5-i) y^i).
    g = [[sum(comb(i, k) for k in range(i + 1) if 5 - i + k == j) % 2
          for i in range(6)] for j in range(6)]
    killed = [i for i in range(6) if comb(5, i) % 2]
    retained = [i for i in range(6) if i not in killed]
    assert all(g[j][i] == 0 for i in killed for j in retained)
    action = [[g[j][i] for i in retained] for j in retained]
    diff = [[(x - int(i == j)) % 2 for j, x in enumerate(row)]
            for i, row in enumerate(action)]
    assert rank(diff) == 2
    fixed = [v for v in itertools.product(range(2), repeat=2)
             if all(sum(x*y for x, y in zip(row, v)) % 2 == 0 for row in diff)]
    assert fixed == [(0, 0)]
    print("dyadic quotient: retained", retained, "order-three action", action,
          "fixed dimension 0")


def model():
    # For y'^2 = x'^3+x'^2-77x'-289, substitute x'=1+u^2 X, y'=2+4Y.
    # u=pi^2, pi^3=2. Each pair is rational multiplier and pi exponent.
    taylor = (1+1-77-289-4, 3+2-77, 3+1, 1)
    coefficients = []
    for j, value in enumerate(taylor):
        power, residual = divmod(4*j, 3)
        coefficients.append((Fraction(value * 2**power, 16), residual))
    assert coefficients == [(-23, 0), (-9, 1), (1, 2), (1, 0)]
    cubic_disc = 1**2 * (-77)**2 - 4*(-77)**3 - 4*1**3*(-289) - 27*(-289)**2 + 18*1*(-77)*(-289)
    assert 16*cubic_disc // (2**8) == -11**3
    points = 1 + sum((y*y + y - x**3 - 1) % 2 == 0
                     for x, y in itertools.product(range(2), repeat=2))
    assert points == 3
    assert sum((2*j-5)*Fraction(2, 3) for j in (3, 4, 5)) == 6
    print("degree-six model: Y^2+Y=X^3+pi^2 X^2-9pi X-23, Delta=-1331, #F2=3, tangent determinant valuation 6")


def ramification_at_eleven():
    # On T/2 the chosen Frobenius lift and tame generator are the same transvection.
    difference = [[comb(j, i)*3**(j-i) if i < j else 0 for j in range(6)]
                  for i in range(6)]
    fixed_lifts = [[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 1, 0], [0, 1, 0, 0, 1, 0]]
    assert 6 - rank(difference) == rank(fixed_lifts) == 3
    for lift in fixed_lifts:
        boundary = [sum(x*y for x, y in zip(row, lift)) for row in difference]
        assert all(x % 2 == 0 for x in boundary)
        assert boundary[3] % 4 == 0
    print("at 11: three independent invariant halves; projected inertia boundaries have zero top coordinate")


def multiply_in_cubic(left, right):
    result = [0]*5
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i+j] += a*b
    for i in (4, 3):
        value = result[i]
        result[i-1] += value
        result[i-2] -= value
        result[i-3] -= value
    return result[:3]


def cubic_unit():
    # theta^3 = theta^2-theta-1. Check f(e) by Horner's rule.
    e = [-4, 8, -5]
    value = [1, 0, 0]
    for coefficient in (-1, -77, 289):
        value = multiply_in_cubic(value, e)
        value[0] += coefficient
    assert value == [0, 0, 0]
    a, b, c = -1, 1, 1
    disc = a*a*b*b - 4*b**3 - 4*a**3*c - 27*c*c + 18*a*b*c
    assert disc == -44
    assert (2**3-2**2+2+1) % 7 == 0 and (3*2**2-2*2+1) % 7 != 0
    assert pow(-2, 3, 7) == 6
    print("cubic: f(-5*theta^2+8*theta-4)=0; discriminant -44; -theta nonsquare at (7,theta-2)")


def bookkeeping():
    fixed_at_eleven = prod((4, 81, 5))
    known = Fraction(fixed_at_eleven * 2, 11**3 * 2 * 2)
    center = Fraction(1, 2**13 * 11**3)
    assert known == Fraction(810, 1331)
    assert known / center == 2**14 * 3**4 * 5
    residual = known / center / 180**2
    assert residual == Fraction(2**10, 5)
    print("known prefactor 810/1331; recognized I^2/s prefactor 2^14*3^4*5; (I/180)^2/s prefactor 2^10/5")


if __name__ == "__main__":
    quotient()
    model()
    ramification_at_eleven()
    cubic_unit()
    bookkeeping()
