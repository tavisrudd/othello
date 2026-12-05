#!/usr/bin/env python3
"""Select exact word minors for pin-kernel-replay.py. All reported weights are integers."""
from functools import cache, reduce
from itertools import combinations, permutations
from math import gcd


def parity(order):
    return (-1)**sum(a > b for i, a in enumerate(order) for b in order[i+1:])


def determinant(rows):
    return sum(parity(order)*prod_int(rows[i][j] for i, j in enumerate(order))
               for order in permutations(range(len(rows))))


def prod_int(values):
    result = 1
    for value in values:
        result *= value
    return result


@cache
def tensor(slots, rows):
    """Balanced standard words by complementary minors, followed by slot shears."""
    n = len(rows)
    values = [0]*(1 << n)
    for left in combinations(range(n), n//2):
        right = tuple(j for j in range(n) if j not in left)
        values[sum(1 << j for j in right)] = (
            parity(left+right)*determinant([rows[j] for j in left])
            *determinant([rows[j] for j in right]))
    for k, slot in enumerate(slots):
        bit = 1 << k
        for word in range(1 << n):
            if not word & bit:
                values[word] += SLOPES[slot]*values[word | bit]
    return values


@cache
def restrict(slots):
    return [sum(((w >> slot) & 1) << j for j, slot in enumerate(slots))
            for w in range(1024)]


def primitive(column):
    divisor = reduce(gcd, column, 0)
    return [x//divisor for x in column] if divisor > 1 else column


def valuation(x, p):
    assert x
    x = abs(x)
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def space(last, z):
    triple = tuple(i for i in range(6, 10) if i != last)
    others = (0, 1, 2, 3, 4, 5, last)
    frame = ((1, 0), (0, 1), (1, 1))
    # Three conic rows are independent. A B<-C shear sets x_0,x_1,x_2 to zero.
    for t in others[3:]:
        quartet = triple+(t,)
        sextet = tuple(i for i in others if i != t)
        projected = tuple(z if i == last else (1, SLOPES[i], SLOPES[i]**2)
                          for i in sextet)
        six = tensor(sextet, projected)
        qr, sr = restrict(quartet), restrict(sextet)
        # Order rows by their B/C blocks when factoring the 10-by-10 determinant.
        sign = parity(quartet+sextet)
        for direction in frame[:2]:
            four = tensor(quartet, frame+(direction,))
            yield [sign*four[a]*six[b] for a, b in zip(qr, sr)]


@cache
def matchings(slots):
    if not slots:
        return [()]
    return [((slots[0], slots[i]),)+a+b
            for i in range(1, len(slots), 2)
            for a in matchings(slots[1:i]) for b in matchings(slots[i+1:])]


@cache
def match_columns(slots):
    cols = []
    for edges in matchings(tuple(range(len(slots)))):
        col = []
        for w in range(1 << len(slots)):
            v = 1
            for i, j in edges:
                x, y = (w >> i) & 1, (w >> j) & 1
                v *= (0 if y else -1) if x else (1 if y else SLOPES[slots[j]]-SLOPES[slots[i]])
            col.append(v)
        cols.append(col)
    return cols


@cache
def kernel(slots):
    mask = sum(1 << j for j, i in enumerate(slots) if i < 6)
    tests = [i for i in range(1 << len(slots)) if not i & mask]
    out, previous = [], []
    for column in match_columns(slots):
        for row, other in previous:
            if column[row]:
                a, b = other[row], column[row]
                column = primitive([a*x-b*y for x, y in zip(column, other)])
        pivot = next((row for row in tests if column[row]), None)
        if pivot is None:
            out.append(column)
        else:
            previous.append((pivot, column))
    return out


def products(p, depths):
    for size in (4, 6, 8):
        for slots in combinations(range(10), size):
            if sum(i < 6 for i in slots) < 4 or not kernel(slots):
                continue
            comp = tuple(i for i in range(10) if i not in slots)
            def weights(sub):
                return [sum(depths[slot] for j, slot in enumerate(sub) if w & (1 << j))
                        for w in range(1 << len(sub))]
            first = list(saturate(kernel(slots), weights(slots), p))
            second = list(saturate(match_columns(comp), weights(comp), p))
            ra, rb = restrict(slots), restrict(comp)
            for h, (v, _, _, _, prefix) in enumerate(first):
                for j, (u, _, _, _, suffix) in enumerate(second):
                    col = [v[a]*u[b] for a, b in zip(ra, rb)]
                    yield dict(kind='product', support=slots, first=h, second=j, kernel_rows=prefix, complement_rows=suffix), col


def saturate(columns, weights, p):
    """Local elimination by columns, retaining a unit pivot for each new column."""
    previous = []
    for col in columns:
        for row, val, other in previous:
            if col[row]:
                a, b = val, col[row]
                g = gcd(a, b)
                a, b = a//g, b//g
                col = primitive([a*y-b*x for x, y in zip(other, col)])
        if not any(col):
            continue
        col = primitive(col)
        row = min((i for i, x in enumerate(col) if x),
                  key=lambda i: weights[i]+valuation(col[i], p))
        previous.append((row, col[row], col))
        exp = weights[row]+valuation(col[row], p)
        residue = [0]*len(col)
        for i, x in enumerate(col):
            if x and (v := valuation(x, p))+weights[i] == exp:
                residue[i] = (x//p**v) % p
        yield col, row, exp, residue, [entry[0] for entry in previous[:-1]]


def include(basis, residue, p):
    residue = residue.copy()
    for i, other in basis:
        a = residue[i]
        if a:
            residue = [(x-a*y) % p for x, y in zip(residue, other)]
    row = next((i for i, x in enumerate(residue) if x), None)
    if row is None:
        return None
    inverse = pow(residue[row], -1, p)
    basis.append((row, [(x*inverse) % p for x in residue]))
    return row


def det_mod(columns, rows, p):
    a = [[column[i] for column in columns] for i in rows]
    d = 1
    for j in range(len(rows)):
        i = next(i for i in range(j, len(rows)) if a[i][j] % p)
        if i != j:
            a[i], a[j] = a[j], a[i]
            d = -d
        d = d*a[j][j] % p
        inverse = pow(a[j][j], -1, p)
        for i in range(j+1, len(rows)):
            factor = a[i][j]*inverse % p
            a[i] = [(x-factor*y) % p for x, y in zip(a[i], a[j])]
    return d


SLOPES = tuple(range(10))
WORD_WEIGHTS = [(w.bit_count(), (w & 63).bit_count()) for w in range(1024)]


def run(p, b, g, slopes=tuple(range(10))):
    global SLOPES
    if SLOPES != slopes:
        SLOPES = slopes
        for f in (tensor, match_columns, kernel):
            f.cache_clear()
    weights = [n*b+m*g for n, m in WORD_WEIGHTS]
    basis, chosen, columns = [], [], []
    # Store the weakest comparison of each slope. Their intersection is the
    # precise domain certified by these chosen words and these normalizations.
    bounds = {}
    slope = [0, 0]
    depths = [b+g]*6+[b]*4
    def sources():
        # Try all proper factors first, so every later addition measures a
        # kernel direction missing from the full intrinsic proper-product sum.
        for spec, col in products(p,depths):
            yield 'proper', spec, [col]
        for last in range(6, 10):
            t = SLOPES[last]
            z = (1,t,t*t)
            yield 'conic', dict(last=last, z=z), space(last,z)
    counts = dict(proper=0, conic=0)
    for kind, spec, generators in sources():
        for k, (col, row, exp, reduced, previous_rows) in enumerate(saturate(generators, weights, p)):
            pivot = include(basis, reduced, p)
            if pivot is None:
                continue
            assert all(col[w] == 0 for w in range(0, 1024, 64))
            chosen.append(dict(family=kind, params=spec, saturated_column=k, prior_rows=previous_rows, anchor=row))
            counts[kind] += 1
            columns.append(reduced)
            c = exp-weights[row]
            for t in range(2):
                slope[t] += WORD_WEIGHTS[pivot][t]-WORD_WEIGHTS[row][t]
            for i, x in enumerate(col):
                if x:
                    v = valuation(x, p)-c
                    ij = tuple(a-h for a, h in zip(WORD_WEIGHTS[i], WORD_WEIGHTS[row]))
                    bounds[ij] = min(v, bounds.get(ij, v))
        if len(basis) == 26:
            break
    assert len(basis) <= 26
    rows = [i for i, _ in basis]
    assert len(basis) == 26, (p, b, g, counts)
    return dict(prime=p, slopes=slopes, free_depth=b, gap=g, rank=len(rows), rows=rows,
                chosen=chosen, additions=counts, minor_mod=det_mod(columns, rows, p),
                minor_slope=slope,
                integral_conditions=[[c, *ij] for ij, c in sorted(bounds.items())])
