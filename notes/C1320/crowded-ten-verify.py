#!/usr/bin/env python3
"""Independently check double-star pair/quartet witnesses with Fraction.

Input has cases with prime, counts, witness, and pivots. Counts index
M,N,L_0,...,L_(p-1),R_0,...,R_(p-1), with the exact frames in frames_for.
Each witness column is a product of factors [i,j] or [i,j,k,l,basis_index].
Quartet basis indices are zero-based. Word bits follow ascending slot labels.
Pairs are divided by their p-content. Quartet bases are obtained by inverse
of the lexicographically first least-valuation nonzero two-row minor.
An optional supplement supplies exact six/eight-slot matching combinations
and complementary small factors; every local word is checked p-integral.
Default native checks cover one labelled specimen per prime, while exact
Fraction recomputation and ordinary modular rank cover every case.

No HNF, invariant-lattice saturation, or source generator is imported.
Rank 42 in the ambient word lattice modulo p implies generation of the
saturated rank-42 invariant lattice by these integral product classes.
"""

import argparse
from fractions import Fraction
import json
import lzma
from functools import lru_cache
from collections import Counter
from pathlib import Path
import subprocess
import tempfile
from itertools import combinations_with_replacement


def require(condition, message):
    if not condition:
        raise ValueError(message)


def determinant(v, w):
    return v[0] * w[1] - v[1] * w[0]


def count_orbit(counts, p):
    seen, pending = {counts}, [counts]
    while pending:
        row = pending.pop()
        m, n, *arms = row
        left, right = tuple(arms[:p]), tuple(arms[p:])
        for image in ((m, n) + left[1:] + left[:1] + right,
                      (m, n) + left + right[1:] + right[:1],
                      (n, m) + right + left):
            if image not in seen:
                seen.add(image)
                pending.append(image)
    return seen


def coverage_check(witness):
    """Enumerate multisets; use rooted contact cost rather than distances."""
    summaries = {}
    for p in (2, 3):
        size = 2 + 2 * p
        graph = [set() for _ in range(size)]
        edges = [(0, 1)] + [(0, i) for i in range(2, 2 + p)] + [(1, i) for i in range(2 + p, size)]
        for a, b in edges:
            graph[a].add(b)
            graph[b].add(a)
        paths = [()] * size
        paths[1] = (1,)
        for i in range(2, size):
            paths[i] = (i,) if i < 2 + p else (1, i)
        depth = [len(path) for path in paths]
        contacts = [[sum(a == b for a, b in zip(paths[i], paths[j]))
                     for j in range(size)] for i in range(size)]
        components = []
        for vertex in range(size):
            arms = []
            for neighbor in sorted(graph[vertex]):
                visited, pending = {vertex, neighbor}, [neighbor]
                while pending:
                    current = pending.pop()
                    for nxt in graph[current] - visited:
                        visited.add(nxt)
                        pending.append(nxt)
                arms.append(tuple(sorted(visited - {vertex})))
            components.append(arms)
        owners = {}
        for case in witness["cases"]:
            if case["prime"] != p:
                continue
            orbit = count_orbit(tuple(case["counts"]), p)
            require(len(orbit) == case["orbit"], "stored orbit size mismatch")
            for row in orbit:
                require(row not in owners, "overlapping direct witness orbits")
                owners[row] = case
        demand_cache = {}
        free_options = [tuple(choices.count(i) for i in range(size))
                        for choices in combinations_with_replacement(range(size), 4)]

        def optimal_demand(counts):
            if counts in demand_cache:
                return demand_cache[counts]
            best, demands = None, []
            for free in free_options:
                if any(a > b for a, b in zip(free, counts)):
                    continue
                pins = tuple(b - a for a, b in zip(free, counts))
                cost = sum(a * d for a, d in zip(free, depth))
                for color in (free, pins):
                    cost += sum(color[i] * (color[i] - 1) // 2 * depth[i] for i in range(size))
                    cost += sum(color[i] * color[j] * contacts[i][j]
                                for i in range(size) for j in range(i + 1, size))
                if best is not None and cost > best:
                    continue
                demand = max(pins[i] + sum(any(pins[j] for j in arm) for arm in components[i])
                             for i in range(size) if pins[i])
                if best is None or cost < best:
                    best, demands = cost, []
                demands.append(demand)
            result = min(demands), max(demands)
            for equivalent in count_orbit(counts, p):
                demand_cache[equivalent] = result
            return result

        sources, demands = Counter(), Counter()
        labelled = 0
        for choices in combinations_with_replacement(range(size), 10):
            counts = tuple(choices.count(i) for i in range(size))
            leaves = sum(bool(counts[i]) and
                         sum(any(counts[j] for j in arm) for arm in components[i]) <= 1
                         for i in range(size))
            if min(counts) > 0:
                source = "word-minor"
            elif leaves <= 3:
                source = "three-leaf"
            elif max(counts) >= (5 if p == 2 else 4):
                source = "repeated-hub"
            elif p == 2 and any(sum(counts[j] for j in range(size)
                                   if j != hub and j not in graph[hub]) <= 2 for hub in (0, 1)):
                source = "eight-near"
            else:
                source = "word-minor"
            require((counts in owners) == (source == "word-minor"), "direct/theorem coverage mismatch")
            low, high = optimal_demand(counts)
            if counts in owners:
                case = owners[counts]
                require((low, high) == (case["min_demand"], case["max_demand"]), "per-witness optimal demand mismatch")
            kind = "forced" if low > p + 1 else "avoidable" if high > p + 1 else "none"
            sources[source] += 1
            demands[f"{source}/{kind}"] += 1
            labelled += 1
        summary = {"labelled": labelled, "sources": dict(sorted(sources.items())),
                   "demand": dict(sorted(demands.items()))}
        require(summary == witness["summary"][str(p)], f"labelled coverage/demand mismatch at {p}")
        summaries[str(p)] = summary
    return summaries


def residue(value, p):
    require(value.denominator % p != 0, "factor is not p-integral")
    return value.numerator % p * pow(value.denominator % p, -1, p) % p


def valuation(value, p):
    require(value != 0, "valuation of zero")
    numerator, denominator = abs(value.numerator), value.denominator
    result = 0
    while numerator % p == 0:
        numerator //= p
        result += 1
    while denominator % p == 0:
        denominator //= p
        result -= 1
    return result


def frames_for(p, counts):
    types = [((1, 0), (0, 1)), ((1, 0), (0, p))]
    types += [((a, 1), (p, 0)) for a in range(p)]
    types += [((1, p * b), (0, p * p)) for b in range(p)]
    require(len(counts) == len(types), "wrong number of occupancies")
    require(all(type(n) is int and n >= 0 for n in counts) and sum(counts) == 10,
            "occupancies must be nonnegative and sum to ten")
    return tuple(frame for frame, count in zip(types, counts) for _ in range(count))


@lru_cache(maxsize=None)
def factor_values(factor, frames, p):
    slots = factor if len(factor) == 2 else factor[:4]
    require(len(factor) in (2, 5), "bad factor encoding")
    require(all(type(i) is int and 0 <= i < 10 for i in slots), "bad slot")
    require(len(set(slots)) == len(slots), "repeated factor slot")
    require(tuple(sorted(slots)) == slots, "factor slots must be ascending")
    raw = []
    for word in range(1 << len(slots)):
        vectors = [frames[slot][(word >> j) & 1]
                   for j, slot in enumerate(slots)]
        value = Fraction(determinant(vectors[0], vectors[1]))
        if len(slots) == 4:
            value *= determinant(vectors[2], vectors[3])
            other = Fraction(determinant(vectors[0], vectors[2]) * determinant(vectors[1], vectors[3]))
            raw.append((value, other))
        else:
            raw.append(value)
    if len(slots) == 2:
        content = min(valuation(value, p) for value in raw if value)
        scale = Fraction(p) ** content
        values = [value / scale for value in raw]
    else:
        require(factor[4] in (0, 1), "quartet basis index must be zero or one")
        choices = [(valuation(d, p), r, s, d)
                   for r in range(16) for s in range(r + 1, 16)
                   if (d := determinant(raw[r], raw[s]))]
        _, r, s, d = min(choices)
        a, b = raw[r]
        c, e = raw[s]
        inverse = ((e / d, -b / d), (-c / d, a / d))
        j = factor[4]
        values = [row[0] * inverse[0][j] + row[1] * inverse[1][j] for row in raw]
    return slots, tuple(residue(value, p) for value in values)


@lru_cache(maxsize=None)
def noncrossing(slots):
    if not slots:
        return ((),)
    result = []
    for j in range(1, len(slots), 2):
        for inside in noncrossing(slots[1:j]):
            for outside in noncrossing(slots[j + 1:]):
                result.append(((slots[0], slots[j]),) + inside + outside)
    return tuple(result)


def supplemental_factors(extra, frames, p):
    slots = tuple(extra["large"])
    require(len(slots) in (6, 8) and tuple(sorted(set(slots))) == slots,
            "large support must have six or eight distinct ascending slots")
    require(all(type(i) is int and 0 <= i < 10 for i in slots), "bad large slot")
    coefficients = extra["coeff"]
    denominator = extra["den"]
    require(type(denominator) is int and denominator > 0, "bad large denominator")
    require(all(type(c) is int for c in coefficients), "noninteger matching coefficient")
    matchings = noncrossing(tuple(range(len(slots))))
    require(len(coefficients) == len(matchings), "wrong noncrossing coefficient count")
    values = []
    for word in range(1 << len(slots)):
        vectors = [frames[slot][(word >> j) & 1] for j, slot in enumerate(slots)]
        numerator = 0
        for coefficient, matching in zip(coefficients, matchings):
            value = coefficient
            for a, b in matching:
                value *= determinant(vectors[a], vectors[b])
            numerator += value
        values.append(residue(Fraction(numerator, denominator), p))
    return [(slots, tuple(values)), factor_values(tuple(extra["small"]), frames, p)]


def modular_rank(columns, p):
    basis = {}
    for original in columns:
        vector = original[:]
        for pivot, previous in sorted(basis.items()):
            coefficient = vector[pivot]
            if coefficient:
                vector = [(a - coefficient * b) % p
                          for a, b in zip(vector, previous)]
        pivot = next((i for i, value in enumerate(vector) if value), None)
        if pivot is not None:
            inverse = pow(vector[pivot], -1, p)
            basis[pivot] = [value * inverse % p for value in vector]
    return len(basis)


def native_binary_blocks(columns, executable):
    """Each native call enumerates at most the 64 words of a rank-six code."""
    basis = {}
    calls = 0
    for start in range(0, len(columns), 6):
        projected = []
        for original in columns[start:start + 6]:
            vector = original[:]
            for pivot, previous in sorted(basis.items()):
                if vector[pivot]:
                    vector = [(a + b) % 2 for a, b in zip(vector, previous)]
            projected.append(vector)
        job = {"label": "c1320-projected-witness-block",
               "coordinate_count": len(columns),
               "generators": [[i for i, value in enumerate(column) if value]
                              for column in projected]}
        native = subprocess.run([str(executable), "binary-linear-distance", "--input", "/dev/stdin",
                                 "--maximum-rank", "6"],
                                input=json.dumps(job), capture_output=True, text=True, timeout=10)
        require(native.returncode == 0, "native binary call failed: " + native.stderr[:500])
        require(json.loads(native.stdout)["rank"] == len(projected), "native projected block rank mismatch")
        calls += 1
        for original in projected:
            vector = original[:]
            for pivot, previous in sorted(basis.items()):
                if vector[pivot]:
                    vector = [(a + b) % 2 for a, b in zip(vector, previous)]
            pivot = next((i for i, value in enumerate(vector) if value), None)
            require(pivot is not None, "projected column unexpectedly dependent")
            basis[pivot] = vector
    return f"native binary-linear-distance: {calls} projected blocks, rank at most six each"


def native_inverse_check(columns, p, executable):
    """Native SMT verifies A times the supplied modular inverse is identity."""
    n = len(columns)
    matrix = [[columns[j][i] for j in range(n)] for i in range(n)]
    augmented = [row[:] + [int(i == j) for j in range(n)]
                 for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if augmented[i][j])
        augmented[j], augmented[pivot] = augmented[pivot], augmented[j]
        inverse = pow(augmented[j][j], -1, p)
        augmented[j] = [x * inverse % p for x in augmented[j]]
        for i in range(n):
            if i != j and augmented[i][j]:
                coefficient = augmented[i][j]
                augmented[i] = [(x - coefficient * y) % p
                                for x, y in zip(augmented[i], augmented[j])]
    inverse = [row[n:] for row in augmented]
    failures = []
    for i in range(n):
        for j in range(n):
            # Native's frontend has no SMT-LIB mod builtin.  Supply an
            # integer quotient certificate, and expand the tiny products
            # as repeated addition so the native obligation is linear.
            terms = [str(matrix[i][k]) for k in range(n)
                     for _ in range(inverse[k][j]) if matrix[i][k]]
            expression = "(+ 0 " + " ".join(terms) + ")"
            total = sum(matrix[i][k] * inverse[k][j] for k in range(n))
            target = p * ((total - int(i == j)) // p) + int(i == j)
            failures.append(f"(not (= {expression} {target}))")
    source = "(set-logic QF_LIA)\n(assert (or\n" + "\n".join(failures) + "))\n(check-sat)\n"
    with tempfile.TemporaryDirectory(prefix="c1320-crowded-minor-") as temporary:
        path = Path(temporary) / "inverse.smt2"
        path.write_text(source, encoding="utf-8")
        result = subprocess.run([str(executable), "smt", "-i", str(path)],
                                capture_output=True, text=True, timeout=30)
        require(result.returncode == 0 and result.stdout.split() == ["unsat"],
                "native inverse verification failed: " + (result.stdout + result.stderr)[:500])
    return "native SMT: A times modular inverse equals identity"


def check_case(case, native=None, supplement=None):
    p = case["prime"]
    require(p in (2, 3), "prime must be 2 or 3")
    frames = frames_for(p, case["counts"])
    products = case["witness"]
    pivots = case["pivots"][:]
    factors_by_column = [[factor_values(tuple(factor), frames, p) for factor in product]
                         for product in products]
    if supplement is not None:
        require(supplement["prime"] == p and supplement["counts"] == case["counts"], "supplement key mismatch")
        require(len(supplement["pivots"]) == len(supplement["extra"]), "extra pivot count mismatch")
        pivots += supplement["pivots"]
        factors_by_column += [supplemental_factors(extra, frames, p)
                              for extra in supplement["extra"]]
    require(0 < len(factors_by_column) <= 42, "witness must contain one through 42 columns")
    require(len(pivots) == len(factors_by_column) and len(set(pivots)) == len(pivots), "bad pivot count")
    require(all(type(word) is int and 0 <= word < 1024 for word in pivots), "bad pivot word")
    columns = []
    for factors in factors_by_column:
        slots = [slot for support, _ in factors for slot in support]
        require(sorted(slots) == list(range(10)), "supports must partition ten slots")
        column = []
        for word in pivots:
            value = 1
            for support, local_values in factors:
                local_word = sum(((word >> slot) & 1) << j
                                 for j, slot in enumerate(support))
                value = value * local_values[local_word] % p
            column.append(value)
        columns.append(column)
    rank = modular_rank(columns, p)
    require(rank == len(factors_by_column), f"pivot matrix rank is {rank}, expected {len(factors_by_column)}")
    result = {"prime": p, "counts": case["counts"], "witness_rank": rank,
              "full_generation": rank == 42}
    if native is not None:
        result["native"] = (native_binary_blocks(columns, native) if p == 2
                            else native_inverse_check(columns, p, native))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("witness")
    parser.add_argument("--supplement", type=Path)
    parser.add_argument("--native", choices=("none", "specimens", "all"), default="specimens")
    parser.add_argument("--ergodis", type=Path,
                        default=Path("/home/tavis/.cache/ergodis/target/ergodis-private/debug/ergodis"))
    args = parser.parse_args()
    with lzma.open(args.witness, 'rt', encoding="utf-8") as stream:
        witness = json.load(stream)
    coverage = coverage_check(witness)
    supplements = {}
    if args.supplement is not None:
        with args.supplement.open(encoding="utf-8") as stream:
            for case in json.load(stream)["cases"]:
                key = (case["prime"], tuple(case["counts"]))
                require(key not in supplements, "duplicate supplemental case")
                supplements[key] = case
    results = []
    seen = set()
    native_cases = []
    for case in witness["cases"]:
        use_native = args.native == "all" or (args.native == "specimens" and case["prime"] not in seen)
        key = (case["prime"], tuple(case["counts"]))
        result = check_case(case, args.ergodis if use_native else None, supplements.pop(key, None))
        if args.supplement is not None:
            require(result["full_generation"], "supplement replay left a direct case below rank 42")
        results.append(result)
        if use_native:
            native_cases.append(result)
        seen.add(case["prime"])
    require(results, "empty witness")
    require(not supplements, "supplement contains unknown primary cases")
    histogram = Counter((row["prime"], row["witness_rank"]) for row in results)
    print(json.dumps({"schema": 1, "case_count": len(results),
                      "rank_histogram": [{"prime": p, "witness_rank": r, "count": count}
                                         for (p, r), count in sorted(histogram.items())],
                      "coverage": coverage,
                      "native_case_counts": dict(sorted(Counter(row["prime"] for row in native_cases).items())),
                      "native_specimens": [next(row for row in native_cases if row["prime"] == p)
                                           for p in (2, 3) if any(row["prime"] == p for row in native_cases)]}, sort_keys=True))


if __name__ == "__main__":
    main()
