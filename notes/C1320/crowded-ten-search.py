"""Exact pair and quartet witnesses on the two adjacent small-prime stars."""
import argparse
from collections import Counter
from functools import cache
from itertools import combinations, product
import json
import lzma
from math import comb
from pathlib import Path
import subprocess


HERE = Path(__file__).resolve().parent
LABELS = tuple(range(10))
WORD_ONES = (1 << 1024) - 1
BIT_PLANES = tuple(sum(1 << w for w in range(1024) if w >> j & 1) for j in LABELS)


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, length - 1):
            yield (first,) + tail


def orbit(counts, p):
    m, n = counts[:2]
    left, right = counts[2:2+p], counts[2+p:]
    result = set()
    for a, b in product(range(p), repeat=2):
        l = left[a:] + left[:a]
        r = right[b:] + right[:b]
        result.add((m, n) + l + r)
        result.add((n, m) + r + l)
    return result


def frames(p):
    return (((1, 0), (0, 1)), ((1, 0), (0, p))) + tuple(
        ((a, 1), (p, 0)) for a in range(p)
    ) + tuple(((1, p*b), (0, p*p)) for b in range(p))


def sides(p):
    # Each row gives the components of the tree after removing that vertex.
    left = tuple(range(2, 2+p))
    right = tuple(range(2+p, 2+2*p))
    all_vertices = (0, 1) + left + right
    return (tuple((x,) for x in left) + ((1,) + right,),
            tuple((x,) for x in right) + ((0,) + left,)) + tuple(
        (tuple(j for j in all_vertices if j != i),) for i in left + right)


def hull_leaves(counts, arms):
    # A marked vertex is an endpoint if at most one of its arms is occupied.
    return sum(1 for k, rows in zip(counts, arms) if k and
               sum(any(counts[i] for i in arm) for arm in rows) <= 1)


def best_demands(counts, p, arms):
    best = None
    demands = []
    for free in compositions(4, len(counts)):
        if any(f > k for f, k in zip(free, counts)):
            continue
        pins = tuple(k-f for k, f in zip(counts, free))
        # Sum the same-colour pair distances edge by edge.
        edge_counts = [(free[i], pins[i]) for i in range(2, len(counts))]
        edge_counts.append((free[0]+sum(free[2:2+p]), pins[0]+sum(pins[2:2+p])))
        score = sum(r*(4-r) + b*(6-b) for r, b in edge_counts)
        if best is not None and score < best:
            continue
        demand = max(k + sum(any(pins[i] for i in arm) for arm in rows)
                     for k, rows in zip(pins, arms) if k)
        if best is None or score > best:
            best, demands = score, []
        demands.append(demand)
    return min(demands), max(demands)


def source(counts, p, arms):
    if hull_leaves(counts, arms) <= 3:
        return 'three-leaf'
    if max(counts) >= (5 if p == 2 else 4):
        return 'repeated-hub'
    if p == 2 and min(sum(counts[2:2+p]), sum(counts[2+p:])) <= 2:
        return 'eight-near'
    return 'word-minor'


def valuation(x, p):
    if not x:
        raise ValueError('valuation of zero')
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def bracket(x, y):
    return x[0]*y[1] - x[1]*y[0]


@cache
def small(p, types):
    fs = frames(p)
    n = len(types)
    rows = []
    for word in range(1 << n):
        v = [fs[t][word >> j & 1] for j, t in enumerate(types)]
        if n == 2:
            rows.append(bracket(*v))
        else:
            rows.append((bracket(v[0],v[1])*bracket(v[2],v[3]),
                         bracket(v[0],v[2])*bracket(v[1],v[3])))
    if n == 2:
        divisor = p ** min(valuation(x, p) for x in rows if x)
        return (tuple(x // divisor % p for x in rows),)
    best = None
    for i, j in combinations(range(16), 2):
        det = bracket(rows[i], rows[j])
        if det and (best is None or valuation(det,p) < best[0]):
            best = (valuation(det,p), i, j, det)
            if best[0] == 0:
                break
    exponent, i, j, det = best
    divisor = p ** exponent
    unit_inverse = pow(det // divisor, -1, p)
    def reduce(numerator):
        quotient, remainder = divmod(numerator, divisor)
        if remainder:
            raise ValueError('nonintegral quartet')
        return quotient * unit_inverse % p
    return (tuple(reduce(bracket(row,rows[j])) for row in rows),
            tuple(reduce(bracket(rows[i],row)) for row in rows))


@cache
def embed(labels, values):
    result = [0, 0]
    for word, value in enumerate(values):
        if value:
            mask = WORD_ONES
            for j, label in enumerate(labels):
                mask &= BIT_PLANES[label] if word >> j & 1 else ~BIT_PLANES[label]
            result[value-1] |= mask
    return tuple(result)


@cache
def partitions(labels, quartets):
    if not labels:
        return ((),) if quartets == 0 else ()
    result = []
    for size in (2,4):
        left = quartets - int(size == 4)
        if left < 0 or len(labels)-size < 4*left:
            continue
        for tail in combinations(labels[1:], size-1):
            block = (labels[0],) + tail
            rest = tuple(x for x in labels if x not in block)
            result.extend((block,) + parts for parts in partitions(rest,left))
    return tuple(result)


def multiply(x, y, p):
    a,b = x
    c,d = y
    if p == 2:
        return a & c, 0
    return (a & c) | (b & d), (a & d) | (b & c)


def add_mod_three(x, y):
    a,b = x
    c,d = y
    return ((a & ~(c|d)) | (c & ~(a|b)) | (b & d),
            (b & ~(c|d)) | (d & ~(a|b)) | (a & c))


def insert(x, echelon, p):
    while x[0] or x[1]:
        mask = x[0] | x[1]
        bit = mask & -mask
        pivot = bit.bit_length()-1
        if pivot not in echelon:
            echelon[pivot] = x if bit & x[0] else x[::-1]
            return pivot
        previous = echelon[pivot]
        if p == 2:
            x = (x[0] ^ previous[0], 0)
        else:
            x = add_mod_three(x, previous[::-1] if bit & x[0] else previous)
    return None


def witness(counts, p):
    types = tuple(i for i, n in enumerate(counts) for _ in range(n))
    factors = {}
    for size in (2,4):
        for block in combinations(LABELS,size):
            values = small(p, tuple(types[i] for i in block))
            factors[block] = tuple(embed(block,v) for v in values)
    echelon = {}
    selected, pivots, stages = [], [], []
    for q in range(3):
        for parts in partitions(LABELS,q):
            for indices in product(*(range(len(factors[b])) for b in parts)):
                vector = (WORD_ONES, 0)
                for b, i in zip(parts,indices):
                    vector = multiply(vector, factors[b][i], p)
                pivot = insert(vector, echelon, p)
                if pivot is not None:
                    selected.append([list(b) if len(b)==2 else [*b,i]
                                     for b,i in zip(parts,indices)])
                    pivots.append(pivot)
                    if len(selected) == 42:
                        return selected, pivots, stages+[42]
        stages.append(len(selected))
    return selected, pivots, stages


def compute(primes):
    cases, summary = [], {}
    for p in primes:
        arms = sides(p)
        seen, counts_by_source, demands_by_source = set(), Counter(), Counter()
        for mult in compositions(10,2+2*p):
            if mult in seen:
                continue
            equiv = orbit(mult,p)
            seen.update(equiv)
            name = source(mult,p,arms)
            # Also check every fully occupied shape directly, including
            # overlaps with a previously proved theorem.
            if min(mult) > 0:
                name = 'word-minor'
            low, high = best_demands(mult,p,arms)
            counts_by_source[name] += len(equiv)
            demands_by_source[(name, 'forced' if low>p+1 else
                               'avoidable' if high>p+1 else 'none')] += len(equiv)
            if name == 'word-minor':
                selected, pivots, stages = witness(mult,p)
                cases.append(dict(prime=p,counts=mult,orbit=len(equiv),
                                  min_demand=low,max_demand=high,
                                  stage_ranks=stages,pivots=pivots,witness=selected))
        assert len(seen) == comb(10+2*p+1,2*p+1)
        summary[p] = dict(labelled=len(seen),sources=dict(sorted(counts_by_source.items())),
                          demand={f'{k}/{v}': n for (k,v),n in sorted(demands_by_source.items())})
    return dict(schema=1, summary=summary,cases=cases)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--output',type=Path,default=HERE/'crowded-ten-search.json.xz')
    args=parser.parse_args()
    # Run native and Evolve prerequisites afresh before local arithmetic.
    subprocess.run(['python3',str(HERE/'crowded-ten-ergodis.py'),'--check'],check=True)
    result=compute((2,3))
    pieces=[json.dumps(case,separators=(',',':')) for case in result['cases']]
    encoded=('{\n"schema":1,\n"summary":'+json.dumps(result['summary'],sort_keys=True)
             +',\n"cases":[\n'+',\n'.join(pieces)+'\n]}\n')
    if args.check:
        if lzma.decompress(args.output.read_bytes()).decode()!=encoded:
            raise ValueError('stored search differs')
    else:
        args.output.write_bytes(lzma.compress(encoded.encode(),preset=6))
    for p in (2,3):
        histogram=Counter(len(c['witness']) for c in result['cases'] if c['prime']==p)
        print(f'p={p} explicit orbit representatives by rank: {dict(sorted(histogram.items()))}')


if __name__=='__main__':
    main()
