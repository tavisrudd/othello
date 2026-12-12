#!/usr/bin/env python3
"""Independent quotient-ring and alternating-series replay of certificate."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import json

c=json.loads((Path(__file__).resolve().parent/'certificate.json').read_text())
def mu(j): return F(comb(2*j,j),4**j)
def poly(m):
    # Shifted monic Chebyshev: P1=h-1/2, P2=(h-1/2)P1-1/8;
    # subsequent recurrence has coefficient 1/16.
    prev,cur=[],[F(1)]
    for n in range(m):
        nxt=[F(0)]+cur
        for i,x in enumerate(cur): nxt[i]-=x/2
        for i,x in enumerate(prev): nxt[i]-=(F(1,8) if n==1 else F(1,16))*x
        prev,cur=cur,nxt
    return cur

def quot_moments(m, limit):
    p=poly(m); x=[F(1)]+[F(0)]*(m-1); out=[]
    for k in range(limit+1):
        out.append(sum((x[j]*mu(j) for j in range(m)),F(0)))
        top=x[-1]; x=[F(0)]+x[:-1]
        x=[x[j]-top*p[j] for j in range(m)]
    return out

def series(t, moments, end):
    return sum((F((-1)**j*t**(2*j),factorial(2*j))*moments[j] for j in range(end+1)),F(0))

for row in c['rows']:
    m=row['M']; q=quot_moments(m,42); true=[mu(j) for j in range(43)]
    assert q[:2*m]==true[:2*m]
    assert true[2*m]-q[2*m]==F(row['first_missed_moment'])==F(row['monic_norm'])
    for d in row['comparisons']:
        t=d['T']; a0=series(t,true,40); a1=series(t,true,41)
        b0=series(t,q,40); b1=series(t,q,41)
        # Alternation holds from degree 40; both measures are positive on [0,1].
        assert a1 <= a0 and b1 <= b0
        dlo,dhi=a1-b0,a0-b1
        alo=F(0) if dlo<=0<=dhi else min(abs(dlo),abs(dhi))
        ahi=max(abs(dlo),abs(dhi))
        assert F(d['quadrature_error_lower']) <= alo <= ahi <= F(d['quadrature_error_upper'])
        trunc=series(t,true,2*m-1)
        dlo,dhi=a1-trunc,a0-trunc
        alo=F(0) if dlo<=0<=dhi else min(abs(dlo),abs(dhi))
        ahi=max(abs(dlo),abs(dhi))
        assert F(d['taylor_error_lower']) <= alo <= ahi <= F(d['taylor_error_upper'])
        assert F(d['packet_bound'])==2*F(t**(4*m),factorial(4*m))
        assert F(d['taylor_bound'])==F(t**(4*m),factorial(4*m))
        assert d['quadrature_better_certified']==(F(d['quadrature_error_upper'])<F(d['taylor_error_lower']))
p=poly(8); z=c['perturbation']; assert p==list(map(F,z['witness_coefficients_ascending']))
value=sum((a*b*mu(i+j) for i,a in enumerate(p) for j,b in enumerate(p)),F(0))-F(z['delta_subtracted'])
assert value==F(z['perturbed_witness_square_integral'])<0
print('independent quotient-ring and alternating-series oracle passed: 8 sizes, 24 comparisons')
