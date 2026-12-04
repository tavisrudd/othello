"""Construct the integral quotient maps and send their reductions to Ergodis."""
import importlib.util
import subprocess
import sys
from pathlib import Path


def load_symmetric_action():
    source = Path(__file__).resolve().parents[1] / "stage4c-torsion" / "replay.py"
    spec = importlib.util.spec_from_file_location("torsion_replay", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.symmetric_matrix


def equations(matrix):
    return [[entry - int(i == j) for j, entry in enumerate(row)]
            for i, row in enumerate(matrix)]


def rank(prime, rows):
    entries = " ".join(str(x % prime) for row in rows for x in row)
    request = f"{prime} {len(rows)} {len(rows[0])} {entries}\n"
    reply = subprocess.run([sys.argv[1]], input=request, text=True,
                           capture_output=True, check=True)
    return int(reply.stdout)


def main():
    # Each distinct tensor word occurs once in its orbit sum.
    diagonal = [0] * 6
    for word in range(32):
        diagonal[word.bit_count()] += 1
    print("Orbit sums in the symmetric quotient:", *diagonal)
    assert diagonal == [1, 5, 10, 10, 5, 1]
    inclusion = [[v if i == j else 0 for j in range(6)]
                 for i, v in enumerate(diagonal)]
    for prime, expected_defect in [(2, 2), (3, 0), (5, 4)]:
        defect = 6 - rank(prime, inclusion)
        assert defect == expected_defect
        assert all(x % (prime * prime) != 0 for x in diagonal)
        print(f"p={prime}: dimension of quotient modulo p = {defect}")
    action = load_symmetric_action()
    cubic = equations(action((0, 1, 1, 1)))
    reflection = equations(action((0, 1, 1, 0)))
    over_k = 6 - rank(2, cubic)
    over_q = 6 - rank(2, cubic + reflection)
    norm_rank = over_k - over_q  # 1+b = b-1 in characteristic two
    cohom_dim = over_q - norm_rank
    assert (over_k, over_q, cohom_dim) == (2, 1, 0)
    print(f"Marked field fixed dimension = {over_k}; rational fixed dimension = {over_q}")
    print(f"H^1(C2, marked-field torsion) dimension = {cohom_dim}")


if __name__ == "__main__":
    main()
