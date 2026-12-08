#!/usr/bin/env python3
from math import gcd,lcm,isqrt
from pathlib import Path
import json
import sympy as s
D=[1,31]
Q=[25,4320,670761,6018624,18110547,3149280,492075]
P=(0,77)
def hom(cs,a,b):
    z=cs[0];bp=1
    for c in cs[1:]:bp*=b;z=z*a+c*bp
    return z

def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u:
        if (y+v+1)%p==0:return None
        lam=(3*x*x+258*x+930)*pow((2*y+1)%p,-1,p)%p
    else:lam=(v-y)*pow((u-x)%p,-1,p)%p
    X=(lam*lam-129-x-u)%p
    return X,(lam*(x-X)-y-1)%p

def pointlist(p):
    r=[None];z=(0,77%p);R=z
    while R is not None:
        r.append(R);R=add(R,z,p)
        assert len(r)<=p+1+2*isqrt(p)+2
    return r

def order(p):
    return p+1+sum(0 if (z:=(4*(x**3+129*x*x+930*x+6006)+1)%p)==0 else 1 if pow(z,(p-1)//2,p)==1 else -1 for x in range(p))

def constraints(p):
    pts=pointlist(p);m=len(pts);N=order(p)
    if N!=m:return None
    coords={d:set() for d in D};sq={x*x%p for x in range(p)}
    for a,b in [(a,1) for a in range(p)]+[(1,0)]:
        av=(a*a+27*b*b)%p;qv=hom(Q,a,b)%p
        x=1116*a*b*pow(av,-1,p)%p if av else None
        for d in D:
            if av*pow(d,-1,p)%p in sq and qv*pow(d,-1,p)%p in sq:coords[d].add(x)
    allowed={d:sorted(i for i,R in enumerate(pts) if (R[0] if R else None) in coords[d]) for d in D}
    return m,N,allowed

def merge(R,M,A,N):
    g=gcd(M,N);L=lcm(M,N);out=[];inv=pow(M//g,-1,N//g) if N//g>1 else 0
    buckets={}
    for a in A:buckets.setdefault(a%g,[]).append(a)
    for r in R:
        for a in buckets.get(r%g,[]):out.append((r+M*(((a-r)//g)*inv%(N//g)))%L)
    return out,L

def main():
    rows=[]
    for p in s.primerange(7,5000):
        p=int(p)
        if p in [31,11,251]:continue
        v=constraints(p)
        if v:
            m,N,A=v;rows.append({'p':p,'m':m,'N':N,'A':A})
    print('cyclic generated reductions',len(rows),flush=True)
    results={};steps={}
    for d in D:
        R=[0];M=1;used=[]
        while R:
            candidates=[]
            for row in rows:
                p,m,A=row['p'],row['m'],row['A'][d]
                if p in used:continue
                g=gcd(M,m);L=lcm(M,m)
                if L>100_000_000:continue
                buckets={}
                for a in A:buckets[a%g]=buckets.get(a%g,0)+1
                count=sum(buckets.get(r%g,0) for r in R)
                if count>500000:continue
                ratio=count/(len(R)*(L//M))
                if ratio==1:continue
                candidates.append((count+20*(L//M-1),ratio,L,p,row))
            if not candidates:break
            _,ratio,L,p,row=min(candidates,key=lambda t:t[:4])
            R,M=merge(R,M,row['A'][d],row['m']);used.append(p)
            steps.setdefault(d,[]).append({'p':p,'M':M,'survivors':len(R),'density':len(R)/M})
            print('d',d,'prime',p,'modulus',M,'survivors',len(R),flush=True)
            if len(used)>100:break
        results[d]={'M':M,'R':sorted(R),'used':used}
    Path(__file__).with_name('results').joinpath('mw_sieve.json').write_text(json.dumps({'results':results,'steps':steps,'rows':rows},indent=2)+'\n')
if __name__=='__main__':main()
