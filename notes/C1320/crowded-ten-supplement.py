"""Complete residual pair/quartet searches using exact larger proper factors."""
import argparse
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
import lzma
from pathlib import Path
import subprocess
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = spec_from_file_location('small_products', HERE/'crowded-ten-search.py')
core = module_from_spec(spec)
spec.loader.exec_module(core)


@cache
def noncrossing(labels):
    if not labels:
        return ((),)
    return tuple(((labels[0],labels[j]),) + inside + outside
                 for j in range(1,len(labels),2)
                 for inside in noncrossing(labels[1:j])
                 for outside in noncrossing(labels[j+1:]))


@cache
def basis(types,p):
    n = len(types)
    frames = [core.frames(p)[i] for i in types]
    pairs = {(i,j): [core.bracket(frames[i][(w>>i)&1],frames[j][(w>>j)&1])
                      for w in range(1<<n)] for i,j in combinations(range(n),2)}
    matchings = noncrossing(tuple(range(n)))
    echelon = {}
    result = []
    for k,matching in enumerate(matchings):
        values = [1]*(1<<n)
        for edge in matching:
            values = [a*b for a,b in zip(values,pairs[edge])]
        coeff = [int(i==k) for i in range(len(matchings))]
        den = 1
        while True:
            for pivot,(other,c,d) in echelon.items():
                factor = values[pivot]*pow(other[pivot],-1,p) % p
                if factor:
                    values = [x-factor*y for x,y in zip(values,other)]
                    multiple = max(den,d)  # both denominators are powers of p
                    coeff = [x*(multiple//den)-factor*y*(multiple//d)
                             for x,y in zip(coeff,c)]
                    den = multiple
            pivot = next((i for i,v in enumerate(values) if v%p),None)
            if pivot is not None:
                echelon[pivot] = (values,coeff,den)
                result.append((tuple(x%p for x in values),coeff,den))
                break
            if not any(values):
                raise ValueError('noncrossing matching dependence')
            values = [x//p for x in values]
            den *= p
    return result


def rescue(case):
    p = case['prime']
    counts = case['counts']
    types = tuple(i for i,n in enumerate(counts) for _ in range(n))
    def short(factor):
        block = tuple(factor[:4] if len(factor)==5 else factor)
        index = factor[-1] if len(factor)==5 else 0
        values = core.small(p,tuple(types[i] for i in block))[index]
        return core.embed(block,values)
    echelon = {}
    for parts,stored in zip(case['witness'],case['pivots']):
        v = (core.WORD_ONES,0)
        for factor in parts:
            v=core.multiply(v,short(factor),p)
        if core.insert(v,echelon,p)!=stored:
            raise ValueError('primary pivot mismatch')
    extra,pivots=[],[]
    for n in (6,8):
        for block in combinations(core.LABELS,n):
            rest = tuple(i for i in core.LABELS if i not in block)
            small_factors = [rest+(i,) for i in range(2)] if len(rest)==4 else [rest]
            for values,coeff,den in basis(tuple(types[i] for i in block),p):
                large = core.embed(block,values)
                for s in small_factors:
                    v = core.multiply(large,short(s),p)
                    pivot = core.insert(v,echelon,p)
                    if pivot is not None:
                        extra.append(dict(large=block,coeff=coeff,den=den,small=s))
                        pivots.append(pivot)
                        if len(echelon)==42:
                            return dict(prime=p,counts=counts,extra=extra,pivots=pivots)
    return dict(prime=p,counts=counts,extra=extra,pivots=pivots)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    subprocess.run(['python3',str(HERE/'crowded-ten-ergodis.py'),'--check'],check=True)
    search=json.loads(lzma.decompress((HERE/'crowded-ten-search.json.xz').read_bytes()))
    residual=[c for c in search['cases'] if len(c['pivots'])<42]
    cases=[rescue(c) for c in residual]
    result={'schema':1,'cases':cases}
    encoded=json.dumps(result,separators=(',',':'),sort_keys=True)+'\n'
    output=HERE/'crowded-ten-supplement.json'
    if args.check:
        if encoded!=output.read_text():
            raise ValueError('supplement differs')
    else:
        output.write_text(encoded)
    print('final ranks:',sorted({len(c['pivots'])+len(s['pivots'])
                                 for c,s in zip(residual,cases)}))


if __name__=='__main__':
    main()
