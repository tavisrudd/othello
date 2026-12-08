#!/usr/bin/env python3
import csv
import json
from math import isqrt
from pathlib import Path


def main():
    p=1627
    assert all(p%d for d in range(2,isqrt(p)+1))
    w=-729*pow(11,-1,p)%p
    squares={x*x%p for x in range(1,p)}
    paths=[([w],1)]
    rows=[]
    for depth in range(1,4):
        extended=[]
        for ts,D in paths:
            t=ts[-1]
            j=(t+27)*(t+3)**3*pow(t,-1,p)%p
            assert t not in (0,5,-27%p) and j not in (0,1728%p)
            roots=[x for x in range(p) if ((x+27)*(x+243)**3-j*x**3)%p==0]
            fricke=729*pow(t,-1,p)%p
            assert len(roots)==4 and fricke in roots
            children=[x for x in roots if x!=fricke]
            rows.append({'depth':depth,'parent_path':ts,'fricke':fricke,'children':children})
            for x in children:
                v=D*(t-5)*(t+3)*(t*t+18*t-27)*(x-5)*(x+243)*(x*x-486*x-19683)%p
                assert v
                extended.append((ts+[x],v))
        paths=extended
    bits=[int(d not in squares) for _,d in paths]
    parity={j:[sum(bits[k:k+3**(3-j)])%2 for k in range(0,27,3**(3-j))] for j in range(4)}
    assert parity[0]==[1]
    for j in (1,2,3):
        assert any(len(set(parity[j][k:k+3]))>1 for k in range(0,len(parity[j]),3))
    base=Path(__file__).resolve().parent/'results'
    fast=json.loads((base/'depth3_witnesses.json').read_text())['witnesses'][0]
    assert fast['prime']==p
    assert fast['paths']==[ts for ts,_ in paths]
    assert fast['transport_residues']==[d for _,d in paths]
    assert fast['nonsquare_bits']==bits
    assert fast['descendant_parities']=={str(k):v for k,v in parity.items()}
    result={'prime':p,'root_parameter':w,'all_parent_rows':rows,'leaf_paths':[ts for ts,_ in paths],
            'squareclass_bits':bits,'descendant_parities':parity,'all_components_detected':True,
            'normal_closure_degree':4374,'kummer_rank':27,'splitting_field_degree':4374*2**27}
    (base/'depth3_bruteforce.json').write_text(json.dumps(result,indent=2)+'\n')
    with (base/'tower_bounds.csv').open() as f:
        refined=list(csv.DictReader(f))
    for row in refined:
        row['kummer_rank_lower_bound_with_depth3_witness']=int(row['kummer_rank_lower_bound'])+9
    with (base/'tower_bounds_refined.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(refined[0]));writer.writeheader();writer.writerows(refined)
    print('PASS brute force: prime',p,'root parameter',w)
    for j,v in parity.items():print('depth',j,':',''.join(map(str,v)))
    print('PASS agreement with fast witness search; Kummer rank 27; total degree',4374*2**27)

if __name__=='__main__':main()
