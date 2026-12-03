"""Compute matching ranks over F_7 in the power basis of F_7[u]/(u^6)."""

from collections import defaultdict
from itertools import product
import json


def matchings(slots):
    if not slots:
        yield ()
        return
    first, *others = slots
    for index, partner in enumerate(others):
        for smaller in matchings(others[:index] + others[index + 1:]):
            yield ((first, partner),) + smaller


def column(edges, labels):
    # Encode a basis word by its base-six digits, one digit per slot.
    terms = {0: 1}
    for (left, right), label in zip(edges, labels):
        pairs = [(a, 5 + label - a) for a in range(label, 6)]
        terms = {
            word + a * 6**left + b * 6**right: coefficient * (-1)**a
            for word, coefficient in terms.items() for a, b in pairs
        }
    return terms


def insert(basis, terms):
    while terms:
        pivot = max(terms)
        factor = terms[pivot] % 7
        if pivot not in basis:
            inverse = pow(factor, -1, 7)
            basis[pivot] = {i: value * inverse % 7 for i, value in terms.items()}
            return
        for index, value in basis[pivot].items():
            entry = (terms.get(index, 0) - factor * value) % 7
            if entry:
                terms[index] = entry
            else:
                terms.pop(index, None)


def ranks(slots):
    bases = defaultdict(dict)
    count = 0
    for edges in matchings(range(slots)):
        for labels in product(range(6), repeat=len(edges)):
            degree = 5 * len(edges) + sum(labels)
            insert(bases[degree], column(edges, labels))
            count += 1
    graded = [len(bases[degree]) for degree in sorted(bases)]
    return dict(slots=slots, columns=count, ranks=graded, rank=sum(graded))


if __name__ == "__main__":
    for size, expected in [(4, 90), (6, 1860)]:
        result = ranks(size)
        if result["rank"] != expected:
            raise ValueError(f"Unexpected invariant rank on {size} slots")
        print(json.dumps(result))

