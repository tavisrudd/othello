"""Construct the finite orbit, commutant and dyadic eigenline tests."""
import argparse
from itertools import product
from pathlib import Path
import subprocess


GENERATORS = ((0, 2, 4, 1, 5, 3), (1, 0, 3, 2, 4, 5))
J = ((0, 1, 1, 0), (1, 0, 0, 1), (0, 1, 1, 1), (1, 0, 1, 1))
TAO = ((2, 2, 1, 1), (3, 0, 3, 1), (2, 1, 0, 2), (3, 1, 1, 0), (0, 2, 3, 2))


def permute(v, permutation, p):
    full = (*v, -sum(v) % p, 0)
    out = [0] * 6
    for i, j in enumerate(permutation):
        out[j] = full[i]
    return tuple((a - out[-1]) % p for a in out[:4])


def constraints(p):
    units = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    pairs = list(product(range(4), repeat=2))
    rows = []
    for gen in GENERATORS:
        m = list(zip(*(permute(v, gen, p) for v in units)))
        for i, j in pairs:
            rows.append([((m[k][j] if a == i else 0) - (m[i][a] if k == j else 0)) % p
                         for a, k in pairs])
    return rows


def mul(a, b):
    return 0 if a * b == 0 else 1 + (a + b - 2) % 3


def apply4(m, v):
    out = []
    for row in m:
        val = 0
        for a, b in zip(row, v, strict=True):
            val ^= mul(a, b)
        out.append(val)
    return out


def binary_column(vector):
    return [[(x >> bit) & 1] for x in vector for bit in (0, 1)]


def portable_rank(p, matrix):
    basis = {}
    for row in matrix:
        v = row.copy()
        for col in range(len(v)):
            if not v[col]:
                continue
            if col not in basis:
                inv = pow(v[col], -1, p)
                basis[col] = [x * inv % p for x in v]
                break
            factor = v[col]
            v = [(x - factor * y) % p for x, y in zip(v, basis[col], strict=True)]
    return len(basis)


def run(driver, out):
    systems = []
    orbit_ends = []
    for p in (2, 3):
        remaining = set(product(range(p), repeat=4)) - {(0, 0, 0, 0)}
        start = len(systems)
        while remaining:
            v = min(remaining)
            orbit, queue = {v}, [v]
            while queue:
                v = queue.pop()
                for gen in GENERATORS:
                    w = permute(v, gen, p)
                    if w not in orbit:
                        orbit.add(w)
                        queue.append(w)
            remaining.difference_update(orbit)
            systems.append((p, [list(w) for w in sorted(orbit)]))
        orbit_ends.append((p, start, len(systems)))
        systems.append((p, constraints(p)))

    # Verify that J realizes the quadratic commutant in the chosen basis.
    for gen in GENERATORS:
        for i in range(4):
            v = tuple(int(i == k) for k in range(4))
            jv = tuple(apply4(J, v))
            comm = [a ^ b for a, b in zip(apply4(J, permute(v, gen, 2)), permute(jv, gen, 2))]
            rel = [a ^ b ^ c for a, b, c in zip(apply4(J, jv), jv, v)]
            systems.append((2, binary_column(comm + rel)))

    begin = len(systems)
    vectors = list(product(range(4), repeat=4))
    for twist in (0, 1):
        matrix = [[mul(x, x) if twist else x for x in row] for row in TAO]
        for v in vectors:
            jv = apply4(J, v)
            for root in (2, 3):
                systems.append((2, binary_column([x ^ mul(root, y) for x, y in zip(jv, v)])))
            systems.append((2, binary_column(apply4(matrix, v))))

    if driver:
        def encode(p, rows):
            return f"{p} {len(rows)} {len(rows[0])} " + " ".join(str(a) for row in rows for a in row)
        wire = "\n".join(encode(p, rows) for p, rows in systems) + "\n"
        ranks = list(map(int, subprocess.check_output([driver], input=wire, text=True).split()))
    else:
        ranks = [portable_rank(p, rows) for p, rows in systems]
    assert len(ranks) == len(systems)
    for p, start, stop in orbit_ends:
        assert set(ranks[start:stop]) == {4} and ranks[stop] == {2: 14, 3: 15}[p]
        print(f"F_{p}: {stop-start} nonzero orbits span rank 4; commutant dimension {16-ranks[stop]}")
    assert ranks[begin - 8:begin] == [0] * 8
    print("J commutes with both generators and satisfies J²+J+I=0")
    rows = []
    for i in range(2 * len(vectors)):
        first, second, image = ranks[begin + 3*i:begin + 3*i + 3]
        twist = i // len(vectors)
        assert image == (first if twist else second)
        rows.append(f"{i} {twist} {int(first==0)} {int(second==0)} {int(image==0)}")
    for twist in (0, 1):
        size = sum(row.endswith(" 1") for row in rows[256*twist:256*(twist+1)])
        assert size == 16
        print(f"F_4 conjugation {twist}: kernel size {size} on 256 vectors; opposite eigenline verified")
    if out:
        out.write_text("\n".join(rows) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--driver", type=Path)
    parser.add_argument("--rows", type=Path)
    args = parser.parse_args()
    run(args.driver, args.rows)
