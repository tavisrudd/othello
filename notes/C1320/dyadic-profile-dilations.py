"""Reduced proper-product factor tables under uniform dyadic edge dilation."""
from fractions import Fraction
import hashlib
from math import factorial, prod
import importlib.util
from itertools import combinations_with_replacement
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('profile_search', here / 'dyadic-profile-search.py')
search = importlib.util.module_from_spec(spec)
spec.loader.exec_module(search)


def tables(scale):
    frames = [search.frame(search.stretch(path, scale)) for path in search.PATHS]
    return {arity: tuple(search.local_words(block) for block in combinations_with_replacement(frames, arity))
            for arity in (2, 4)}


def sextet_numerators(t):
    # Symbolically bounded degree: three brackets (degree <=4 each) and
    # one matching coefficient (degree <=4).
    columns = [((1,0),(0,t*t)), ((1,t),(0,t*t)),
               ((1,1),(0,t*t)), ((1,1+t),(0,t*t)),
               ((0,1),(t*t,0)), ((t,1),(t*t,0))]
    coeff = (1+t-t*t,t*t*(t+1),-t*t,-t**3*(t+2),t*t)
    matchings = search.supplement.noncrossing(tuple(range(6)))
    nums = []
    for word in range(64):
        v = [f[(word>>j)&1] for j,f in enumerate(columns)]
        nums.append(sum(c*prod(search.products.bracket(v[i],v[j]) for i,j in m)
                        for c,m in zip(coeff,matchings)))
    return nums


def interpolate(values):
    # Newton's forward formula on the 17 consecutive inputs 0,...,16.
    work = list(values)
    result = [Fraction(0)]*len(work)
    falling = [1]
    for k in range(len(result)):
        for j,b in enumerate(falling):
            result[j] += Fraction(work[0]*b,factorial(k))
        falling = [a-k*b for a,b in zip([0]+falling,falling+[0])]
        work = [b-a for a,b in zip(work,work[1:])]
    if any(x.denominator!=1 for x in result):
        raise ValueError('nonintegral polynomial')
    return tuple(int(x) for x in result)


def exceptional_orbit():
    polys = [interpolate(v) for v in zip(*(sextet_numerators(t) for t in range(17)))]
    if any(any(f[:5]) for f in polys):
        raise ValueError('sextet numerator is not divisible by T^5')
    values = tuple(f[5]%2 for f in polys)
    ranks = {}
    core = search.products
    for arm in ('0','1','2'):
        frames = tuple(search.frame(p) for p in (arm,)*4+search.PATHS[4:])
        selected,_,stages = search.minor(frames)
        basis = {}
        for parts in selected:
            mask = core.WORD_ONES
            for factor in parts:
                b = factor[:4]
                i = factor[4] if len(factor)==5 else 0
                mask &= core.embed(b,search.local_words(tuple(frames[j] for j in b))[i])[0]
            core.insert((mask,0),basis,2)
        for q in search.local_words(frames[:4]):
            mask = core.embed((0,1,2,3),q)[0] & core.embed((4,5,6,7,8,9),values)[0]
            core.insert((mask,0),basis,2)
        if len(basis)!=42:
            raise ValueError('sextet did not complete the exceptional shape')
        ranks[arm] = [stages[-1],len(basis)]
    return dict(reduced_sextet_ones=[i for i,x in enumerate(values) if x], arm_ranks=ranks)


def main():
    reference = tables(1)
    for scale in range(2, 15):
        current = tables(scale)
        if current != reference:
            raise ValueError(f'changed proper-factor reductions at scale {scale}')
    result = {}
    for arity, table in reference.items():
        encoded = b''.join(bytes(row) for block in table for row in block)
        result[arity] = dict(types=len(table), bytes=len(encoded), sha256=hashlib.sha256(encoded).hexdigest())
    print(json.dumps(dict(scales=list(range(1, 15)), tables=result, exceptional=exceptional_orbit()), sort_keys=True))


if __name__ == '__main__':
    main()
