"""Finite comparisons of the local quintic operators over F_7."""
from subprocess import run
from sys import argv

def matrix(entry):
    return [[entry(i, j) % 7 for j in range(6)] for i in range(6)]

# 2 generates the cube roots in F_7. In the untwisted tame model
# Frobenius exchanges a basis pair by e -> f and f -> -e.
operators = [
    ("11: monodromy", matrix(lambda i, j: j if i + 1 == j else 0), 5),
    ("2: wild scalar minus identity", matrix(lambda i, j: -2 * (i == j)), 6),
]
for eigenvalue in (1, 2, 4):
    operators.append((f"2: tame operator minus {eigenvalue}",
                      matrix(lambda i, j: (i == j) * (pow(2, (5 - 2*j) % 3, 7) - eigenvalue)), 4))

data = "".join("7 6 6 " + " ".join(str(x) for row in op for x in row) + "\n"
               for _, op, _ in operators)
ranks = list(map(int, run([argv[1]], input=data, text=True, capture_output=True, check=True).stdout.split()))
if ranks != [expected for _, _, expected in operators]:
    raise ValueError(ranks)
for (label, _, _), rank in zip(operators, ranks):
    print(f"{label}: rank {rank}, kernel dimension {6-rank}")
