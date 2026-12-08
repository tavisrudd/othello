#!/usr/bin/env python3
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
import json
from verify_mw import Q,hom,count
import sympy as s
h=s.symbols('h');A=h*h+27;F=s.Poly.from_list(list(Q),h).as_expr()
assert s.resultant(A,F,h)==2**16*3**21*31**2
assert s.cancel(h**6*F.subs(h,27/h)-27**3*F)==0
D=[prod(p for p,b in zip([2,3,31],bits) if b) for bits in product([0,1],repeat=3)]
M=256;counts={}
for d in sorted(D):
    ds={d*z*z%M for z in range(M)}
    counts[d]=sum((a*a+27*b*b)%M in ds and hom(Q,a,b)%M in ds for a,b in [(i,1) for i in range(M)]+[(1,i) for i in range(0,M,2)])
assert all((v==96 if d%2 else v==0) for d,v in counts.items())
assert [count(p) for p in [7,11]]==[7,10]
print('PASS local twist descent mod 256:',counts)
print('PASS elliptic torsion bound gcd(7,10)=1')
Path(__file__).with_name('results').joinpath('twists.json').write_text(json.dumps(counts,indent=2)+'\n')
