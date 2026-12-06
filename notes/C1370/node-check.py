"""Exact K4 chart check; default never starts campaigns/sockets.

Replay: python3 notes/C1370/node-check.py --check
Optional explicitly requested Evolve replay: python3 notes/C1370/node-check.py --evolve
The optional mode uses the established C1320 campaign helper; it starts and stops
a temporary local campaign. It is never called by certificate generation/check.
"""
import argparse
import importlib.util
import itertools
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
BIN=Path.home()/'.cache/ergodis/target/ergodis-private/debug'
LINES=((1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1))
def points(p):
    return [(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def det(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def smt(p,tri):
    # Finite-domain expansion is exact and avoids unsupported modular integer
    # solving (the initial native coordinate/modulus encoding returned unknown).
    pts=points(p)
    q=['(set-logic QF_UFLIA)','(declare-const point Int)',
       f'(assert (and (<= 0 point) (< point {len(pts)})))']
    for i in tri:
        choices=' '.join(f'(= point {j})' for j,v in enumerate(pts) if dot(LINES[i],v)%p==0)
        q += [f'(assert (or {choices}))']
    q+=['(check-sat)']
    r=subprocess.run([str(BIN/'ergodis'),'smt','-i','-'],input='\n'.join(q)+'\n',text=True,capture_output=True,timeout=15)
    assert r.returncode==0,(r.stdout,r.stderr)
    ans=r.stdout.strip(); assert ans in ('sat','unsat'),ans
    return ans
def generate():
    cases=[]; rows=[]
    for p in (2,3,7):
        pts=points(p); pairs=[]; triples=[]
        for pair in itertools.combinations(range(4),2):
            hit=[list(v) for v in pts if all(dot(LINES[i],v)%p==0 for i in pair)]
            if p!=2: assert len(hit)==1
            pairs.append({'lines':list(pair),'points':hit})
        for tri in itertools.combinations(range(4),3):
            hit=[list(v) for v in pts if all(dot(LINES[i],v)%p==0 for i in tri)]
            ans=smt(p,tri)
            assert (ans=='sat')==bool(hit)
            assert bool(hit)==(p==2)
            triples.append({'lines':list(tri),'determinant_Z':det(*(LINES[i] for i in tri)),
                            'points':hit,'native_smt':ans})
            rows.append({'id':len(rows),'weight':1,'expected':not bool(hit),'values':[p]})
        if p!=2: assert len({tuple(a['points'][0]) for a in pairs})==6
        cases.append({'characteristic':p,'projective_point_count':len(pts),'pairs':pairs,'triples':triples})
    seed={'schema':'ergodis-attack-plan-v0','role':'diagnostic','name':'odd-characteristic-disjoint-sign-line-triples',
          'expr':{'op':'lt','left':{'op':'const','value':2},'right':{'op':'field','name':'characteristic'}}}
    header={'schema':'ergodis-campaign-data-v0','presentation':'c1370-t6-four-sign-lines',
            'problem':'projective triple intersection absent','fields':['characteristic'],'rows':len(rows)}
    return {'schema':1,'scope':'Four sign lines over F2,F3,F7; all projective points exhaustively enumerated; native SMT intersects independently expanded per-line incidence sets.',
            'native_encoding':'QF_UFLIA finite-domain projective point selector. Direct coordinate/modulus encoding returned unknown, so no claim of native modular-arithmetic solving is made.',
            'lines_Z':[list(a) for a in LINES],'cases':cases,'evolve':{'header':header,'rows':rows,'seed':seed},
            'uniform_odd_characteristic_proof':'Every 3x3 determinant is +4 or -4, hence invertible in every odd characteristic. All pair intersections distinct since a shared pair node would be a triple point.'}
def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');p.add_argument('--evolve',action='store_true');a=p.parse_args()
    result=generate(); text=json.dumps(result,sort_keys=True,indent=2)+'\n'; path=HERE/'t6/nodes.json'
    if a.check: assert path.read_text()==text
    else: path.write_text(text)
    if a.evolve:
        sys.dont_write_bytecode=True
        spec=importlib.util.spec_from_file_location('c1320_control',HERE.parent/'C1320/crowded-ten-ergodis.py')
        helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)
        e=result['evolve']; evaluations=helper.evolve(BIN,e['header'],e['rows'],e['seed'])
        assert evaluations[0]['result']['evaluation']['weighted_correct']==12
        print(json.dumps(evaluations,sort_keys=True))
    print('12 native SMT labels agree with exhaustive projective enumeration; six distinct odd-characteristic nodes; characteristic-2 control degenerates.')
if __name__=='__main__': main()
