"""Complete the two chamber basepoints using larger integral proper supports."""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
spec = spec_from_file_location('chambers', here/'dyadic-profile-chambers.py')
chambers = module_from_spec(spec)
spec.loader.exec_module(chambers)
search = chambers.search


def main():
    certificate=json.loads((here/'dyadic-profile-chambers.json').read_text())
    cases=[]
    sizes=Counter()
    for sign,h,length in (('<',1,2),('>',2,1)):
        for counts in certificate[sign]['residual']:
            arms=tuple((counts[1+j],*counts[4+2*j:6+2*j]) for j in range(3))
            root,anywhere=search.domains.winning_masks(counts[0],arms,h,length)
            vertices=tuple(chambers.at_lengths(p,h,length) for p,n in zip(search.PATHS,counts) for _ in range(n))
            c=search.case_from_vertices(counts,root,vertices)
            c.update(any_mask=anywhere,layer_lengths=[h,length])
            cases.append(c)
            sizes[(sign,len(c['pivots']),max(len(e['large']) for e in c['extra']))]+=1
    search.write_or_check(here/'dyadic-profile-residual.json.xz',dict(schema=1,cases=cases),'--check' in sys.argv)
    print(json.dumps({'cases':len(cases),'qualifying_at_new_lengths':sum(bool(c['any_mask']) for c in cases),
                      'stages':[[*key,n] for key,n in sorted(sizes.items())]},sort_keys=True))


if __name__=='__main__':
    main()
