"""Exact score chambers and existing spare-hub generation criteria.

Read-only, standard-library checker. Prints JSON to stdout; writes no files.
Set x=h/l. Every pairwise score intersection is tested, as is one rational
point in each complementary interval of the designated open cone. A witness
is an optimal free multiplicity vector satisfying a cited geometric theorem;
failure means only that these particular theorems did not certify generation.
"""
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


PATHS = ('', '0', '1', '2', '00', '01', '10', '11', '20', '21')
HERE = Path(__file__).resolve().parent


def distance(a, b):
    common = 0
    while common < min(len(a), len(b)) and a[common] == b[common]:
        common += 1
    return len(a) + len(b) - 2*common


def direction(a, b):
    """First neighbour from a toward b in the unsubdivided tree."""
    assert a != b
    return b[:len(a)+1] if b.startswith(a) else a[:-1]


def between(a, b, c):
    return distance(a, b) + distance(b, c) == distance(a, c)


def direct(counts):
    occupied = [i for i, n in enumerate(counts) if n]
    leaves = sum(len({direction(PATHS[i], PATHS[j])
                      for j in occupied if j != i}) <= 1 for i in occupied)
    if leaves <= 3:
        return 'three-leaf'
    if max(counts) >= 5:
        return 'five-hub'
    for i, n in enumerate(counts):
        if n != 4:
            continue
        arms = {}
        for j in occupied:
            if i != j:
                d = direction(PATHS[i], PATHS[j])
                arms[d] = arms.get(d, 0) + counts[j]
        if sorted(arms.values()) in ([1, 2, 3], [2, 2, 2]):
            return 'four-hub-arm'
    return None


def criterion(counts, free):
    """Integral diagonal-kernel lifts; exterior spare at repeated vertex."""
    occupied = [i for i, n in enumerate(free) if n]
    pattern = sorted(free[i] for i in occupied)
    if pattern == [1, 3]:
        repeated = next(i for i in occupied if free[i] == 3)
        if counts[repeated] > 3:
            return 'spare-hub-3+1'
    if pattern == [2, 2]:
        if any(counts[i] > 2 for i in occupied):
            return 'spare-hub-2+2'
    if pattern == [1, 1, 2]:
        repeated = next(i for i in occupied if free[i] == 2)
        singles = [i for i in occupied if free[i] == 1]
        if counts[repeated] > 2 and any(
            between(PATHS[repeated], PATHS[singles[k]], PATHS[singles[1-k]])
            for k in (0, 1)
        ):
            return 'spare-hub-singleton-median'
    return None


def canonical_mask(counts, offers):
    profiles = {(1,(3,1,1)):1,(1,(2,2,1)):2,(2,(3,1)):4,(2,(2,2)):8,(3,(3,)):16}
    best = None
    mask = 0
    for _,free,_ in offers:
        pins = [n-r for n,r in zip(counts,free)]
        demands = []
        present = 0
        for i,resident in enumerate(pins):
            if not resident:
                continue
            arms = {}
            for j,n in enumerate(pins):
                if i!=j and n:
                    arm = direction(PATHS[i],PATHS[j])
                    arms[arm] = arms.get(arm,0)+n
            demands.append(resident+len(arms))
            present |= profiles.get((resident,tuple(sorted(arms.values(),reverse=True))),0)
        key = tuple(demands.count(j) for j in (6,5,4))
        if best is None or key<best:
            best,mask = key,present
        elif key==best:
            mask |= present
    return mask


def score(counts, free):
    """Coefficients of h and l in the within-colour pair-distance sum."""
    result = [0, 0]
    for i, path in enumerate(PATHS[1:], 1):
        beyond = [j for j, p in enumerate(PATHS) if p.startswith(path)]
        r = sum(free[j] for j in beyond)
        b = sum(counts[j] - free[j] for j in beyond)
        result[len(path)-1] += r*(4-r) + b*(6-b)
    return tuple(result)


def offers(counts):
    labels = tuple(i for i, n in enumerate(counts) for _ in range(n))
    assert len(labels) == 10
    vectors = set()
    for subset in combinations(range(10), 4):
        free = [0]*10
        for label in subset:
            free[labels[label]] += 1
        vectors.add(tuple(free))
    return [(score(counts, free), free, criterion(counts, free))
            for free in sorted(vectors)]


def rational(x):
    return str(x)


def chambers(rows, sign):
    lines = sorted({s for s, _, _ in rows})
    lo, hi = (Fraction(0), Fraction(1)) if sign == '<' else (Fraction(1), None)
    crossings = set()
    for (a, b), (c, d) in combinations(lines, 2):
        if a != c:
            x = Fraction(d-b, a-c)
            if lo < x and (hi is None or x < hi):
                crossings.add(x)
    boundaries = [lo] + sorted(crossings) + ([hi] if hi is not None else [])
    result = []
    for a, b in zip(boundaries, boundaries[1:]):
        result.append((dict(kind='interval', lower=rational(a), upper=rational(b)),
                       (a+b)/2))
    if hi is None:
        result.append((dict(kind='interval', lower=rational(boundaries[-1]), upper='inf'),
                       boundaries[-1]+1))
    result.extend((dict(kind='point', value=rational(x)), x) for x in sorted(crossings))
    return result


def check(counts, sign):
    imported = direct(counts)
    if imported:
        return dict(counts=counts, status='proved', direct=imported,
                    regions_checked=0, missing=[])
    rows = offers(counts)
    missing, witnesses = [], []
    tests = chambers(rows, sign)
    for region, x in tests:
        maximum = max(a*x+b for (a, b), _, _ in rows)
        optimal = [(s, f, why) for s, f, why in rows if s[0]*x+s[1] == maximum]
        good = next(((s, f, why) for s, f, why in optimal if why), None)
        if good is None:
            missing.append(dict(region, canonical_mask=canonical_mask(counts,optimal), optimal_free=[f for _, f, _ in optimal],
                                optimal_scores=sorted({s for s, _, _ in optimal})))
        else:
            s, f, why = good
            witnesses.append(dict(region, free=f, score=s, theorem=why))
    return dict(counts=counts, status='proved' if not missing else
                ('partial' if witnesses else 'unresolved'),
                regions_checked=len(tests), witnesses=witnesses, missing=missing)


def main():
    source = json.loads((HERE/'dyadic-profile-chambers.json').read_text())
    output = dict(schema=1, variable='x=h/l', cones={})
    for sign in ('<', '>'):
        layouts = [check(tuple(counts), sign) for counts in source[sign]['residual']]
        output['cones'][sign] = dict(
            layouts=len(layouts),
            statuses={name: sum(c['status'] == name for c in layouts)
                      for name in ('proved', 'partial', 'unresolved')},
            missing_regions=sum(len(c['missing']) for c in layouts),
            missing_masks={k:sum(r['canonical_mask']==k for c in layouts for r in c['missing'])
                           for k in sorted({r['canonical_mask'] for c in layouts for r in c['missing']})},
            cases=layouts)
    print(json.dumps(output, sort_keys=True, separators=(',', ':')))


if __name__ == '__main__':
    main()
