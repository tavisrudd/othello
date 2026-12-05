"""Dyadic integral proper-product certificates for canonical crowded profiles."""

import argparse
import hashlib
from collections import Counter
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, combinations_with_replacement, permutations, product
import json
import lzma
from pathlib import Path
import subprocess
import sys
import tempfile


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = spec_from_file_location('products', HERE / 'crowded-ten-search.py')
products = module_from_spec(spec)
spec.loader.exec_module(products)
spec = spec_from_file_location('domains', HERE / 'dyadic-profile-domains.py')
domains = module_from_spec(spec)
spec.loader.exec_module(domains)
spec = spec_from_file_location('supplement', HERE / 'crowded-ten-supplement.py')
supplement = module_from_spec(spec)
spec.loader.exec_module(supplement)
PATHS = ('', '0', '1', '2', '00', '01', '10', '11', '20', '21')


def frame(path):
    if not path:
        return ((1, 0), (0, 1))
    scale = 1 << len(path)
    tail = sum(int(bit) << i for i, bit in enumerate(path[1:], 1))
    if path[0] == '2':
        return ((tail, 1), (scale, 0))
    return ((1, int(path[0]) + tail), (0, scale))


def stretch(path, s):
    return ''.join(bit + '0' * (s - 1) for bit in path)


def ball_orbit(counts):
    arms = [(counts[1+i], counts[4+2*i], counts[5+2*i]) for i in range(3)]
    images = set()
    for ordered in permutations(arms):
        for flips in product((False, True), repeat=3):
            neighbors = tuple(a for a, _, _ in ordered)
            leaves = tuple(x for (_, b, c), flip in zip(ordered, flips)
                           for x in ((c, b) if flip else (b, c)))
            images.add((counts[0],) + neighbors + leaves)
    return images


def ord2(x):
    return (x & -x).bit_length()-1


@cache
def local_words(frames):
    n = len(frames)
    rows = []
    for word in range(1 << n):
        v = [f[(word >> i) & 1] for i, f in enumerate(frames)]
        if n == 2:
            rows.append(products.bracket(v[0], v[1]))
        else:
            rows.append((products.bracket(v[0], v[1]) * products.bracket(v[2], v[3]),
                         products.bracket(v[0], v[2]) * products.bracket(v[1], v[3])))
    if n == 2:
        least = min(ord2(x) for x in rows if x)
        return (tuple(int(x != 0 and ord2(x) == least) for x in rows),)
    best = None
    for i, j in combinations(range(16), 2):
        det = products.bracket(rows[i], rows[j])
        if det and (best is None or ord2(det) < best[0]):
            best = ord2(det), i, j
            if best[0] == 0:
                break
    least, i, j = best
    def bit(x):
        if x and ord2(x) < least:
            raise ValueError('nonintegral quartet Cramer coefficient')
        return int(x != 0 and ord2(x) == least)
    return (tuple(bit(products.bracket(v, rows[j])) for v in rows),
            tuple(bit(products.bracket(rows[i], v)) for v in rows))


def minor(frames):
    factors = {}
    for n in (2, 4):
        for b in combinations(range(10), n):
            table = local_words(tuple(frames[i] for i in b))
            factors[b] = [products.embed(b, row)[0] for row in table]
    echelon = {}
    selected, pivots, stages = [], [], []
    for q in range(3):
        for parts in products.partitions(products.LABELS, q):
            for indices in product(*(range(len(factors[b])) for b in parts)):
                mask = products.WORD_ONES
                for b, i in zip(parts, indices):
                    mask &= factors[b][i]
                while mask:
                    low = mask & -mask
                    pivot = low.bit_length()-1
                    if pivot not in echelon:
                        echelon[pivot] = mask
                        pivots.append(pivot)
                        selected.append([b if len(b)==2 else b+(i,)
                                         for b, i in zip(parts, indices)])
                        break
                    mask ^= echelon[pivot]
                if len(echelon) == 42:
                    return selected, pivots, stages+[42]
        stages.append(len(echelon))
    return selected, pivots, stages


@cache
def larger_words(frames):
    n = len(frames)
    pairs = {(i,j):tuple(products.bracket(frames[i][(w>>i)&1],frames[j][(w>>j)&1])
                         for w in range(1<<n)) for i,j in combinations(range(n),2)}
    matchings = supplement.noncrossing(tuple(range(n)))
    basis = {}
    for index, matching in enumerate(matchings):
        v = [1]*(1<<n)
        for edge in matching:
            v = [a*b for a,b in zip(v,pairs[edge])]
        coeff = [int(i==index) for i in range(len(matchings))]
        den = 1
        while True:
            for pivot,(other,c,d) in basis.items():
                if v[pivot] % 2:
                    v = [a-b for a,b in zip(v,other)]
                    common = max(den,d)
                    coeff = [x*(common//den)-y*(common//d) for x,y in zip(coeff,c)]
                    den = common
            pivot = next((j for j,x in enumerate(v) if x%2),None)
            if pivot is not None:
                basis[pivot] = v,coeff,den
                break
            if not any(v):
                raise ValueError('dependent bracket matching')
            v = [x//2 for x in v]
            den *= 2
    return [(tuple(x%2 for x in v),c,d) for v,c,d in basis.values()]


def complete_minor(frames, selected, pivots):
    echelon = {}
    def short(factor):
        b = factor if len(factor)==2 else factor[:4]
        i = 0 if len(b)==2 else factor[4]
        local = local_words(tuple(frames[j] for j in b))[i]
        return products.embed(b,local)[0]
    for parts,pivot in zip(selected,pivots):
        v = products.WORD_ONES
        for factor in parts:
            v &= short(factor)
        if products.insert((v,0),echelon,2)!=pivot:
            raise ValueError('inconsistent partial witness')
    extra, new = [], []
    for n in (6,8):
        for b in combinations(range(10),n):
            rest = tuple(j for j in range(10) if j not in b)
            small = [rest] if len(rest)==2 else [rest+(i,) for i in range(2)]
            for vals,c,d in larger_words(tuple(frames[j] for j in b)):
                for factor in small:
                    v = products.embed(b,vals)[0] & short(factor)
                    pivot = products.insert((v,0),echelon,2)
                    if pivot is not None:
                        extra.append(dict(large=b,small=factor,coeff=c,den=d))
                        new.append(pivot)
                        if len(echelon)==42:
                            return extra,new
    raise ValueError('proper products did not furnish a unit minor')


def check_profile_scan(cases):
    output = {}
    with tempfile.TemporaryDirectory(prefix='c1320-profile-') as tmp:
        exe = Path(tmp) / 'scan'
        subprocess.run(['c++','-O2','-std=c++17',str(HERE/'dyadic-profile-scan.cpp'),
                        '-o',str(exe)],check=True)
        for args,field in (([], 'profile_mask'), (['--any-hub'], 'any_mask')):
            raw = subprocess.run([str(exe),*args],check=True,capture_output=True)
            expected = {counts:(c[field], c['diameter']) for c in cases if c[field]
                        for counts in ball_orbit(c['counts'])}
            for line in raw.stdout.decode().splitlines():
                digits,mask,diameter=line.split()
                if expected.pop(tuple(map(int,digits)),None)!=(int(mask),int(diameter)):
                    raise ValueError('independent profile scan mismatch')
            if expected:
                raise ValueError('unvisited profile scan record')
            output[field] = dict(summary=raw.stderr.decode().strip(),
                                 rows_sha256=hashlib.sha256(raw.stdout).hexdigest())
    return output


def write_or_check(path, data, check):
    encoded = json.dumps(data,sort_keys=True,separators=(',',':')).encode()+b'\n'
    compressed = lzma.compress(encoded,preset=6)
    if check:
        if path.read_bytes()!=compressed:
            raise ValueError(f'replay differs: {path.name}')
    else:
        path.write_bytes(compressed)


def make_case(counts, mask, s):
    vertices = tuple(stretch(v,s) for v,n in zip(PATHS,counts) for _ in range(n))
    return case_from_vertices(counts,mask,vertices,s)


def case_from_vertices(counts,mask,vertices,s=None):
    frames = tuple(frame(v) for v in vertices)
    selected,pivots,stages = minor(frames)
    case = dict(p=2,counts=counts,scale=s,vertices=vertices,frames=frames,
                profile_mask=mask,witness=selected,pivots=pivots,stage_ranks=stages)
    if len(pivots)<42:
        case['extra'],case['extra_pivots'] = complete_minor(frames,selected,pivots)
    return case


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--profile-check',action='store_true')
    args=parser.parse_args()
    if args.profile_check:
        with lzma.open(HERE/'dyadic-profile-search.json.xz','rt') as data:
            cases=json.load(data)['cases']
        print(json.dumps(check_profile_scan(cases),sort_keys=True))
        return
    subprocess.run(['python3',str(HERE/'dyadic-profile-native.py'),'--check'],check=True)
    cases=[]
    for (hub,arms),(root_mask,any_mask) in domains.scan().items():
        counts = (hub,)+tuple(a for a,_,_ in arms)+tuple(n for _,b,c in arms for n in (b,c))
        orbit = ball_orbit(counts)
        counts = min(orbit)
        c=make_case(counts,root_mask,1)
        occupied = [p for p,n in zip(PATHS,counts) if n]
        def dist(a,b):
            shared = next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b)))
            return len(a)+len(b)-2*shared
        diameter = max(dist(a,b) for a,b in combinations(occupied,2))
        c.update(diameter=diameter,orbit=len(orbit),any_mask=any_mask)
        cases.append(c)
    cases.sort(key=lambda c:c['counts'])
    data=dict(schema=1, labelled=sum(c['orbit'] for c in cases),
              root_labelled=sum(c['orbit'] for c in cases if c['profile_mask']), cases=cases)
    write_or_check(HERE/'dyadic-profile-search.json.xz',data,args.check)
    print('qualifying records',data['labelled'],'representatives',len(cases),
          'pair/quartet ranks',dict(sorted(Counter(len(c['pivots']) for c in cases).items())))


if __name__=='__main__':
    main()
