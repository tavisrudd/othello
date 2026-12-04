"""Exact controls for the branch jets, reflection kernel and CM frame freedom."""
from fractions import Fraction as F
from math import comb
import subprocess
import sys


def rank(matrix):
    words = [7, len(matrix), len(matrix[0])]
    words.extend(value % 7 for row in matrix for value in row)
    run = subprocess.run([sys.argv[1]], input=" ".join(map(str, words)) + "\n",
                         capture_output=True, text=True, check=True)
    return int(run.stdout.strip())


# T(e)=f, T(f)=-e+f, a representative of the type-II conjugacy class.
# Columns record coefficients in e^(5-i) f^i.
monodromy = [[0]*6 for _ in range(6)]
for i in range(6):
    for k in range(i+1):
        monodromy[5-k][i] = (-1)**k * comb(i, k)


def multiply(left, right):
    return [[sum(a*b for a, b in zip(row, column)) for column in zip(*right)]
            for row in left]


cube = multiply(multiply(monodromy, monodromy), monodromy)
identity = [[int(i == j) for j in range(6)] for i in range(6)]
assert all(cube[i][j] == -identity[i][j] for i in range(6) for j in range(6))
difference = [[one-t for one, t in zip(row, other)] for row, other in zip(identity, monodromy)]
assert rank(difference) == 6
print("Type-II monodromy: T^3 = -Id over Z; rank(Id-T) mod 7 = 6")

edge = [[0, 0, 0, 0, 0, 1], [27**j for j in range(6)]]
assert rank(edge) == 2
# Four low-degree multiples of (X-27) are a characteristic-zero kernel basis.
kernel = [[int(i == j+1) - 27*int(i == j) for i in range(6)] for j in range(4)]
assert rank(kernel) == 4
assert all(sum(a*b for a, b in zip(row, vector)) == 0 for row in edge for vector in kernel)
print("Midpoint coefficient map and kernel controls, ranks mod 7: 2, 4")

# Solve away the r^-6 E0 pole for tau-tau0 = r^2. E_j'=2(5-j)r E_(j+1).
c0 = F(1, 5)
c1 = 10*c0/3
c2 = 8*c1
assert (1-5*c0, 10*c0-3*c1, 8*c1-c2) == (0, 0, 0)
assert 6*c2 == 32
print("Ramified-chart middle Higgs coefficient for unit polar input: 32")


def base_z(square):
    return F(5*square-729, square-5)


def chordal_square(x, y, a, b):
    return ((x-a)**2 + (y-b)**2) / ((1+x*x+y*y)*(1+a*a+b*b))


assert base_z(49) == -11 and base_z(-27) == 27
assert -base_z(49)/11 == 1 and -base_z(-27)/11 == F(-27, 11)
print("Cusp-supported scalar -z/11: target 1, CM -27/11")
# Paired point-charge controls with different locations and signs.
# Equality of squared distances is exactly equality of the logarithmic kernels.
pairs = [(F(1), F(2)), (F(-7, 3), F(5, 2)), (F(3, 7), F(-11, 5))]
for j in range(1, 33):
    y = F(j, 4)
    assert 5 < base_z(-y*y) < F(729, 5)
    for a, b in pairs:
        assert chordal_square(0, y, a, b) == chordal_square(0, y, -a, b)
print("Reflection controls on lifted zero arc: 32 nodes x 3 paired sources, all exact")
