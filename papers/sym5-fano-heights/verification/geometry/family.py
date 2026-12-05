"""Exact controls in a fixed period frame. The rank executable uses Ergodis."""
from fractions import Fraction
from math import comb
import subprocess
import sys

p = 7
gauge = [[1, 5, 0, 0], [0, 1, 4, 0], [0, 0, 1, 3]]
tangent = [[int(i == j) for j in range(5)] for i in range(5)]
interpolation = [[pow(i, j, p) for j in range(6)] for i in range(6)]
cases = [
    ("elliptic tangent with five slots", tangent, 5),
    ("projected middle Higgs map", [[3]], 1),
    ("three canonical gauge relations", gauge, 3),
    ("six distinct interpolation nodes", interpolation, 6),
]
rows = []
for _, matrix, _ in cases:
    data = [x % p for row in matrix for x in row]
    rows.append(" ".join(map(str, [p, len(matrix), len(matrix[0]), *data])))
answer = subprocess.run([sys.argv[1]], input="\n".join(rows) + "\n", text=True,
                        check=True, capture_output=True)
ranks = list(map(int, answer.stdout.splitlines()))
assert ranks == [expected for _, _, expected in cases]
for (name, _, _), rank in zip(cases, ranks):
    print(f"F7 rank, {name} = {rank}")

weights = [60, -12, 3, -1]
assert all(sum(a*b for a, b in zip(row, weights)) == 0 for row in gauge)
print("primitive differential numerator =", *weights)
real_derivative = Fraction(3 * comb(5, 2), 32)
assert real_derivative == Fraction(15, 16)
print("flat imaginary lift at tau=i, real derivative coefficient =", real_derivative)
def z(u_squared):
    return Fraction(5*u_squared - 729, u_squared - 5)
assert z(-27) == 27 and z(49) == -11
assert Fraction(9*(-27), 27**2) == Fraction(-1, 3)
print("CM z = 27, twist scale squared = -1/3, target z at u=7 = -11")
print("diagonal multiplier 3^5 =", 3**5)
