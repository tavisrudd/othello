#!/usr/bin/env python3
"""Verify dyadic generation for three independent pairs of depths.

Run from the repository root. Output is canonical JSON on standard output.
The finite box search is deterministic and has a hard bound per depth order.
"""
import argparse
from collections import deque
from functools import lru_cache
from itertools import combinations, permutations, product
import json
import subprocess

FULL = (1 << 10) - 1
PAIRS = ((0, 1), (2, 3), (4, 5))


def v2(x):
    return (x & -x).bit_length() - 1


@lru_cache(None)
def contact(mask):
    slots = [i for i in range(10) if mask >> i & 1]
    return sum(v2(j - i) for i, j in combinations(slots, 2))


def block_entries(mask):
    half = mask.bit_count() // 2
    word = mask
    entries = []
    while True:
        if word.bit_count() in (half - 1, half):
            intercept = contact(word) + contact(mask ^ word) + 2 * (word & 15).bit_count()
            entries.append((word, intercept))
        if not word:
            break
        word = (word - 1) & mask
    return entries


@lru_cache(None)
def partitions(mask):
    if not mask:
        return ((),)
    low = mask & -mask
    result = []
    block = mask
    while block:
        if block & low and block.bit_count() % 2 == 0:
            result.extend((block,) + rest for rest in partitions(mask ^ block))
        block = (block - 1) & mask
    return tuple(result)


def rank_rows(vectors, words, ergodis):
    """Independent check: transpose the selected columns and row-reduce."""
    pivots = {}
    rows = [sum(((v >> word) & 1) << j for j, v in enumerate(vectors))
            for word in words]
    if ergodis:
        job = dict(label="ten-slot-minor", coordinate_count=len(vectors),
                   generators=[[j for j in range(len(vectors)) if row >> j & 1]
                               for row in rows])
        native = subprocess.run(
            [ergodis, "binary-linear-distance", "--input", "/dev/stdin",
             "--maximum-rank", str(len(vectors))],
            input=json.dumps(job), text=True, capture_output=True, check=True,
            timeout=5)
        if json.loads(native.stdout)["rank"] != len(vectors):
            raise ValueError("native rank disagreement")
    for row in rows:
        while row:
            pivot = row.bit_length() - 1
            if pivot in pivots:
                row ^= pivots[pivot]
            else:
                pivots[pivot] = row
                break
    return len(pivots)


def prepare(order, blocks):
    result = {}
    for mask, entries in blocks.items():
        terms = []
        for word, intercept in entries:
            coeff = tuple(sum((word >> (4 + i)) & 1
                              for group in order[k:] for i in group)
                          for k in range(3))
            terms.append((intercept, coeff, word))
        result[mask] = terms
    return result


def content(terms, point):
    return min(c + sum(a * x for a, x in zip(co, point)) for c, co, _ in terms)


def choose_witness(point, blocks, parts, ergodis):
    masks = {}
    for mask, terms in blocks.items():
        minimum = content(terms, point)
        bits = sum(1 << word for c, co, word in terms
                   if c + sum(a * x for a, x in zip(co, point)) == minimum)
        for i in range(10):
            if not mask >> i & 1:
                bits |= bits << (1 << i)
        masks[mask] = bits
    pivots, chosen, rows, original = {}, [], [], []
    for part in parts:
        column = (1 << 1024) - 1
        for block in part:
            column &= masks[block]
        initial = column
        while column:
            pivot = column.bit_length() - 1
            if pivot in pivots:
                column ^= pivots[pivot]
            else:
                pivots[pivot] = column
                chosen.append(part)
                rows.append(pivot)
                original.append(initial)
                break
        if len(chosen) == 42:
            break
    if len(chosen) != 42 or rank_rows(original, rows, ergodis) != 42:
        raise ValueError('selected columns do not have rank 42')
    return chosen, rows


def row_coefficient(word, order, k):
    return sum((word >> (4 + i)) & 1 for group in order[k:] for i in group)


def minor_value(witness, point, blocks, order):
    selected, rows = witness
    row_weight = sum(row_coefficient(row, order, k) * point[k]
                     for row in rows for k in range(3))
    cache = {b: content(blocks[b], point) for part in selected for b in part}
    return row_weight - sum(cache[b] for part in selected for b in part)


def certify_box(lo, hi, blocks, parts, order, ergodis):
    point = tuple(a + 13 if b is None else (a + b) // 2
                  for a, b in zip(lo, hi))
    witness = choose_witness(point, blocks, parts, ergodis)
    target = minor_value(witness, point, blocks, order)
    selected, rows = witness
    for k, end in enumerate(hi):
        if end is None:
            row_slope = sum(row_coefficient(row, order, k) for row in rows)
            column_slope = sum(min(co[k] for _, co, _ in blocks[b])
                               for part in selected for b in part)
            if row_slope != column_slope:
                return False
    endpoints = [(a,) if b is None or a == b else (a, b) for a, b in zip(lo, hi)]
    return all(minor_value(witness, p, blocks, order) == target
               for p in product(*endpoints))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ergodis", help="also check every selected square minor with this native executable")
    args = parser.parse_args()
    blocks = {b: block_entries(b) for b in range(1, 1024) if b.bit_count() % 2 == 0}
    parts = tuple(p for p in partitions(FULL) if len(p) > 1)
    assert len(blocks) == 511 and len(parts) == 6555
    results = []
    for order in permutations(PAIRS):
        tables = prepare(order, blocks)
        queue = deque([((0, 0, 0), (0, None, None)),
                       ((1, 0, 0), (1, None, None)),
                       ((2, 0, 0), (2, None, None)),
                       ((3, 0, 0), (None, None, None))])
        tested = accepted = 0
        while queue:
            lo, hi = queue.popleft()
            tested += 1
            if tested > 300:
                raise ValueError('box search exceeded its fixed bound')
            if certify_box(lo, hi, tables, parts, order, args.ergodis):
                accepted += 1
                continue
            candidates = [k for k in range(3) if hi[k] is None or hi[k] > lo[k]]
            if not candidates:
                raise ValueError(f'uncertified point: {order}, {lo}')
            k = min(candidates, key=lambda j: lo[j])
            left_hi = list(hi)
            left_hi[k] = lo[k]
            right_lo = list(lo)
            right_lo[k] += 1
            queue.append((lo, tuple(left_hi)))
            queue.append((tuple(right_lo), hi))
        results.append({'order': order, 'boxes_tested': tested, 'boxes_certified': accepted})
    print(json.dumps({'schema': 1, 'partitions': len(parts), 'supports': len(blocks),
                      'rank': 42, 'orders': results}, sort_keys=True, separators=(',', ':')))


if __name__ == '__main__':
    main()
