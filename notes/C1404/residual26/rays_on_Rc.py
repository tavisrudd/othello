import json, sympy as sp
from collections import Counter
p=32003
X=sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
loc={str(x):x for x in X}
J=[sp.Poly(sp.sympify(s.replace('^','**'),locals=loc),*X) for s in open('J_32003_clean.txt').read().strip().split(',')]
d=json.load(open('pieces.json'))
res=Counter()
for k,v in d['rays'].items():
    pt=[sp.Rational(c) for c in v]
    on=all(sp.Rational(q.eval(dict(zip(X,pt)))) % p == 0 if True else 0 for q in J) if False else all((lambda r: (r.p*pow(r.q,-1,p))%p==0)(sp.Rational(q.eval(dict(zip(X,pt))))) for q in J)
    res[(d['kd'][int(k)],on)]+=1
print(sorted(res.items()))
