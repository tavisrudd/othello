#!/usr/bin/env python3
from itertools import product
from math import gcd,isqrt
from fractions import Fraction
import json
from pathlib import Path

def mul(a,b,m=None):
    c=[0]*3
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[(i+j)%3]+=x*y*(2 if i+j>=3 else 1)
    return tuple(x%m for x in c) if m else tuple(c)
def norm(t):
    a,b,c=t;return a*a*a+2*b*b*b+4*c*c*c-6*a*b*c
one=(1,0,0); eps=(-1,1,0); g5=(1,2,-1); g31=mul((-1,0,2),(-1,2,1)); betaP=(172,114,108)
print('norms',[(g,norm(g)) for g in [eps,g5,g31,betaP]])
# alpha-adic valuation and exact division by alpha
def unit2(t):
    a,b,c=t;v=0
    while a%2==0:
        a,b,c=b,c,a//2;v+=1
    return v,(a,b,c)
SQ2={mul(t,t,8) for t in product(range(8),repeat=3) if t[0]%2}
def sq2(t):
    v,u=unit2(t);return not v%2 and tuple(x%8 for x in u) in SQ2

def roots(p,k):
    r=[x for x in range(p) if (x**3-2)%p==0];m=p
    for _ in range(k-1):
        r=[x+i*m for x in r for i in range(p) if ((x+i*m)**3-2)%(m*p)==0];m*=p
    return r,m

def sig_int(a,p):
    if not a:raise ValueError('zero')
    v=0
    while a%p==0:a//=p;v+=1
    return (v%2,int(pow(a%p,(p-1)//2,p)!=1))
def sig31(t):
    r,m=roots(31,5);return tuple(sig_int(sum(a*x**i for i,a in enumerate(t))%m,31) for x in sorted(r,key=lambda x:x%31))

def sig5(t):
    # Q5 component plus unramified quadratic: norm over Q5 gives residue
    r,m=roots(5,6);r=r[0];a,b,c=t
    v=(a+b*r+c*r*r)%m
    s=sig_int(v,5)
    # divide t by powers of 5 in quadratic component using polynomial remainder
    # alpha^2+r alpha+r^2=0; norm(a-c*r^2+(b-c*r)*alpha)
    A=(a-c*r*r)%m; B=(b-c*r)%m;vv=0
    while A%5==0 and B%5==0:
        A//=5;B//=5;vv+=1
    N=(A*A-r*A*B+r*r*B*B)%5
    assert N
    return (s,(vv%2,int(pow(N,2,5)!=1)))

def f(x):return x**3+516*x*x+14880*x+384400

def local_pts(p,sig):
    target=2 if p==5 else 4
    found={sig(one):None}
    for x in range(0,100000):
        v=f(x)
        if v and sig_int(v,p)==(0,0):
            t=(x+172,114,108)
            try:S=sig(t)
            except ValueError:continue
            if S not in found:found[S]=x
            if len(found)==target:break
    assert len(found)==target,(p,found)
    return found
L5=local_pts(5,sig5);L31=local_pts(31,sig31)
print('local 5',L5,'local 31',L31)
assert not sq2(betaP)
rows=[]
for bits in product(range(2),repeat=3):
    t=one
    for bit,g in zip(bits,[eps,g5,g31]):
        if bit:t=mul(t,g)
    row={'bits':bits,'element':t,'local2':sq2(t) or sq2(mul(t,betaP)), 'local5':sig5(t) in L5,'local31':sig31(t) in L31,'sig5':sig5(t),'sig31':sig31(t)}
    print(row);rows.append(row)
print('survivors',[r['bits'] for r in rows if all(r[k] for k in ['local2','local5','local31'])])
Path(__file__).with_name('results').joinpath('rank_descent.json').write_text(json.dumps({'rows':rows,'local5':[[k,v] for k,v in L5.items()],'local31':[[k,v] for k,v in L31.items()]},indent=2)+'\n')
