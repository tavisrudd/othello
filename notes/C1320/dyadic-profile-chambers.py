"""Exact pair/quartet minors for every labelled radius-two survivor in two open cones."""
from collections import Counter
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations_with_replacement
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
spec = spec_from_file_location('search', here/'dyadic-profile-search.py')
search = module_from_spec(spec)
spec.loader.exec_module(search)


def at_lengths(path,h,l):
    if not path:
        return ''
    return path[0]+'0'*(h-1)+(path[1]+'0'*(l-1) if len(path)==2 else '')


def main():
    exact = json.loads((here/'dyadic-profile-cones.json').read_text())
    configs = set()
    for hub,arms in search.domains.scan():
        c = (hub,)+tuple(a for a,_,_ in arms)+tuple(n for _,b,c in arms for n in (b,c))
        configs.update(search.ball_orbit(c))
    output = {}
    for sign,h,l in (('<',1,2),('>',2,1)):
        types = [search.frame(at_lengths(p,h,l)) for p in search.PATHS]
        for n in (2,4):
            table = b''.join(bytes(row) for b in combinations_with_replacement(types,n)
                             for row in search.local_words(b))
            if hashlib.sha256(table).hexdigest()!=exact['tables'][f'{n}/{sign}']['sha256']:
                raise ValueError('symbolic cone table mismatch')
        hist = Counter()
        residual = []
        digest = hashlib.sha256()
        for counts in sorted(configs):
            frames = tuple(f for f,n in zip(types,counts) for _ in range(n))
            cols,piv,stages = search.minor(frames)
            hist[stages[-1]] += 1
            if len(piv)<42:
                residual.append(counts)
            digest.update(json.dumps([counts,cols,piv],separators=(',',':')).encode()+b'\n')
        output[sign] = dict(configurations=len(configs), ranks=dict(sorted(hist.items())),
                            residual=residual, witness_stream_sha256=digest.hexdigest())
    print(json.dumps(output,sort_keys=True))


if __name__=='__main__':
    main()
