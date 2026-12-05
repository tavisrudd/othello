"""Complete the five-support, four-leaf tests on actual dyadic lattice representatives."""
import argparse
from collections import Counter
from importlib.util import spec_from_file_location, module_from_spec
from itertools import product
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent


def load(name):
    spec = spec_from_file_location(name, here/(name+'.py'))
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


geometry = load('depth-profile-support')
search = load('dyadic-profile-search')


def representatives(case):
    edges, lengths = case['edges'], case['lengths']
    ds,_ = geometry.metric(edges,lengths,list(range(1+max(max(e) for e in edges))))
    def side(leaf):
        return 4 if leaf<2 else 5
    omit = min(range(4),key=lambda i:(ds[i][side(i)],i))
    fork = side(omit)
    retained = omit ^ 1
    base = 9 - fork
    first,second = (i for i in range(4) if side(i)==base)
    limb = ds[omit][fork]
    for suffix in product('01',repeat=limb-1):
        leaves={first:'0'*ds[base][first],second:'1'+'0'*(ds[base][second]-1),
                retained:'2'+'0'*(ds[base][retained]-1),
                omit:'2'+'0'*(ds[base][fork]-1)+'1'+''.join(suffix)}
        paths=[]
        for j in case['support']:
            descendant=next(i for i in leaves if ds[base][j]+ds[j][i]==ds[base][i])
            paths.append(leaves[descendant][:ds[base][j]])
        yield paths


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    summary,records = geometry.enumerate_geometry(5)
    cases=[]
    for rec in records:
        for types in representatives(rec):
            counts=rec['multiplicities']
            paths=tuple(t for t,n in zip(types,counts) for _ in range(n))
            mask=root=0
            for item in rec['profiles']:
                bit=1<<'ABCDE'.index(item['name'])
                mask |= bit
                if not types[item['hub_support_index']]:
                    root |= bit
            c=search.case_from_vertices(counts,root,paths)
            c.update(any_mask=mask,topology=rec['topology'],lengths=rec['lengths'],
                     marked_paths=types)
            cases.append(c)
    data=dict(schema=1,cases=cases)
    search.write_or_check(here/'depth-profile-five.json.xz',data,args.check)
    counts=Counter(c['stage_ranks'][-1] for c in cases)
    print(json.dumps(dict(geometries=summary['geometry_count'],layouts=summary['checked_blocks'],
          structural_residual=len(records),actual_representatives=len(cases),
          short_ranks=dict(sorted(counts.items()))),sort_keys=True))


if __name__=='__main__':
    main()
