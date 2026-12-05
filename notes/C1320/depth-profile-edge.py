"""Track one actual slot at a time across a loss of pair/quartet generation."""
from importlib.util import spec_from_file_location,module_from_spec
import json
from pathlib import Path
import sys

sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
def load(n):
    spec=spec_from_file_location(n,here/(n+'.py'))
    m=module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

s=load('dyadic-profile-search')
v=load('crowded-ten-verify')
core=s.products


def bits(local):
    result=core.WORD_ONES
    for slots,values in local:
        result &= core.embed(tuple(slots),tuple(values))[0]
    return result


def rank(vectors):
    echelon={}
    for x in vectors:
        core.insert((x,0),echelon,2)
    return len(echelon)


def columns(paths):
    frames=tuple(s.frame(p) for p in paths)
    c=s.case_from_vertices((),0,paths)
    short=[bits([v.factor_values(tuple(f),frames,2) for f in prod]) for prod in c['witness']]
    larger=[bits(v.supplemental_factors(x,frames,2)) for x in c.get('extra',[])]
    if rank(short+larger)!=42 or rank(short)!=len(short):
        raise ValueError('invalid odd minor')
    return short,larger


def main():
    counts=(0,0,1,3,0,2,1,1,1,1)
    original=tuple(p for p,n in zip(s.PATHS,counts) for _ in range(n))
    paths=list(original)
    short,more=columns(paths)
    records=[]
    for i,path in enumerate(original):
        if len(path)!=2:
            continue
        mask=core.BIT_PLANES[i]
        before=len(short)
        k=42-rank(x & ~mask for x in short+more)
        paths[i]+='0'
        short,more=columns(paths)
        gained=rank(x & mask for x in short)
        if rank(x & mask for x in short+more)!=k:
            raise ValueError('edge quotient dimensions disagree')
        records.append(dict(slot=i,parent_directions=before,child_directions=len(short),
                            elementary_rank=k,short_relative_rank=gained,
                            full_relative_rank=k,proper_rank=rank(short+more)))
    print(json.dumps(dict(original=original,final=paths,steps=records),sort_keys=True))


if __name__=='__main__':
    main()
