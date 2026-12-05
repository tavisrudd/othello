"""Shortest-limb strata on every four-leaf hull with six distinct marked sites."""
from collections import Counter
from functools import cache
from importlib.util import module_from_spec,spec_from_file_location
from itertools import combinations,product
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
spec=spec_from_file_location('four',here/'depth-profile-quartets.py')
four=module_from_spec(spec)
spec.loader.exec_module(four)
TOPOLOGIES=('PQ','PB','P0','P2','BB','B0','00','01','02')


@cache
def data(tag):
    limbs=[[j] for j in range(4)]
    for j,t in enumerate(tag,4):
        if t.isdigit():
            limbs[int(t)].insert(0,j)
    # For two interior marks on one limb the order towards the leaf is 5,4,leaf.
    quads=list(product(*limbs))
    positions=sorted(j for spoke in limbs for j in spoke)
    options={}
    for values in product(range(1,len(positions)+1),repeat=len(positions)):
        lens=dict(zip(positions,values))
        if any(any(lens[i]>=lens[j] for i,j in zip(spoke,spoke[1:])) for spoke in limbs):
            continue
        signature=tuple(four.minimum_mask([lens[i] for i in quartet]) for quartet in quads)
        options.setdefault(signature,lens)
    return quads,options


def frames(tag,lens):
    bridge=1+tag.count('B')
    t=1<<bridge
    rays=((1,0),(0,1),(1,1),(1,1+t))
    def twig(i,depth):
        return rays[i],tuple(a<<depth for a in rays[i^1])
    out=[twig(j,lens[j]) for j in range(4)]
    offset=0
    for j,k in enumerate(tag,4):
        if k=='P':
            f=rays[:2]
        elif k=='Q':
            f=rays[2:]
        elif k=='B':
            offset+=1
            f=(rays[2],(0,1<<offset))
        else:
            f=twig(int(k),lens[j])
        out.append(f)
    return tuple(out)


def input_text():
    records=[]
    meta=[]
    for tag in TOPOLOGIES:
        quads,options=data(tag)
        base=frames(tag,next(iter(options.values())))
        pairs=[]
        for i in range(6):
            for j in range(i,6):
                row,=four.search.local_words((base[i],base[j]))
                pairs.append(sum(x<<k for k,x in enumerate(row)))
        counts=list(four.geometry.comps(10,6,lower=1,upper=4))
        records.append(' '.join(map(str,[len(options),len(counts),len(quads),*pairs])))
        for ordered in quads:
            records.append(' '.join(map(str,ordered)))
        for signature in options:
            records.append(' '.join(map(str,signature)))
        records.extend(' '.join(map(str,c)) for c in counts)
        meta.append((tag,quads,list(options),counts))
    return str(len(TOPOLOGIES))+'\n'+'\n'.join(records)+'\n',meta


def main():
    if '--sizes' in sys.argv:
        print({tag:len(data(tag)[1]) for tag in TOPOLOGIES})
        return
    source,meta=input_text()
    if '--independent' in sys.argv:
        ranks=hashlib.sha256()
        minors=hashlib.sha256()
        total=0
        for tag,_,sigs,counts in meta:
            for sig in sigs:
                basis=frames(tag,data(tag)[1][sig])
                for c in counts:
                    slots=tuple(f for f,n in zip(basis,c) for _ in range(n))
                    cols,piv,stages=four.search.minor(slots)
                    ranks.update(bytes([len(piv)]))
                    minors.update(json.dumps([tag,sig,c,cols,piv],separators=(',',':')).encode()+b'\n')
                    total+=1
        expected=json.loads((here/'depth-profile-four-hull.json').read_text())
        if total!=expected['layouts'] or ranks.hexdigest()!=expected['binary_ranks_sha256']:
            raise ValueError('abstract and integral-frame rank streams disagree')
        print(json.dumps(dict(layouts=total,rank_stream_sha256=ranks.hexdigest(),
                              integral_minors_sha256=minors.hexdigest()),sort_keys=True))
        return
    with tempfile.TemporaryDirectory(prefix='c1320-shortest-') as tmp:
        exe=Path(tmp)/'rank'
        subprocess.run(['c++','-O3','-std=c++17',str(here/'depth-profile-rank.cpp'),'-o',str(exe)],check=True)
        run=subprocess.run([str(exe)],input=source.encode(),capture_output=True,check=True)
    cursor=0
    hist={}
    residual=[]
    for tag,quads,sigs,counts in meta:
        local=Counter()
        for ns,sig in enumerate(sigs):
            for nc,c in enumerate(counts):
                rank=run.stdout[cursor]
                cursor+=1
                local[rank]+=1
                if rank!=42:
                    residual.append([tag,c,sig,rank])
        hist[tag]=dict(local)
    if cursor!=len(run.stdout):
        raise ValueError('rank record count mismatch')
    print(json.dumps(dict(totals=hist,layouts=cursor,residual=residual,
                          binary_ranks_sha256=hashlib.sha256(run.stdout).hexdigest()),sort_keys=True,separators=(',',':')))


if __name__=='__main__':
    main()
