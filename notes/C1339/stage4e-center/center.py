"""A5 invariants of the glued integral period lattices, by native field ranks."""

from itertools import product
import subprocess
import sys
from pathlib import Path
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "stage4e-pilot"))
from lattice import T, build


def permutation_matrix(images):
    basis = sp.eye(5).row_join(-sp.ones(5, 1))
    return sp.Matrix.hstack(*(basis[:, i] for i in images[:5]))


def rank(driver, matrix, p):
    data = " ".join(str(int(x) % p) for x in matrix)
    request = f"{p} {matrix.rows} {matrix.cols} {data}\n"
    proc = subprocess.run(
        [driver], input=request, text=True, capture_output=True, check=True
    )
    return int(proc.stdout)


def theta_orbits(gens, driver):
    words = list(product(range(3), repeat=5))
    index = {word: i for i, word in enumerate(words)}

    def reduce_vector(vector):
        return tuple(int(x) % 3 for x in vector)

    permutations = [
        [index[reduce_vector(g * sp.Matrix(word))] for word in words] for g in gens
    ]
    remaining = set(range(len(words)))
    orbits = []
    while remaining:
        start = min(remaining)
        orbit, stack = {start}, [start]
        while stack:
            i = stack.pop()
            for perm in permutations:
                j = perm[i]
                if j not in orbit:
                    orbit.add(j)
                    stack.append(j)
        orbits.append(orbit)
        remaining.difference_update(orbit)
    negative = [index[tuple(-v % 3 for v in word)] for word in words]
    self_paired = sum({negative[i] for i in orbit} == orbit for orbit in orbits)
    # Stack the permutation-minus-identity equations over a prime away from 60.
    rows = []
    for perm in permutations:
        for i, j in enumerate(perm):
            row = [0] * len(words)
            row[i] += 1
            row[j] -= 1
            rows.append(row)
    independent = rank(driver, sp.Matrix(rows), 7)
    print("Schrodinger orbit reps, sizes:", [(words[min(o)], len(o)) for o in orbits])
    print(
        f"permutation.fixed={len(words) - independent} inversion_fixed_orbits={self_paired}"
    )
    assert len(words) - independent == len(orbits) == 15 and self_paired == 3


def main():
    # Labels are infinity,0,1,2,3,4. Translation and inversion generate PSL2(5).
    gens = [
        permutation_matrix([0, 2, 3, 4, 5, 1]),
        permutation_matrix([1, 0, 5, 3, 4, 2]),
    ]
    # Inversion is x |-> -1/x (in particular 2 and 3 are fixed).
    assert gens[0] ** 5 == gens[1] ** 2 == (gens[0] * gens[1]) ** 3 == sp.eye(5)
    theta_orbits(gens, sys.argv[1])
    for graph in [T, (T * T).applyfunc(lambda x: x % 2)]:
        for line in ["a", "b"]:
            basis = build(graph, line)
            actions = [basis.inv() * sp.diag(g, g) * basis for g in gens]
            assert all(x.q == 1 for action in actions for x in action)
            equations = sp.Matrix.vstack(*(a - sp.eye(10) for a in actions))
            dimensions = [10 - rank(sys.argv[1], equations, p) for p in [2, 3, 5]]
            print(
                f"sheet={1 if graph == T else 2} line={line} fixed_dims_2_3_5={dimensions}"
            )


if __name__ == "__main__":
    main()
