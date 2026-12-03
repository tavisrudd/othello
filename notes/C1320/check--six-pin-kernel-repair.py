"""Find and check proper-product representatives for the dyadic pin kernel."""
import itertools
import json
from functools import lru_cache
from importlib.machinery import SourceFileLoader
from math import lcm
from sympy import Matrix, denom

q = SourceFileLoader('quartet', 'notes/C1320/check--six-pin-quartet-products.py').load_module()
DEPTHS = [4] * 6 + [2] * 4

@lru_cache(None)
def delta(mask):
    slots = [i for i in range(10) if mask >> i & 1]
    value = 1
    for i, j in itertools.combinations(slots, 2):
        value *= j - i
    return value


def support(mask):
    half = mask.bit_count() // 2
    word, entries = mask, {}
    while True:
        count, complement = word.bit_count(), mask ^ word
        if count in (half - 1, half):
            sign = sum(((word >> i) & 1) * (complement >> (i + 1)).bit_count()
                       for i in range(10))
            sign += half - 1 if count == half - 1 else 0
            entries[word] = ((-1) ** sign * delta(word) * delta(complement)
                             * 2 ** sum(DEPTHS[i] for i in range(10) if word >> i & 1))
        if not word:
            break
        word = (word - 1) & mask
    valuation = min((abs(x) & -abs(x)).bit_length() - 1 for x in entries.values())
    return {word: value // (1 << valuation) for word, value in entries.items()}


@lru_cache(None)
def partitions(mask):
    if not mask:
        return ((),)
    low, block, result = mask & -mask, mask, []
    while block:
        if block & low and block.bit_count() % 2 == 0:
            result.extend((block,) + rest for rest in partitions(mask ^ block))
        block = (block - 1) & mask
    return tuple(result)


def product_basis():
    blocks = {b: support(b) for b in range(1, 1024) if b.bit_count() % 2 == 0}
    pivots, selected = {}, []
    for part in partitions(1023):
        if len(part) == 1:
            continue
        vector = sum(1 << word for word in range(1024)
                     if all(blocks[b].get(word & b, 0) % 2 for b in part))
        while vector:
            pivot = vector.bit_length() - 1
            if pivot in pivots:
                vector ^= pivots[pivot]
            else:
                pivots[pivot] = vector
                selected.append(part)
                break
        if len(selected) == 42:
            break
    assert len(selected) == 42
    columns = []
    for part in selected:
        column = []
        for bits in itertools.product(range(2), repeat=10):
            word = sum(bits[i] << i for i in range(10))
            value = 1
            for block in part:
                value *= blocks[block].get(word & block, 0)
            column.append(value)
        columns.append(column)
    return selected, columns


def residue(value, modulus):
    return int(value.p) * pow(int(value.q), -1, modulus) % modulus


def in_span_mod_four(columns, target):
    columns = [c[:] for c in columns]
    vector = target[:]
    while True:
        pivot = next(((i, j) for j, c in enumerate(columns)
                      for i, x in enumerate(c) if x % 2), None)
        if pivot is None:
            break
        row, index = pivot
        unit = columns.pop(index)
        inverse = pow(unit[row], -1, 4)
        factor = vector[row] * inverse % 4
        vector = [(x - factor * y) % 4 for x, y in zip(vector, unit)]
        columns = [[(x - (c[row] * inverse % 4) * y) % 4
                    for x, y in zip(c, unit)] for c in columns]
    assert all(x % 2 == 0 for x in vector)
    assert all(x % 2 == 0 for c in columns for x in c)
    pivots = {}
    for c in columns:
        bits = sum((x // 2 % 2) << i for i, x in enumerate(c))
        while bits:
            k = bits.bit_length() - 1
            if k in pivots:
                bits ^= pivots[k]
            else:
                pivots[k] = bits
                break
    bits = sum((x // 2 % 2) << i for i, x in enumerate(vector))
    while bits:
        k = bits.bit_length() - 1
        if k not in pivots:
            return False
        bits ^= pivots[k]
    return True


def main():
    selected, columns = product_basis()
    h = Matrix(1024, 42, lambda i, j: columns[j][i])
    rows, _ = q.pivots(columns, 2)
    assert len(rows) == 42
    evaluation = h[:16, :]
    _, eval_cols = q.pivots([list(evaluation[:, j]) for j in range(42)], 2)
    assert len(eval_cols) == 16
    rest = [j for j in range(42) if j not in eval_cols]
    pivot_matrix = evaluation[:, eval_cols]
    assert int(pivot_matrix.det()) % 2
    lift = -(pivot_matrix.inv() * evaluation[:, rest])
    scales = [lcm(*(int(x.q) for x in lift[:, i])) for i in range(26)]
    assert all(x % 2 for x in scales)
    kernel = Matrix.zeros(42, 26)
    for j, slot in enumerate(rest):
        kernel[slot, j] = scales[j]
        for i, pivot in enumerate(eval_cols):
            kernel[pivot, j] = int(lift[i, j] * scales[j])
    assert evaluation * kernel == Matrix.zeros(16, 26)

    s_columns = q.product_matrix(DEPTHS, 2)
    s = Matrix(1024, 75, lambda i, j: s_columns[j][i])
    coords = h[rows, :].inv() * s[rows, :]
    assert h * coords == s
    kcoords = Matrix(26, 75, lambda i, j: coords[rest[i], j] / scales[i])
    assert kernel * kcoords == coords
    assert all(int(denom(x)) % 2 for x in kcoords)
    columns4 = [[residue(kcoords[i, j], 4) for i in range(26)] for j in range(75)]
    columns256 = [[residue(kcoords[i, j], 256) for i in range(26)] for j in range(75)]
    assert q.local_smith_valuations(columns256, 2, 26) == [0] * 22 + [1, 1, 1, 2]

    missing = [6, 13, 19, 25]
    mod2_columns = [[residue(kcoords[i, j], 2) for i in range(26)] for j in range(75)]
    units = [[int(i == j) for i in range(26)] for j in missing]
    assert len(q.pivots(mod2_columns, 2)[0]) == 22
    assert len(q.pivots(mod2_columns + units, 2)[0]) == 26
    orders = []
    for j in missing:
        target = [2 * int(i == j) for i in range(26)]
        orders.append(2 if in_span_mod_four(columns4, target) else 4)
    assert orders == [2, 2, 2, 4]
    representatives = []
    for j, order in zip(missing, orders):
        representatives.append({'kernel_column': j, 'order': order,
                                'proper_product_coefficients': [[i, int(x)]
                                    for i, x in enumerate(kernel[:, j]) if x]})
    print(json.dumps({'depths': DEPTHS, 'proper_product_basis': selected,
                      'kernel_columns': missing, 'representatives': representatives,
                      'pin_evaluation_rank_mod_2': 16,
                      'quartet_product_smith_valuations': [0] * 22 + [1, 1, 1, 2]},
                     sort_keys=True, separators=(',', ':')))


if __name__ == '__main__':
    main()
