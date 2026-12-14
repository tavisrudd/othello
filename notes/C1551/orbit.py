"""Compile a projective orbit partition to checked native Ergodis SAT."""
from itertools import product,combinations
from pathlib import Path
import subprocess,sys,re,os
def step(v):
    # Ternary cubic X^3 = X+1.
    a,b,c,d,e,f,t=v
    return (c,(a+c)%3,b,f,(d+f)%3,e,t)
def norm(x):
    return x if next(a for a in reversed(x) if a)==1 else tuple((-a)%3 for a in x)
def mul(x):
    for _ in range(13):
        yield x
        x=norm(step(x))
def line(x,y):
    return tuple(sorted([x,y]+[norm(tuple((a+k*b)%3 for a,b in zip(x,y))) for k in (1,2)]))
pts=sorted({norm(p) for p in product(range(3),repeat=7) if any(p)})
rep={p:min(mul(p)) for p in pts}
fixed=(0,0,0,0,0,0,1)
pool=sorted(set(rep.values())-{fixed})
assert len(pool)==84
pencils={}
for x in pool:
    lines=sorted({line(x,y) for y in pts if x!=y})
    pencils[x]=[(l,frozenset(rep[v] for v in l)) for l in lines
                if len(set(rep[v] for v in l))==4 and fixed not in l]
def options(free,mixed):
    for x in pool:
        if x not in free or bool(x[-1])==mixed:continue
        lines=[(l,s) for l,s in pencils[x] if s<=free]
        for (l,s),(r,t) in combinations(lines,2):
            if mixed and (any(v[-1] for v in l)==any(v[-1] for v in r)):continue
            key=s|t
            if len(key)==7:yield key,(l,r)
def solve():
    free=frozenset(pool)
    base=[]
    for i in range(8):
        key,pair=next(options(free,i<2))
        base.append(pair)
        free=free-key
    rows=dict(options(free,False))
    keys=sorted(rows,key=sorted)
    clauses=['(set-logic QF_UFLIA)']
    def var(name):
        clauses.append(f'(declare-const {name} Bool)')
        return name
    names=[var(f'x{i}') for i in range(len(keys))]
    for j,v in enumerate(sorted(free)):
        hits=[names[i] for i,r in enumerate(keys) if v in r]
        assert hits
        clauses.append('(assert (or '+' '.join(hits)+'))')
        prev=hits[0]
        for i,x in enumerate(hits[1:]):
            clauses.append(f'(assert (or (not {prev}) (not {x})))')
            if i+2<len(hits):
                z=var(f'y{j}_{i}')
                clauses.append(f'(assert (or (not {prev}) {z}))')
                clauses.append(f'(assert (or (not {x}) {z}))')
                prev=z
    script='\n'.join(clauses+['(check-sat)','(get-model)'])+'\n'
    exe=os.environ.get('ERGODIS',str(Path.home()/'src/ergodis-public/target/release/ergodis'))
    res=subprocess.run([exe,'smt','--timeout','35'],input=script,text=True,capture_output=True)
    assert res.returncode==0 and res.stdout.startswith('sat'),res.stderr[:100]
    idx=[int(i) for i in re.findall(r'define-fun x(\d+) \(\) Bool true',res.stdout)]
    assert len(idx)==4
    base.extend(rows[keys[i]] for i in sorted(idx))
    return ''.join(' '.join(''.join(map(str,v)) for v in l)+'\n' for p in base for l in p)
if __name__=='__main__':
    result=solve()
    target=Path(__file__).with_name('orbit.txt')
    if sys.argv[1:]==['--write']:
        target.write_text(result)
    elif not sys.argv[1:]:
        assert target.read_text()==result
    else:
        raise SystemExit('usage: orbit.py [--write]')
