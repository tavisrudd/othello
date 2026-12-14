"""Compile a cyclic five-space cover to Ergodis. The certificate is just seven lines."""
from itertools import product, combinations
from pathlib import Path
import re, subprocess, os, sys
def norm(x):
    y=''.join(str(i%3) for i in x)
    return min(y, y.translate(str.maketrans('12','21')))
def line(a,b):
    return tuple(sorted((a,b,*(norm(int(x)+s*int(y) for x,y in zip(a,b)) for s in (1,-1)))))
def orbit(x):
    return min(norm(map(int,x[i:]+x[:i])) for i in range(5))
def compile_options():
    points=sorted({norm(x) for x in product(range(3),repeat=5)}-{'00000'})
    assert len(points)==121
    first=line('11111','00001')
    free=sorted(set(map(orbit,points))-set(map(orbit,first)))
    assert len(free)==21
    options={}
    for a in free:
        lines=sorted({line(a,b) for b in points if a!=b})
        for l,r in combinations(lines,2):
            support=set(map(orbit,l+r))
            if len(support)==7 and support.issubset(free):
                options.setdefault(tuple(sorted(support)),(l,r))
    return first,free,options
def solve():
    first,free,opts=compile_options()
    exe=os.environ.get('ERGODIS',str(Path.home()/'src/ergodis-public/target/release/ergodis'))
    for key in sorted(opts):
        remaining=sorted(set(free)-set(key))
        rows=[p for p in sorted(opts) if set(p).isdisjoint(key)]
        if not rows or not all(any(v in row for row in rows) for v in remaining):
            continue
        clauses=['(set-logic QF_UFLIA)']
        for i in range(len(rows)):
            clauses.append(f'(declare-const x{i} Bool)')
        for v in remaining:
            names=[f'x{i}' for i,r in enumerate(rows) if v in r]
            clauses.append('(assert (or '+' '.join(names)+'))')
            clauses.extend(f'(assert (or (not {a}) (not {b})))' for a,b in combinations(names,2))
        script='\n'.join(clauses+['(check-sat)'])+'\n'
        def run(s):
            return subprocess.run([exe,'smt','--timeout','10'],input=s,text=True,
                                  capture_output=True,check=True).stdout
        status=run(script).strip()
        if status=='unsat':
            continue
        assert status=='sat',status[:80]
        model=run(script+'(get-model)\n')
        found=[rows[int(i)] for i in re.findall(r'define-fun x(\d+) \(\) Bool true',model)]
        assert len(found)==2
        lines=[first]+[l for p in sorted([key]+found) for l in opts[p]]
        return ''.join(' '.join(l)+'\n' for l in lines)
    raise RuntimeError('No certificate in the bounded prefix')
if __name__=='__main__':
    result=solve()
    target=Path(__file__).with_name('pencil.txt')
    if sys.argv[1:]==['--write']:
        target.write_text(result)
    elif not sys.argv[1:]:
        assert target.read_text()==result
    else:
        raise SystemExit('usage: pencil.py [--write]')
