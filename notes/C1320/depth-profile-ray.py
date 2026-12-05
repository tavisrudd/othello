"""Exact fixed-h=1 parametric DVR support bases; no sockets or daemons.

Rows are 2^(weight*l) times a fixed integer matching matrix. A selected
word-row basis is certified saturated by every Cramer-ratio valuation.
Only the supports already supplied by the accepted 39 base witnesses
are searched. Output proves these layouts, not arbitrary marked trees.
"""
from fractions import Fraction
from functools import lru_cache
import importlib.util
from itertools import combinations
import json
import lzma
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("words", HERE / "crowded-ten-verify.py")
words = importlib.util.module_from_spec(spec)
spec.loader.exec_module(words)
require = words.require

BASE_FRAMES = (((1, 0), (0, 1)), ((1, 0), (0, 2)), ((1, 1), (0, 2)), ((0, 1), (2, 0)),
               ((1, 0), (0, 2)), ((1, 2), (0, 2)), ((1, 1), (0, 2)), ((1, 3), (0, 2)),
               ((0, 1), (2, 0)), ((2, 1), (2, 0)))


def row_matrix(types):
    matchings = words.noncrossing(tuple(range(len(types))))
    matrix, weights = [], []
    for word in range(1 << len(types)):
        vectors = [BASE_FRAMES[t][(word >> i) & 1] for i, t in enumerate(types)]
        row = []
        for matching in matchings:
            value = 1
            for a, b in matching:
                value *= words.determinant(vectors[a], vectors[b])
            row.append(value)
        matrix.append(row)
        weights.append(sum(t >= 4 and (word >> i) & 1 for i, t in enumerate(types)))
    return matrix, weights


def inverse(matrix):
    n = len(matrix)
    a = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        scale = a[j][j]
        a[j] = [x / scale for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                factor = a[i][j]
                a[i] = [x - factor * y for x, y in zip(a[i], a[j])]
    return [row[n:] for row in a]


def dvr_basis(matrix, weights, depth):
    remaining = {i: [Fraction(x * (1 << (weights[i] * depth))) for x in row]
                 for i, row in enumerate(matrix)}
    columns = set(range(len(matrix[0])))
    selected = []
    while columns:
        candidates = [(words.valuation(row[j], 2), i, j)
                      for i, row in remaining.items() for j in columns if row[j]]
        require(candidates, "matching matrix lost rational rank")
        _, i, j = min(candidates)
        pivot = remaining.pop(i)
        selected.append(i)
        columns.remove(j)
        for row in remaining.values():
            if row[j]:
                factor = row[j] / pivot[j]
                require(words.valuation(factor, 2) >= 0, "DVR pivot quotient not integral")
                for k in columns:
                    row[k] -= factor * pivot[k]
                row[j] = Fraction(0)
    return selected


def certify_basis(matrix, weights, selected):
    inv = inverse([matrix[i] for i in selected])
    rank = len(selected)
    forms = []
    low, high = 2, None
    for i, row in enumerate(matrix):
        form_row = []
        for j in range(rank):
            coefficient = sum((row[k] * inv[k][j] for k in range(rank)), Fraction(0))
            if not coefficient:
                form_row.append(None)
                continue
            c = words.valuation(coefficient, 2)
            slope = weights[i] - weights[selected[j]]
            form_row.append((c, slope))
            if slope > 0:
                low = max(low, (-c + slope - 1) // slope)
            elif slope < 0:
                upper = c // (-slope)
                high = upper if high is None else min(high, upper)
            else:
                require(c >= 0, "basis never integral")
        forms.append(form_row)
    return forms, low, high


def local_table(forms, depth):
    rank = len(forms[0])
    result = [[] for _ in range(rank)]
    for row in forms:
        for j, form in enumerate(row):
            if form is None:
                result[j].append(0)
            else:
                c, slope = form
                require(c + slope * depth >= 0, "nonintegral local column")
                result[j].append(int(c + slope * depth == 0))
    return tuple(tuple(column) for column in result)


def support_chambers(types):
    matrix, weights = row_matrix(types)
    result, depth = [], 2
    for iteration in range(32):
        require(depth <= 64, "support depth cap exceeded")
        selected = dvr_basis(matrix, weights, depth)
        forms, low, high = certify_basis(matrix, weights, selected)
        require(low <= depth and (high is None or depth <= high), "selected row basis not certified")
        cuts = {depth}
        if high is not None:
            cuts.add(high + 1)
        for row in forms:
            for form in row:
                if form is None:
                    continue
                c, slope = form
                if slope and (-c) % slope == 0:
                    root = (-c) // slope
                    if depth <= root and (high is None or root <= high):
                        cuts.add(root)
                        cuts.add(root + 1)
        ordered = sorted(cuts)
        for index, start in enumerate(ordered):
            if high is not None and start > high:
                continue
            end = ordered[index + 1] - 1 if index + 1 < len(ordered) else high
            table = local_table(forms, start)
            # Every affine valuation has constant zero/nonzero status on
            # this integer interval: all integer roots were split above.
            result.append(dict(lower=start, upper=end, selected_rows=selected,
                               table=table, forms=forms))
        if high is None:
            return result
        depth = high + 1
    raise ValueError("support basis-change cap exceeded")


@lru_cache(maxsize=None)
def embed(support, values):
    return sum(values[sum(((word >> slot) & 1) << j for j, slot in enumerate(support))] << word
               for word in range(1024))


def rank_insert(vector, basis):
    while vector:
        pivot = vector.bit_length() - 1
        if pivot not in basis:
            basis[pivot] = vector
            return
        vector ^= basis[pivot]


def selected_table(chambers, depth):
    return next(c["table"] for c in chambers if c["lower"] <= depth and
                (c["upper"] is None or depth <= c["upper"]))


def scalar_crosscheck(types, chambers, depth):
    """Direct numeric word/Cramer check, independent of valuation-only parity."""
    frames = []
    for typ in types:
        first, second = BASE_FRAMES[typ]
        frames.append((first, tuple(x * (1 << depth) for x in second) if typ >= 4 else second))
    matchings = words.noncrossing(tuple(range(len(types))))
    matrix = []
    for word in range(1 << len(types)):
        vectors = [frame[(word >> i) & 1] for i, frame in enumerate(frames)]
        row = []
        for matching in matchings:
            value = 1
            for a, b in matching:
                value *= words.determinant(vectors[a], vectors[b])
            row.append(value)
        matrix.append(row)
    chamber = next(c for c in chambers if c["lower"] <= depth and
                   (c["upper"] is None or depth <= c["upper"]))
    inv = inverse([matrix[i] for i in chamber["selected_rows"]])
    rank = len(inv)
    columns = [[] for _ in range(rank)]
    for row in matrix:
        for j in range(rank):
            value = sum((row[k] * inv[k][j] for k in range(rank)), Fraction(0))
            columns[j].append(words.residue(value, 2))
    require(tuple(tuple(column) for column in columns) == chamber["table"], "scalar Cramer cross-check disagrees")


def verify_case(case, chambers, depths):
    types = tuple(i for i, count in enumerate(case["counts"]) for _ in range(count))
    frames = tuple(tuple(tuple(v) for v in frame) for frame in case["frames"])
    expected_frames = tuple((BASE_FRAMES[t][0], tuple(x * 4 for x in BASE_FRAMES[t][1]) if t >= 4 else BASE_FRAMES[t][1])
                            for t in types)
    require(frames == expected_frames, "base frame convention mismatch")
    short_cache = {}
    def small(spec):
        key = tuple(spec)
        if key not in short_cache:
            support, values = words.factor_values(key, frames, 2)
            short_cache[key] = embed(support, values)
        return short_cache[key]
    primary = []
    for product in case["witness"]:
        value = (1 << 1024) - 1
        for factor in product:
            value &= small(factor)
        primary.append(value)
    supports = sorted({tuple(extra["large"]) for extra in case["extra"]})
    ranks = []
    for depth in depths:
        basis = {}
        for vector in primary:
            rank_insert(vector, basis)
        for support in supports:
            complement = tuple(i for i in range(10) if i not in support)
            small_specs = [complement] if len(complement) == 2 else [complement + (j,) for j in (0, 1)]
            table = selected_table(chambers[tuple(types[i] for i in support)], depth)
            for column in table:
                large = embed(support, column)
                for spec in small_specs:
                    rank_insert(large & small(spec), basis)
        ranks.append(len(basis))
    return dict(counts=case["counts"], ranks=ranks, proved=all(rank == 42 for rank in ranks))


def main():
    with lzma.open(HERE / "dyadic-profile-residual.json.xz", "rt", encoding="utf-8") as stream:
        cases = [case for case in json.load(stream)["cases"] if case["layer_lengths"] == [1, 2]]
    require(len(cases) == 39, "expected 39 base residuals")
    supports = set()
    for case in cases:
        types = tuple(i for i, count in enumerate(case["counts"]) for _ in range(count))
        supports.update(tuple(types[i] for i in extra["large"]) for extra in case["extra"])
    chambers = {types: support_chambers(types) for types in sorted(supports)}
    for types, rows in chambers.items():
        for depth in (2, 3):
            scalar_crosscheck(types, rows, depth)
    # Common refinement of all local integer intervals, including the tail.
    depths = sorted({c["lower"] for rows in chambers.values() for c in rows})
    results = [verify_case(case, chambers, depths) for case in cases]
    certificate = [{"types": types, "intervals": [{"lower": c["lower"], "upper": c["upper"],
                     "selected_word_rows": c["selected_rows"]} for c in rows]} for types, rows in chambers.items()]
    print(json.dumps({"scope": "39 fixed canonical layouts; h=1; all integer l>=2; supplied large supports only",
                      "support_types": len(supports), "depth_representatives": depths,
                      "direct_scalar_support_checks": 2 * len(supports),
                      "proved": sum(case["proved"] for case in results), "cases": results,
                      "support_basis_certificates": certificate,
                      "imported": "pair/quartet binary table stability for h<l"}, sort_keys=True))


if __name__ == "__main__":
    main()
