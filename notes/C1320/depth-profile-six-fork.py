#!/usr/bin/env python3
"""All shortest-limb strata and first canonical A short-product defect on the five-leaf fork chain."""
from importlib.util import module_from_spec,spec_from_file_location
import itertools
import json
from pathlib import Path
import sys

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent


def load(name):
    spec=spec_from_file_location(name,HERE/(name+'.py'))
    module=module_from_spec(spec); spec.loader.exec_module(module)
    return module


geometry=load('depth-profile-support')


def contact(a,b):
    return next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b)))


def optima(paths,counts):
    ds=[[len(a)+len(b)-2*contact(a,b) for b in paths] for a in paths]
    best=-1; optimum=[]
    for red in geometry.comps(4,6,upper=4):
        if any(r>n for r,n in zip(red,counts)):
            continue
        blue=tuple(n-r for n,r in zip(counts,red))
        score=sum(ds[i][j]*(red[i]*red[j]+blue[i]*blue[j])
                  for i in range(6) for j in range(i+1,6))
        if score>best:
            best=score; optimum=[(red,blue)]
        elif score==best:
            optimum.append((red,blue))
    # Any minimizing free set with an imported spare-hub lift settles the
    # block, regardless of the secondary demand tie-break.
    if any(geometry.spare(red,counts,ds) for red,blue in optimum):
        return None
    def direction(h,j):
        a,b=paths[h],paths[j]
        if b.startswith(a):
            return b[len(a)]
        return 'back'
    def demand(pair):
        red,blue=pair
        values=[]
        for h,k in enumerate(blue):
            if k:
                values.append(k+len({direction(h,j) for j,b in enumerate(blue) if b and j!=h}))
        return tuple(values.count(i) for i in (6,5,4))
    lex=min(map(demand,optimum))
    candidates=[pair for pair in optimum if demand(pair)==lex and pair[0][0]==2]
    if not candidates:
        return None
    pair=next((pair for pair in candidates if pair[0][1:3]==(0,0)),None)
    if pair is None:
        return None
    return dict(score=best,demand_vector=lex,red=pair[0],blue=pair[1],distances=ds)


def cells(thresholds):
    boundaries=sorted({0}|{x for x in thresholds if x>0})
    values=set(boundaries[1:])
    for a,b in zip(boundaries,boundaries[1:]):
        if b>a+1:
            values.add(a+1)
    values.add(boundaries[-1]+1)
    return sorted(values)


def shortest(v):
    return sum(1<<i for i,x in enumerate(v) if x==min(v))


def signatures():
    records={}; weak_orders=raw=0
    for ranks in itertools.product(range(1,6),repeat=5):
        if set(ranks)!=set(range(1,max(ranks)+1)):
            continue
        weak_orders+=1
        a,b,c,d,e=(4*x for x in ranks)
        m=min(c,d,e); n=min(a,b,c)
        for x in cells([m-a,m-b,m]):
            for y in cells([n-d,n-e]):
                raw+=1
                sig=tuple(map(shortest,[(a,b,d,e),(x+b,c,d,e),
                      (x+a,c,d,e),(a,b,c,y+e),(a,b,c,y+d),(x,c,d,e)]))
                values=(a,b,c,d,e,x,y)
                records.setdefault(sig,values)
    assert weak_orders==541
    return records,dict(weak_orders=weak_orders,raw_cells=raw,signatures=len(records))


def paths(values):
    a,b,c,d,e,x,y=values
    M='2'+'0'*(x-1)
    Q=M+'1'+'0'*(y-1)
    return ('','0'*a,'1'+'0'*(b-1),M+'0'*c,Q+'0'*d,Q+'1'+'0'*(e-1))


def signature(values):
    a,b,c,d,e,x,y=values
    return tuple(map(shortest,[(a,b,d,e),(x+b,c,d,e),(x+a,c,d,e),
                              (a,b,c,y+e),(a,b,c,y+d),(x,c,d,e)]))


def minimum_search(limit, rank_table, heavy):
    checked=deficient=canonical_checks=0
    for diameter in range(3,limit+1):
        winners=[]
        for x in range(1,diameter-2):
            for y in range(1,diameter-x-1):
                for a in range(1,diameter-x-y):
                    for b in range(1,min(diameter-a,diameter-x-y-1)+1):
                        for c in range(1,min(diameter-a-x,diameter-b-x,diameter-y-1)+1):
                            bound=min(diameter-a-x-y,diameter-b-x-y,diameter-c-y)
                            for d in range(1,bound+1):
                                for e in range(1,min(bound,diameter-d)+1):
                                    values=(a,b,c,d,e,x,y)
                                    # Domains are nested; process only the exact
                                    # current diameter to avoid duplicate work.
                                    actual=max(a+b,a+x+c,b+x+c,a+x+y+d,a+x+y+e,
                                      b+x+y+d,b+x+y+e,c+y+d,c+y+e,d+e)
                                    if actual!=diameter:
                                        continue
                                    checked+=1
                                    sig=signature(values)
                                    for counts_suffix,rank in zip(heavy,rank_table[sig]):
                                        if rank==42:
                                            continue
                                        deficient+=1; canonical_checks+=1
                                        counts=(3,1,1)+counts_suffix
                                        marked=paths(values)
                                        canonical=optima(marked,counts)
                                        if canonical is not None:
                                            winners.append(dict(metrics=values,paths=marked,
                                                counts=counts,rank=rank,canonical=canonical))
        if winners:
            winners.sort(key=lambda w:(w['metrics'],w['counts']))
            return dict(domain='all seven positive integer lengths with actual five-leaf diameter at most stated bound; six fixed heavy assignments',
                proved_minimum_diameter=diameter,metric_records=checked,
                deficient_layouts=deficient,canonical_tests=canonical_checks,
                canonical_winners_at_minimum=len(winners),witness=winners[0],
                trust='rank classification uses shortest-set lemma and complete representative table; canonical geometry checked directly')
    return dict(no_witness_through_diameter=limit,metric_records=checked,
                deficient_layouts=deficient,canonical_tests=canonical_checks)


def main():
    records,result=signatures()
    search=load('dyadic-profile-search')
    heavy=sorted(set(itertools.permutations((3,1,1))) | set(itertools.permutations((2,2,1))))
    rank_table={}
    hist={}
    canonical=0
    for sig,values in sorted(records.items()):
        rank_table[sig]=[]
        marked=paths(values)
        for multiplicity in heavy:
            counts=(3,1,1)+multiplicity
            frames=tuple(search.frame(p) for p,n in zip(marked,counts) for _ in range(n))
            _,_,stages=search.minor(frames)
            rank=stages[-1]
            rank_table[sig].append(rank)
            hist[rank]=hist.get(rank,0)+1
            if rank<42 and optima(marked,counts) is not None:
                canonical+=1
    result.update(rank_counts=hist,heavy_assignments=heavy,representatives=6*len(records),
                  canonical_deficient_representatives=canonical,
                  rank_table=[dict(signature=sig,ranks=r) for sig,r in sorted(rank_table.items())],
                  minimum_search=minimum_search(7,rank_table,heavy))
    witness=result['minimum_search']['witness']
    frames=tuple(search.frame(p) for p,n in zip(witness['paths'],witness['counts']) for _ in range(n))
    witness['frames']=frames
    witness['direct_stage_ranks']=search.minor(frames)[2]
    if witness['direct_stage_ranks'][-1]!=witness['rank']:
        raise ValueError('minimum witness rank mismatch')
    print(json.dumps(result,sort_keys=True,separators=(',',':')))


if __name__=='__main__':
    main()
