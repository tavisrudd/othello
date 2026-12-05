"""Bounded symbolic proper-octet lift check for one two-length dyadic layout."""
import importlib.util
import hashlib
import json
import lzma
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


poly = load("cone_polynomials", "dyadic-profile-cones.py")
check = load("fraction_words", "crowded-ten-verify.py")
COUNTS = (0, 0, 1, 3, 0, 2, 1, 1, 1, 1)


def constant(n):
    return () if not n else ((0, 0, n),)


def at_x_two(value):
    terms = {}
    for a, b, c in value:
        terms[0, b] = terms.get((0, b), 0) + (2 ** a) * c
    return poly.polynomial(terms)


def symbolic_words(support, coefficients, counts=COUNTS):
    types = tuple(i for i, count in enumerate(counts) for _ in range(count))
    frames = [tuple(tuple(at_x_two(coordinate) for coordinate in vector)
                    for vector in poly.FRAMES[types[slot]]) for slot in support]
    matchings = check.noncrossing(tuple(range(len(support))))
    values = []
    for word in range(1 << len(support)):
        vectors = [frame[(word >> i) & 1] for i, frame in enumerate(frames)]
        value = ()
        for coefficient, matching in zip(coefficients, matchings):
            term = coefficient
            for a, b in matching:
                term = poly.multiply(term, poly.determinant(vectors[a], vectors[b]))
            value = poly.add(value, term)
        values.append(value)
    return values


def verify_layout(case):
    counts = tuple(case["counts"])
    types = tuple(i for i, count in enumerate(counts) for _ in range(count))
    def evaluate(value):
        return sum(c * 2 ** a * 4 ** b for a, b, c in value)
    frames = tuple(tuple(tuple(evaluate(coordinate) for coordinate in vector)
                         for vector in poly.FRAMES[typ]) for typ in types)
    check.require(frames == tuple(tuple(tuple(v) for v in f) for f in case["frames"]), "base frame mismatch")
    products = [[check.factor_values(tuple(factor), frames, 2) for factor in product]
                for product in case["witness"]]
    summaries = []
    for extra in case["extra"]:
        numerators = extra["coeff"]
        coefficients = list(map(constant, numerators))
        support = tuple(extra["large"])
        words = symbolic_words(support, coefficients, counts)
        degree = min(b for value in words for a, b, c in value)
        exponent = min(check.valuation(c, 2) for value in words for a, b, c in value if b == degree)
        # Dividing by 2^exponent Y^degree gives integral constant terms.
        # Higher terms must already be even at l=2; their valuations
        # increase thereafter, so the whole reduction stays constant.
        gaps = [check.valuation(c, 2) - exponent + 2 * (b - degree)
                for value in words for a, b, c in value if b > degree]
        if gaps and min(gaps) < 1:
            return {"counts": counts, "status": "criterion-failed", "support": support,
                    "normalization": [exponent, degree], "least_higher_coefficient_gap": min(gaps)}
        if (1 << (exponent + 2 * degree)) != extra["den"]:
            return {"counts": counts, "status": "base-normalization-differs", "support": support}
        bits = tuple(sum(c // (1 << exponent) for a, b, c in value if b == degree) % 2 for value in words)
        base_factors = check.supplemental_factors(extra, frames, 2)
        check.require(bits == base_factors[0][1], "symbolic reduction differs from accepted base")
        products.append([(support, bits), check.factor_values(tuple(extra["small"]), frames, 2)])
        by_degree = {b: min(check.valuation(c, 2) for value in words for a, e, c in value if e == b)
                     for b in sorted({b for value in words for a, b, c in value})}
        summaries.append({"support": support, "word_count": len(words), "matching_numerators": numerators,
                          "denominator": {"power_of_two": exponent, "power_of_Y": degree},
                          "coefficient_min_valuations": by_degree,
                          "reduced_sha256": hashlib.sha256(bytes(bits)).hexdigest()})
    pivots = case["pivots"] + case["extra_pivots"]
    check.require(len(products) == len(pivots) == len(set(pivots)) == 42, "need 42 saved columns")
    check.require(all(type(word) is int and 0 <= word < 1024 for word in pivots), "bad saved word")
    columns = []
    for factors in products:
        check.require(sorted(slot for support, _ in factors for slot in support) == list(range(10)), "bad support partition")
        column = []
        for word in pivots:
            value = 1
            for support, local in factors:
                local_word = sum(((word >> slot) & 1) << j for j, slot in enumerate(support))
                value = value * local[local_word] % 2
            column.append(value)
        columns.append(column)
    check.require(check.modular_rank(columns, 2) == 42, "symbolic product minor singular")
    return {"counts": counts, "status": "proved", "larger_factors": summaries, "rank": 42}


def main():
    source = HERE / "dyadic-profile-residual.json.xz"
    with lzma.open(source, "rt", encoding="utf-8") as stream:
        cases = json.load(stream)["cases"]
    candidates = [case for case in cases if case["layer_lengths"] == [1, 2]]
    check.require(len(candidates) == 39, "expected 39 residual layouts")
    results = [verify_layout(case) for case in candidates]
    print(json.dumps({"scope": "canonical two-length layouts; h=1 and every integer l>=2",
                      "proved": sum(row["status"] == "proved" for row in results),
                      "tested": len(results), "cases": results,
                      "imported": "pair/quartet table stability throughout h<l from dyadic-profile-cones.py",
                      "source": source.name}, sort_keys=True))


if __name__ == "__main__":
    main()
