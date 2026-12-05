"""All-depth pair/quartet reduction on five-support dyadic four-leaf trees."""
import argparse
from collections import Counter
from itertools import product
from importlib.util import spec_from_file_location,module_from_spec
import json
from pathlib import Path
import sys

sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
spec=spec_from_file_location('five',here/'depth-profile-five.py')
five=module_from_spec(spec)
spec.loader.exec_module(five)
search=five.search
geometry=five.geometry


def minimum_mask(lengths):
    return sum(1<<i for i,x in enumerate(lengths) if x==min(lengths))


def models(topology):
    reps={}
    for limbs in product(range(1,6),repeat=4):
        full=minimum_mask(limbs)
        positions=range(1,limbs[0]) if topology=='pendant' else [0]
        for s in positions:
            short=minimum_mask((s,*limbs[1:])) if topology=='pendant' else 0
            key=(full,short)
            if key not in reps or (sum(limbs),limbs,s)<reps[key]:
                reps[key]=(sum(limbs),limbs,s)
    return reps


def frames(limbs,s,topology):
    # Split 01|23. Pick the representative with unit parameter t/2^bridge=1.
    bridge=2 if topology=='bridge' else 1
    t=1<<bridge
    rays=((1,0),(0,1),(1,1),(1,1+t))
    def scaled(v,depth):
        return tuple(a<<depth for a in v)
    leaves=tuple((v,scaled(rays[i^1],limbs[i])) for i,v in enumerate(rays))
    if topology=='pendant':
        inside=(rays[0],scaled(rays[1],s))
    elif topology=='bridge':
        inside=(rays[2],(0,2))
    else:
        inside=(rays[0],rays[1])
    return (*leaves,inside)


def counts_orbit(counts,topology,mask,short):
    perms=[(0,1,2,3)]
    if topology!='pendant':
        perms.append((1,0,2,3))
    perms += [tuple((3 if i==2 else 2 if i==3 else i) for i in p) for p in perms]
    if topology=='bridge':
        perms += [tuple((i+2)%4 for i in p) for p in perms]
    def swap(bits,p):
        return sum(((bits>>j)&1)<<i for i,j in enumerate(p))
    return {(tuple(counts[j] for j in p)+(counts[4],),swap(mask,p),swap(short,p)) for p in perms}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    cases=[]
    residual=[]
    totals={}
    for topology in geometry.TOPOLOGIES:
        regions=models(topology)
        seen=set()
        stat=Counter()
        allocations=list(geometry.comps(10,5,lower=1,upper=4))
        if topology=='trivalent':
            allocations.extend((*c,0) for c in geometry.comps(10,4,lower=1,upper=4))
        for counts in allocations:
            for (mask,short),(_,limbs,s) in regions.items():
                key=(counts,mask,short)
                if key in seen:
                    continue
                orbit=counts_orbit(counts,topology,mask,short)
                seen.update(orbit)
                basis_types=frames(limbs,s,topology)
                basis=tuple(f for f,n in zip(basis_types,counts) for _ in range(n))
                cols,piv,stages=search.minor(basis)
                full=len(piv)==42
                stat[len(piv)]+=len(orbit)
                info=dict(topology=topology,counts=counts,shortest=mask,truncated_shortest=short,
                          limbs=limbs,position=s,orbit=len(orbit),short_rank=len(piv))
                if full:
                    cases.append(dict(info,p=2,frames=basis,witness=cols,pivots=piv))
                else:
                    residual.append(info)
        if sum(stat.values())!=len(allocations)*len(regions):
            raise ValueError('incomplete region coverage')
        totals[topology]=dict(regions=len(regions),allocations=len(allocations),labelled_ranks=dict(sorted(stat.items())))
    search.write_or_check(here/'depth-profile-quartets.json.xz',dict(schema=1,cases=cases),args.check)
    print(json.dumps(dict(totals=totals,certified_orbits=len(cases),residual_orbits=len(residual),
                          residual=residual),sort_keys=True,separators=(',',':')))


if __name__=='__main__':
    main()
