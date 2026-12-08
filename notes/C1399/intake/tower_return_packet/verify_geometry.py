#!/usr/bin/env python3
"""Optional exact Jacobian-ideal checks; does NOT evaluate Abel--Jacobi classes."""
import json
from pathlib import Path
from itertools import product
from sympy import symbols, groebner, diff, expand

OUT=Path(__file__).resolve().parent/'results'
labels=(5,0,1,4,2,3) # 5 denotes infinity

def mobius(a,b,c,d,x):
    if x==5: return 5 if c==0 else a*pow(c,-1,5)%5
    den=(c*x+d)%5
    return 5 if den==0 else (a*x+b)*pow(den,-1,5)%5

G={tuple(labels.index(mobius(a,b,c,d,x)) for x in labels)
   for a,b,c,d in product(range(5),repeat=4) if (a*d-b*c)%5 in (1,4)}
assert len(G)==60
O={tuple(sorted(g[i] for i in (0,1,2))) for g in G}
assert len(O)==10
x=symbols('x0:5');s=symbols('s');xx=(*x,-sum(x))
p3=expand(sum(v**3 for v in xx));g3=expand(sum(xx[i]*xx[j]*xx[k] for i,j,k in O))

def test(p,t):
    roots=[a for a in range(p) if a*a%p==t]
    ans=[]
    for a in roots or [None]:
        if a is not None:
            f=expand((a-1)*p3+6*g3);gens=[diff(f,v) for v in x];vs=x
        else:
            f=expand((s-1)*p3+6*g3);gens=[diff(f,v) for v in x]+[s*s-t];vs=(*x,s)
        B=groebner(gens,*vs,modulus=p,order='grevlex')
        assert B.is_zero_dimensional, (p,t,a)
        ans.append({'p':p,'t':t,'marking':a,'nonsplit':a is None,'basis_size':len(B.polys),'smooth':True})
        print('PASS Jacobian ideal zero-dimensional',ans[-1],flush=True)
    return ans

if __name__=='__main__':
    report=[]
    for p,t in ((23,9),(71,60),(653,468),(653,642),(43,8)):
        report.extend(test(p,t))
    (OUT/'geometry.json').write_text(json.dumps({'triple_orbit':sorted(O),'checks':report},indent=2)+'\n')
    print('PASS smoothness only; no Fano fixed-line evaluation or incidence-open certificate')
