#!/usr/bin/env python3
"""Certify the four-coordinate degrees of the signed mixed pushforwards."""

import argparse
from collections import Counter
from itertools import combinations, permutations, product
import json
from math import prod
from pathlib import Path
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
PRIME = 11
COORDINATES = range(5)
LEFT_ROWS = tuple(combinations(range(4), 2))
ORDERS = tuple(permutations(range(4)))


def gram(stars):
    return tuple(
        tuple(sum(a * b for a, b in zip(left, right, strict=True)) for right in stars)
        for left in stars
    )


def scaled_allocations(left, right):
    return tuple(
        tuple(
            tuple(6 * value for value in left[row])
            if row in left_rows
            else tuple(2 * value for value in right[row])
            for row in range(4)
        )
        for left_rows in LEFT_ROWS
    )


def residue_determinants(matrices, library):
    # Vary the last entry in each leading block. The rank drops at exactly
    # one value when the preceding block is invertible. The cofactor is
    # that preceding determinant, beginning with the empty determinant 1.
    queries = {}
    groups = []
    for matrix in matrices:
        blocks = []
        for size in range(1, len(matrix) + 1):
            entries = tuple(value % PRIME for row in matrix[:size] for value in row[:size])
            variants = [(size, *entries[:-1], value) for value in range(PRIME)]
            blocks.append((entries[-1], variants))
            for query in variants:
                queries.setdefault(query, len(queries))
        groups.append(blocks)
    if library is None:
        return [leibniz(matrix) % PRIME for matrix in matrices], len(queries)
    payload = "".join(" ".join(map(str, query)) + "\n" for query in queries)
    with tempfile.TemporaryDirectory(prefix="mixed-degrees-") as directory:
        runner = Path(directory) / "rank"
        subprocess.run(
            [
                "rustc", "--edition=2024", str(HERE / "degrees-native.rs"),
                "--extern", f"ergodis={library}",
                "-L", f"dependency={library.parent}", "-o", str(runner),
            ],
            check=True,
        )
        result = subprocess.run(
            [str(runner)], input=payload, text=True, check=True, capture_output=True
        )
    ranks = list(map(int, result.stdout.splitlines()))
    assert len(ranks) == len(queries)
    determinants = []
    for matrix, blocks in zip(matrices, groups, strict=True):
        determinant = 1
        for size, (entry, variants) in enumerate(blocks, 1):
            zeros = [
                value for value, query in enumerate(variants)
                if ranks[queries[query]] < size
            ]
            assert len(zeros) == 1, (matrix, size, zeros)
            determinant = determinant * (entry - zeros[0]) % PRIME
        determinants.append(determinant)
    return determinants, len(queries)


def leibniz(matrix):
    return sum(
        (-1) ** sum(order[i] > order[j] for i, j in combinations(range(4), 2))
        * prod(matrix[row][column] for row, column in enumerate(order))
        for order in ORDERS
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--portable", action="store_true", help="replay with Python alone")
    args = parser.parse_args()

    stars = [[int(i == j) - int(j == 5) for j in range(6)] for i in COORDINATES]
    cases = Counter()
    allocations = {}
    for omitted in COORDINATES:
        retained = tuple(i for i in COORDINATES if i != omitted)
        left = gram([stars[i] for i in retained])
        for signs in product((-1, 1), repeat=5):
            retained_signs = tuple(signs[i] for i in retained)
            right = tuple(
                tuple(int(i == j) + a * b for j, b in enumerate(retained_signs))
                for i, a in enumerate(retained_signs)
            )
            for permutation in permutations(COORDINATES):
                signed_stars = [
                    [signs[i] * value for value in stars[permutation[i]]] for i in retained
                ]
                assert gram(signed_stars) == right
                cases[retained_signs] += 1
            allocations[retained_signs] = scaled_allocations(left, right)

    matrices = tuple(dict.fromkeys(matrix for rows in allocations.values() for matrix in rows))
    library = None if args.portable else args.library.resolve()
    residues, query_count = residue_determinants(matrices, library)
    native = dict(zip(matrices, residues, strict=True))

    rows = []
    for signs, matrices in sorted(allocations.items()):
        terms = [leibniz(matrix) for matrix in matrices]
        native_terms = [native[matrix] for matrix in matrices]
        degree = sum(terms)
        # det((a+b)I+a11^T+bss^T)=5(a+b)^4+(16-k^2)ab(a+b)^2,
        # with a=6x, b=2y, k=sum(signs).
        assert degree == 144 * (62 - 2 * sum(signs) ** 2)
        assert native_terms == [term % PRIME for term in terms]
        residue = sum(native_terms) % PRIME
        assert residue != 0
        rows.append({
            "retained_signs": signs,
            "group_elements_and_omissions": cases[signs],
            "row_selection_determinants": terms,
            "native_row_selection_residues": native_terms,
            "degree": degree,
            "degree_mod_11": residue,
        })

    frequencies = Counter()
    for row in rows:
        frequencies[row["degree"]] += row["group_elements_and_omissions"]
    result = {
        "prime": PRIME,
        "scales": [6, 2],
        "group_elements_and_omissions": sum(cases.values()),
        "native_rank_queries": query_count,
        "degree_frequencies": dict(sorted(frequencies.items())),
        "rows": rows,
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if args.check:
        assert encoded == (HERE / "degrees.json").read_text()
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
