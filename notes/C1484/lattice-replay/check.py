"""Exact, deterministic direct checks of the private C1484 decision bounds."""
import argparse
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
import json
from math import ceil, floor, gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACKET = HERE.parent / 'replay' / 'paired.json'
DIGEST = 'beb171d4398110359b89431e2138ed2193b1126501f49616614f572d10b95918'
OUTPUT = HERE / 'bounds.json'


def check(cond, label):
    if not cond:
        raise ValueError(label)


def shift(record, step):
    n, u, v, l, h, d = record
    return (n, u+n*step, v+step*(2*u+n*step), l+step, h+step, d)


def merge(a, b):
    if a is None:
        return b
    n, u, v, l, h, d = a
    m, y, z, lo, hi, e = b
    return n+m, u+y, v+z, min(l, lo), max(h, hi), gcd(d, e, l-lo)


def stages(weights, g):
    # Primary packet-style DP of residuals. Retain the final two child records.
    cells = {0: (1, 0, 0, 0, 0, 0)}
    for w in weights:
        a = (w+g//2)//g
        fresh, branches = {}, {}
        for key, row in cells.items():
            for sign in (-1, 1):
                t = key+sign*a
                part = shift(row, sign*(w-g*a))
                fresh[t] = merge(fresh.get(t), part)
                branches.setdefault(t, []).append(part)
        cells = fresh
    return ({k: shift(c, k*g) for k,c in cells.items()},
            {k: [shift(x, k*g) for x in children] for k,children in branches.items()})


def reverse_subsets(weights, g):
    # Independent DP on subsets of negated weights. Hold distance from
    # maximum via gcd on maxima, and scale back from unsigned sums at the end.
    rows = {0: (1, 0, 0, 0, 0, 0)}
    scale = 0
    for w in reversed(weights):
        q = (2*w+g)//(2*g)
        scale += q
        nxt = rows.copy()
        for i, (n, y, z, l, h, d) in rows.items():
            t = i+q
            a, b = l+w, h+w
            m, v, s, low, high, delta = nxt.get(t, (0, 0, 0, a, b, 0))
            nxt[t] = (m+n, v+y+n*w, s+z+2*y*w+n*w*w, min(low,a), max(high,b),
                      gcd(delta,d,b-high))
        rows = nxt
    base = sum(weights)
    return {scale-2*i: (n, base*n-2*y, base*base*n-4*base*y+4*z,
                        base-2*h, base-2*l, 2*d)
            for i,(n,y,z,l,h,d) in rows.items()}


def direct(values):
    lo, hi = min(values), max(values)
    return (len(values), sum(values), sum(x*x for x in values), lo, hi,
            gcd(*(x-y for x,y in combinations(values, 2))))


def upper(D, r, n, u, v):
    """Maximal relaxed *count* for X >= r, with u and v unnormalized."""
    check(n > 0 and 1 <= r <= D, 'invalid query')
    if D == 1:
        return F(u)
    if v <= r*u:
        if u == n*r:
            return F(n)
        if r == 1:
            return F(u)
        i = min(r-2, (r*u-v)//(r*n-u))
        check(0 <= i <= r-2, 'fan index')
        return F(v-(2*i+1)*u+i*(i+1)*n, (r-i)*(r-i-1))
    if v <= (r+D)*u-r*D*n:
        return F(n)
    check(r < D, 'middle triangle')
    return F((r+D)*u-v, r*D)


def sharp(D, r, n, u, v):
    complement = upper(D, D-r+1, n, D*n-u, D*D*n-2*D*u+v)
    return n-complement, upper(D, r, n, u, v)


def cantelli(n, u, v, t):
    spread = n*v-u*u
    check(spread >= 0, 'negative variance')

    def bound(delta):
        return F(n) if delta <= 0 else F(n*spread, spread+delta*delta)
    return n-bound(u-n*(t-1)), bound(n*t-u)


def round_in(pair):
    return ceil(pair[0]), floor(pair[1])


METHODS = ('original', 'peeled_raw', 'peeled_grid', 'sharp_relaxed', 'sharp_integer')


def bounds(row, t):
    n, u, v, lo, hi, d = row
    if t <= lo or t > hi:
        a = n if t <= lo else 0
        return {k: (a, a) for k in METHODS}
    original = cantelli(n, u, v, t)
    check(d > 0 and (hi-lo)%d == 0, 'cell spacing')
    if n == 2:
        return dict({k: (1, 1) for k in METHODS}, original=original)
    D, r = (hi-lo)//d, (t-lo+d-1)//d
    m, y, z = n-2, u-lo-hi, v-lo*lo-hi*hi
    a, rem = divmod(y-lo*m, d)
    b, rem2 = divmod(z-2*lo*y+lo*lo*m, d*d)
    check(rem == rem2 == 0, 'lattice conversion')
    raw = round_in(cantelli(m, y, z, t))
    grid = round_in(cantelli(m, a, b, r))
    relaxed = sharp(D, r, m, a, b)
    integer = round_in(relaxed)
    check(raw[0] <= grid[0] <= integer[0] <= integer[1] <= grid[1] <= raw[1],
          'rounded enclosure ordering')
    return dict(original=original, **{k: (x+1, y+1) for k,(x,y)
                                     in zip(METHODS[1:], (raw, grid, relaxed, integer))})


def encode(x):
    return [hex(x.numerator), hex(x.denominator)]


def summarize(pair, total):
    lo, hi = [F(t, total) for t in pair]
    check(0 <= lo <= hi <= 1, 'global enclosure')
    def decision(alpha):
        return 'reject' if hi <= alpha else 'do_not_reject' if lo > alpha else 'undecided'
    vals = lo, hi, hi-lo
    return dict(exact=list(map(encode, vals)),
                decimal=[(floor(a*10**15), ceil(a*10**15)) for a in vals],
                at_005=decision(F(1,20)), at_0035=decision(F(7,200)))


def check_refinement(row, children, t):
    big = bounds(row, t)
    small = [bounds(c, t) for c in children]
    for method in ('sharp_relaxed', 'sharp_integer'):
        lo, hi = big[method]
        left, right = [sum(child[method][i] for child in small) for i in (0, 1)]
        check(lo <= left <= right <= hi, 'refinement containment')
    return big


def experiment(weights, step, t):
    cells, pieces = stages(weights, step)
    check(reverse_subsets(weights, step) == cells, 'independent gcd and moment DP')
    check(sum(c[0] for c in cells.values()) == 2**len(weights), 'total mass')
    intervals = [check_refinement(row, pieces[k], t) for k,row in cells.items()]
    result = {k: summarize([sum(x[k][i] for x in intervals) for i in (0,1)],
                           2**len(weights)) for k in METHODS}
    ambiguous = [row for row in cells.values() if row[3] < t <= row[4]]
    witness_count = 0
    for n,u,v,l,h,d in ambiguous:
        if n > 2:
            D = (h-l)//d
            r = (t-l-1)//d + 1
            a = (u-l*n)//d - D
            b = (v-2*l*u+l*l*n)//(d*d) - D*D
            check_contact(D, r, n-2, a, b)
            check_contact(D, D-r+1, n-2, D*(n-2)-a, D*D*(n-2)-2*D*a+b)
            witness_count += 2
    return dict(cells=len(cells), ambiguous=len(ambiguous), methods=result,
                primal_checks=witness_count,
                spacing=sorted(Counter(r[5] for r in cells.values()).items()),
                ambiguous_spacing=sorted(Counter(r[5] for r in ambiguous).items()))


def packet_case():
    blob = PACKET.read_bytes()
    check(sha256(blob).hexdigest() == DIGEST, 'source certificate')
    row = json.loads(blob)
    data = experiment(row['weights'], row['step'], row['threshold'])
    old = row['exact_hex']['moments']
    check(data['methods']['original']['exact'][:2] == old, 'original fractions')
    check(data['cells'] == 2685 and data['ambiguous'] == 65, 'packet size')
    def width(method):
        num, den = data['methods'][method]['exact'][2]
        return F(int(num,16), int(den,16))
    # Ten leading decimal digits of each improvement, rounded down.
    gains = {}
    for name,left,right,k in [('peel','original','peeled_raw',83),
                              ('grid','peeled_raw','peeled_grid',18),
                              ('fan','peeled_grid','sharp_integer',24)]:
        val = floor((width(left)-width(right))*10**k)
        check(10**9 <= val < 10**10, 'gap magnitude')
        gains[name] = [val,k]
    data.update(source=DIGEST, threshold=row['threshold'], step=row['step'],
                gap_floors=gains)
    return data


def masses(points, n, u, v):
    # Lagrange interpolation of point indicators. This tests the moment
    # equations directly and uses no case split from the polygon formula.
    if len(points) == 1:
        x = points[0]
        if u == x*n and v == x*x*n:
            return (F(n),)
    elif len(points) == 2:
        a, b = points
        if v == (a+b)*u-a*b*n and a*n < u < b*n:
            return (F(b*n-u, b-a), F(u-a*n, b-a))
    else:
        a, b, c = points
        top = (v-(b+c)*u+b*c*n, (a+c)*u-v-a*c*n, v-(a+b)*u+a*b*n)
        if min(top) > 0:
            bottom = ((a-b)*(a-c), (b-a)*(c-b), (c-a)*(c-b))
            return tuple(F(x,y) for x,y in zip(top, bottom))
    return None


def check_contact(D, r, n, u, v):
    # Locate an attaining law in the fan, including edges and vertices.
    # The selected candidates only reduce search. Validate each witness
    # directly against the prescribed first and second moments.
    marks = {0,r,D}
    if u != n*r:
        j = (v-r*u)//(u-n*r)
        marks.update(z for z in (j-1,j,j+1) if 0 <= z <= D)
    target = upper(D,r,n,u,v)
    for size in (1,2,3):
        for xs in combinations(sorted(marks), size):
            ws = masses(xs,n,u,v)
            if ws and sum(w for w,x in zip(ws,xs) if x >= r) == target:
                check(all(sum(w*x**k for w,x in zip(ws,xs)) == val
                          for k,val in enumerate((n,u,v))), 'large primal')
                return
    raise ValueError('no attaining support')


@lru_cache(maxsize=None)
def vertices(D, n, u, v):
    out = []
    for size in (1,2,3):
        for xs in combinations(range(D+1), size):
            weights = masses(xs, n, u, v)
            if weights:
                check(all(sum(w*x**k for w,x in zip(weights,xs)) == moment
                          for k,moment in enumerate((n,u,v))), 'LP support')
                out.append((xs, weights))
    check(out, 'empty polytope')
    return out


def extremes(D, r, n, u, v):
    tails = [sum((w for x,w in zip(xs,ws) if x >= r), F(0))
             for xs,ws in vertices(D,n,u,v)]
    return min(tails), max(tails)


def test_lp():
    stats = Counter()
    for D in range(1,8):
        for n in range(1,7):
            moments = {(sum(x), sum(i*i for i in x))
                       for x in combinations_with_replacement(range(D+1), n)}
            for u,v in sorted(moments):
                stats['records'] += 1
                for xs,_ in vertices(D,n,u,v):
                    stats['support_size_'+str(len(xs))] += 1
                for r in range(1,D+1):
                    pair = sharp(D,r,n,u,v)
                    check(pair == extremes(D,r,n,u,v), 'LP extrema')
                    if u == n*r:
                        if v == r*u:
                            stats['point_at_r'] += 1
                            check(pair == (n,n), 'point mass')
                        else:
                            stats['mean_at_r_with_spread'] += 1
                            check(pair[1] < n, 'false all-success case')
                    if r == 1:
                        stats['r_first'] += 1
                    if r == D:
                        stats['r_last'] += 1
                    if D <= 2:
                        check(pair[0] == pair[1], 'three-point determination')
                    stats['queries'] += 1
    return dict(stats)


@lru_cache(maxsize=None)
def checked_small(values):
    row = direct(values)
    n,u,v,lo,hi,d = row
    records = []
    for t in range(-1,8):
        b = bounds(row,t)
        count = sum(x >= t for x in values)
        check(all(l <= count <= h for l,h in b.values()), 'lost true count')
        pool = list(values)
        if hi == lo or t <= lo or t > hi:
            expected = count,count
        else:
            pool.remove(lo)
            pool.remove(hi)
            if not pool:
                expected = 1,1
            else:
                grid = list(range(lo,hi+1,d))
                norm = [grid.index(z) for z in pool]
                th = sum(z < t for z in grid)
                a,c = extremes(len(grid)-1, th, len(norm), sum(norm),
                               sum(z*z for z in norm))
                expected = 1+a,1+c
        check(b['sharp_relaxed'] == expected and b['sharp_integer'] == round_in(expected),
              'peeling and rounding')
        records.append((b['sharp_relaxed'], b['sharp_integer']))
    return records


def test_splits():
    stats = Counter()
    for n in range(1,7):
        for xs in combinations_with_replacement(range(7),n):
            parent = checked_small(xs)
            stats['histograms'] += 1
            stats['singleton_supports'] += (xs[0] == xs[-1])
            stats['thresholds'] += len(parent)
            stats['ties'] += len(set(xs))
            # Every nonempty proper binary split up to interchange of children.
            seen = set()
            for mask in range(1, 1 << (n-1)):
                a = tuple(x for i,x in enumerate(xs) if mask & (1 << i))
                b = tuple(x for i,x in enumerate(xs) if not mask & (1 << i))
                seen.add(tuple(sorted((a,b))))
            for left,right in sorted(seen):
                check(merge(direct(left), direct(right)) == direct(xs), 'gcd merge')
                for p,a,b in zip(parent, checked_small(left), checked_small(right)):
                    for (l,h),(x,y),(v,w) in zip(p,a,b):
                        check(l <= x+v <= y+w <= h, 'small split')
                    stats['split_thresholds'] += 1
                stats['splits'] += 1
    return dict(stats)


def six_case():
    ws = list(range(100,106))
    result = experiment(ws, 100, 413)
    scores = [sum(x*y for x,y in zip(ws, s)) for s in product((-1,1), repeat=6)]
    check(scores.count(413) == 1 and sum(x>=413 for x in scores) == 3, 'tie check')
    result.update(weights=ws, step=100, threshold=413, exact_successes=3, ties=1)
    expected = [(F(1), 1+F(6*35,62)),
                                         (2,3),(2,3),(2,2+F(8,6)),(2,3)]
    for name, interval in zip(METHODS, expected):
        check(result['methods'][name] == summarize(interval,64), 'six-block example')
    return result


def run():
    data = dict(schema=1, decimal_scale=10**15, lp=test_lp(), splits=test_splits(),
                packet=packet_case(), six=six_case())
    for case in ('packet','six'):
        for method,record in data[case]['methods'].items():
            print(case,method,*[x[0] for x in record['decimal']],record['at_005'],
                  record['at_0035'])
    print(data['lp'])
    print(data['splits'])
    return (json.dumps(data,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--check', action='store_true')
    args = parser.parse_args()
    blob = run()
    if args.write:
        OUTPUT.write_bytes(blob)
    else:
        check(OUTPUT.read_bytes() == blob, 'JSON mismatch')
