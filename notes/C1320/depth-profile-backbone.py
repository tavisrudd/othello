"""Retract three singleton rays and verify all realizations of the small doubled backbone."""
import argparse
from collections import Counter
from importlib.util import module_from_spec,spec_from_file_location
from itertools import product
import json
from pathlib import Path
import sys

sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
spec=spec_from_file_location('edge',here/'depth-profile-edge.py')
edge=module_from_spec(spec)
spec.loader.exec_module(edge)
s=edge.s


def embeddings(a,b,c,d,e,x,y):
    # Root the normalized tripod at M; retain the a,c,d rays.
    A='0'*(x+a)
    C='2'+'0'*(c-1)
    D='1'+'0'*(y+d-1)
    P='0'*x
    Q='1'+'0'*(y-1)
    for bl in product('01',repeat=b-1):
        for er in product('01',repeat=e-1):
            yield P,A,P+'1'+''.join(bl),C,D,Q+'1'+''.join(er)


def dual(case):
    frames=tuple(tuple(tuple(v) for v in f) for f in case['frames'])
    prod=[[edge.v.factor_values(tuple(f),frames,2) for f in g] for g in case['witness']]
    prod.extend(edge.v.supplemental_factors(e,frames,2) for e in case['extra'])
    piv=case['pivots']+case['extra_pivots']
    basis={}
    for i,factors in enumerate(prod):
        value=edge.bits(factors)
        word=sum(((value>>pos)&1)<<j for j,pos in enumerate(piv))
        coeff=1<<i
        while word:
            j=(word&-word).bit_length()-1
            if j not in basis:
                basis[j]=(word,coeff)
                break
            w,k=basis[j]
            word^=w
            coeff^=k
        if not word:
            raise ValueError('dependent full basis')
    # For each quotient coordinate, solve linear equations backwards.
    functionals=[]
    for target in range(len(case['witness']),len(prod)):
        ans=0
        for j in reversed(sorted(basis)):
            w,k=basis[j]
            bit=((k>>target)&1)^((w&ans).bit_count()%2)
            ans|=bit<<j
        words=[p for q,p in enumerate(piv) if (ans>>q)&1]
        tests=[sum((edge.bits(f)>>pos)&1 for pos in words)%2 for f in prod]
        if tests!=[int(i==target) for i in range(len(prod))]:
            raise ValueError('dual word check failed')
        functionals.append(words)
    return functionals


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    cases=[]
    ranks=Counter()
    metrics=0
    least=[]
    example=None
    for x,y,d,e in product(range(1,4),repeat=4):
        R=x+y+max(d,e)
        if R>4:
            continue
        for a,b,c in product(range(1,R+1),range(1,R+1),range(1,R-x+1)):
            values=(a,b,c,d,e,x,y)
            metrics+=1
            for marked in embeddings(*values):
                counts=(3,1,1,1,2,2)
                slots=tuple(p for p,n in zip(marked,counts) for _ in range(n))
                case=s.case_from_vertices(counts,0,slots)
                case.pop('vertices')
                case.pop('profile_mask')
                case.update(lengths=values,marked_paths=marked)
                ranks[len(case['pivots'])]+=1
                if values==(3,3,3,2,2,1,1):
                    least.append([len(case['pivots']),len(case.get('extra_pivots',[]))])
                    if example is None:
                        example=dict(marked_paths=marked,lengths=values,functionals=dual(case),
                                     extra=case.get('extra',[]))
                cases.append(case)
    s.write_or_check(here/'depth-profile-backbone.json.xz',dict(schema=1,cases=cases),args.check)
    print(json.dumps(dict(metrics=metrics,representatives=len(cases),short_ranks=dict(ranks),
                          minimum_metric_ranks=least,parity_example=example),sort_keys=True))


if __name__=='__main__':
    main()
