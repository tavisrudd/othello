"""Polynomial octet lift along uniform dilations of the first deficient five-leaf metric."""
from importlib.util import module_from_spec,spec_from_file_location
from math import prod
from pathlib import Path
import json
import sys

sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
def load(name):
    spec=spec_from_file_location(name,here/(name+'.py'))
    m=module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

edge=load('depth-profile-edge')
interp=load('dyadic-profile-dilations')
s=edge.s
order=s.supplement.noncrossing(tuple(range(8)))


def numerators(t):
    counts=(1,1,1,1,2,2)
    frames=(((1,0),(0,1)),((1,0),(0,t**3)),((1,1),(0,t**3)),
            ((0,1),(t**4,0)),((t,1),(t**4,0)),((t+t*t,1),(t**4,0)))
    fs=[f for f,n in zip(frames,counts) for _ in range(n)]
    coeff=(0,t**3-t,-t**3,0,0,-1,t-1,-t*(t-1),0,t-2*t*t,
           -t**3-2*t*t+t,-t*t,0,t**3)
    rows=[]
    for word in range(256):
        vectors=[f[(word>>i)&1] for i,f in enumerate(fs)]
        rows.append(sum(c*prod(s.products.bracket(vectors[i],vectors[j]) for i,j in m)
                        for c,m in zip(coeff,order)))
    return rows


def main():
    # Each determinant has degree at most eight. Four factors and one
    # coefficient of degree at most three give a bound of 35.
    polynomials=[interp.interpolate(seq) for seq in zip(*(numerators(t) for t in range(36)))]
    if any(any(f[:8]) for f in polynomials):
        raise ValueError('nonintegral polynomial octet')
    row=tuple(f[8]%2 for f in polynomials)
    paths=('','','','000','100','2000','2100','2100','2110','2110')
    fs=tuple(s.frame(p) for p in paths)
    short,_=edge.columns(paths)
    extra=[]
    for h in (0,1):
        big=(h,3,4,5,6,7,8,9)
        rem=tuple(j for j in range(10) if j not in big)
        pair,=s.local_words(tuple(fs[j] for j in rem))
        extra.append(edge.bits([(big,row),(rem,pair)]))
    rank=edge.rank(short+extra)
    if rank!=42:
        raise ValueError('symbolic lifts do not complete the minor')
    print(json.dumps(dict(short_rank=len(short),full_rank=rank,reduced_ones=[i for i,x in enumerate(row) if x],
                          degree_bound=35,divisor_power=8),sort_keys=True))


if __name__=='__main__':
    main()
