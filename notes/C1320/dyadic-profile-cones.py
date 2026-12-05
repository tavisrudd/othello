#!/usr/bin/env python3
"""Exact socket-free proof of pair/quartet reductions on two edge-length cones.

Canonical radius-two paths have root-edge length h>=1 and second-edge
length l>=1. X=2**h, Y=2**l. Enumerates all multisets of at most four
of the ten path types; no ten-slot generation or profile completeness
claim is made here. Standard-library sparse polynomial arithmetic only.
"""
from functools import lru_cache
import hashlib
from itertools import combinations, combinations_with_replacement
import json


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def polynomial(terms):
    return tuple(sorted((a, b, c) for (a, b), c in terms.items() if c))


ZERO = ()
ONE = ((0, 0, 1),)
X = ((1, 0, 1),)
XY = ((1, 1, 1),)


def add(left, right, sign=1):
    terms = {(a, b): c for a, b, c in left}
    for a, b, c in right:
        terms[a, b] = terms.get((a, b), 0) + sign * c
    return polynomial(terms)


def multiply(left, right):
    terms = {}
    for a, b, c in left:
        for d, e, f in right:
            terms[a + d, b + e] = terms.get((a + d, b + e), 0) + c * f
    return polynomial(terms)


def determinant(left, right):
    return add(multiply(left[0], right[1]), multiply(left[1], right[0]), -1)


def ord2(value):
    require(value != 0, "valuation of zero")
    return (abs(value) & -abs(value)).bit_length() - 1


def frames():
    root = ((ONE, ZERO), (ZERO, ONE))
    result = [root]
    for arm in range(3):
        result.append(((ZERO, ONE), (X, ZERO)) if arm == 2 else
                      ((ONE, ONE if arm else ZERO), (ZERO, X)))
    for arm in range(3):
        for bit in range(2):
            tail = X if bit else ZERO
            result.append(((tail, ONE), (XY, ZERO)) if arm == 2 else
                          ((ONE, add(ONE if arm else ZERO, tail)), (ZERO, XY)))
    return tuple(result)


FRAMES = frames()


@lru_cache(maxsize=None)
def bracket(i, j, a, b):
    return determinant(FRAMES[i][a], FRAMES[j][b])


@lru_cache(maxsize=None)
def describe(value):
    if not value:
        return None
    y_exponents = {b for a, b, c in value}
    require(len(y_exponents) == 1, f"minor not Y-monomial times X-polynomial: {value}")
    return next(iter(y_exponents)), tuple((a, c) for a, b, c in value)


@lru_cache(maxsize=None)
def valuation_form(description, fixed_h):
    if description is None:
        return None
    b, coefficients = description
    if fixed_h is None:
        a, c = coefficients[0]
        # For h>=14, every higher X exponent has strictly larger
        # valuation when all nonzero coefficient valuations are <14.
        require(max(ord2(value) for _, value in coefficients) < 14,
                "coefficient bound insufficient for h>=14 dominance")
        return a, b, ord2(c)
    value = sum(c * 2 ** (a * fixed_h) for a, c in coefficients)
    return None if value == 0 else (0, b, ord2(value))


def evaluate_form(form, point):
    a, b, c = form
    h, l = point
    return a * h + b * l + c


def subtract(left, right):
    return tuple(a - b for a, b in zip(left, right))


def minimum_bound(form, vertices, rays, threshold):
    a, b, _ = form
    return all(evaluate_form(form, point) >= threshold for point in vertices) and all(
        a * dh + b * dl >= 0 for dh, dl in rays)


def identically_zero(form, vertices, rays):
    a, b, _ = form
    return all(evaluate_form(form, point) == 0 for point in vertices) and all(
        a * dh + b * dl == 0 for dh, dl in rays)


def regions():
    # label, fixed h or None, vertices, recession rays. These describe
    # the convex hull of every positive integer point of each region.
    yield ">", None, ((14, 1), (14, 13)), ((1, 0), (1, 1))
    yield "=", None, ((14, 14),), ((1, 1),)
    yield "<", None, ((14, 15),), ((0, 1), (1, 1))
    for h in range(1, 14):
        if h > 1:
            yield ">", h, ((h, 1), (h, h - 1)), ()
        yield "=", h, ((h, h),), ()
        yield "<", h, ((h, h + 1),), ((0, 1),)


def raw_rows(types):
    rows = []
    for word in range(1 << len(types)):
        bits = [(word >> j) & 1 for j in range(len(types))]
        first = bracket(types[0], types[1], bits[0], bits[1])
        if len(types) == 2:
            rows.append((first,))
        else:
            rows.append((multiply(first, bracket(types[2], types[3], bits[2], bits[3])),
                         multiply(bracket(types[0], types[2], bits[0], bits[2]),
                                  bracket(types[1], types[3], bits[1], bits[3]))))
    return rows


def relevant_minors(rows):
    if len(rows[0]) == 1:
        return [row[0] for row in rows], None
    pairs = list(combinations(range(len(rows)), 2))
    return [determinant(rows[i], rows[j]) for i, j in pairs], pairs


def reduced_table(descriptions, pairs, fixed_h, point):
    forms = [valuation_form(description, fixed_h) for description in descriptions]
    candidates = [(evaluate_form(form, point), i) for i, form in enumerate(forms) if form is not None]
    _, pivot = min(candidates)
    pivot_form = forms[pivot]
    def unit(index):
        return int(forms[index] is not None and evaluate_form(forms[index], point) == evaluate_form(pivot_form, point))
    if pairs is None:
        return tuple(unit(i) for i in range(len(forms))), pivot, forms
    lookup = {pair: i for i, pair in enumerate(pairs)}
    r, s = pairs[pivot]
    def entry(i, j):
        return 0 if i == j else unit(lookup[tuple(sorted((i, j)))])
    return tuple(entry(i, s) for i in range(16)) + tuple(entry(r, i) for i in range(16)), pivot, forms


def prove_type(types):
    rows = raw_rows(types)
    minors, pairs = relevant_minors(rows)
    descriptions = tuple(describe(value) for value in minors)
    reference = {label: reduced_table(descriptions, pairs, h, (h, l))[0]
                 for label, h, l in ((">", 2, 1), ("=", 1, 1), ("<", 1, 2))}
    checks = 0
    for label, fixed_h, vertices, rays in regions():
        table, pivot, forms = reduced_table(descriptions, pairs, fixed_h, vertices[0])
        require(table == reference[label], f"table changed: {types}, {label}, h={fixed_h}")
        for index, form in enumerate(forms):
            if form is None:
                continue
            delta = subtract(form, forms[pivot])
            require(minimum_bound(delta, vertices, rays, int(index < pivot)),
                    f"lex-first minimum minor unstable: {types}, {label}, h={fixed_h}, minor={index}")
            require(identically_zero(delta, vertices, rays) or minimum_bound(delta, vertices, rays, 1),
                    f"normalized minor changes parity: {types}, {label}, h={fixed_h}, minor={index}")
            checks += 1
    coefficient_bound = max(ord2(c) for description in descriptions if description is not None
                            for _, c in description[1])
    return reference, checks, coefficient_bound


def main():
    tables = {(arity, label): bytearray() for arity in (2, 4) for label in (">", "=", "<")}
    counts, inequalities, coefficient_bound = {}, 0, 0
    for arity in (2, 4):
        counts[arity] = 0
        for types in combinations_with_replacement(range(10), arity):
            reference, checks, bound = prove_type(types)
            coefficient_bound = max(coefficient_bound, bound)
            inequalities += checks
            counts[arity] += 1
            for label, values in reference.items():
                tables[arity, label].extend(values)
    print(json.dumps({"scope": "all positive integral h,l; canonical ten radius-two types; pair/quartet reductions only",
                      "large_h_threshold": 14, "small_h_checked": [1, 13],
                      "coefficient_valuation_max": coefficient_bound,
                      "types": counts, "affine_minor_checks": inequalities,
                      "tables": {f"{arity}/{label}": {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
                                 for (arity, label), data in tables.items()}}, sort_keys=True))


if __name__ == "__main__":
    main()
