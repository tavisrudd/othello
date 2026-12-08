#!/usr/bin/env python3
import argparse
import json
from math import isqrt
from pathlib import Path


def primes_to(n):
    sieve=bytearray(b'\x01')*(n+1)
    sieve[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if sieve[p]:sieve[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return (p for p in range(7,n+1) if sieve[p] and p!=11)


def trim(a):
    while a and a[-1]==0:a.pop()
    return a


def rem(a,b,p):
    a=a[:];d=pow(b[-1],-1,p)
    while len(a)>=len(b):
        k=len(a)-len(b);t=a[-1]*d%p
        for i,x in enumerate(b):a[i+k]=(a[i+k]-t*x)%p
        trim(a)
    return a


def gcd(a,b,p):
    while b:a,b=b,rem(a,b,p)
    return [x*pow(a[-1],-1,p)%p for x in a] if a else []


def mulmod(a,b,f,p):
    if not a or not b:return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y)%p
    return rem(r,f,p)


def powmod(a,n,f,p):
    r=[1]
    while n:
        if n&1:r=mulmod(r,a,f,p)
        n>>=1
        if n:a=mulmod(a,a,f,p)
    return r


def split_roots(f,p):
    if len(f)==2:return [-f[0]*pow(f[1],-1,p)%p]
    # Verify squarefree split via divisibility by X^p-X.
    r=powmod([0,1],p,f,p)+[0,0]
    r[1]=(r[1]-1)%p
    if trim(r):return None
    def factor(g):
        if len(g)==2:return [-g[0]*pow(g[1],-1,p)%p]
        for a in range(p):
            v=powmod([a,1],(p-1)//2,g,p)
            if not v:v=[0]
            v[0]=(v[0]-1)%p
            h=gcd(g,trim(v),p)
            if 1<len(h)<len(g):
                # For degree <=3, use roots of h and Vieta to recover the complement.
                rs=factor(h)
                q=g[:]
                for root in rs:
                    out=[0]*(len(q)-1);out[-1]=q[-1]
                    for j in range(len(out)-2,-1,-1):out[j]=(q[j+1]+root*out[j+1])%p
                    assert (q[0]+root*out[0])%p==0
                    q=out
                return rs+factor(q)
        raise AssertionError('split factorization failed')
    return sorted(factor(f))


def forward(t,p):
    if not t or t in (-27%p,5%p):return None
    j=(t+27)*(t+3)**3*pow(t,-1,p)%p
    if j in (0,1728%p):return None
    r=729*pow(t,-1,p)%p
    a2=(756-j+r)%p
    a1=(196830+a2*r)%p
    a0=(19131876+a1*r)%p
    assert (387420489+a0*r)%p==0
    f=[a0,a1,a2,1]
    if (r**3+a2*r*r+a1*r+a0)%p==0:return None
    roots=split_roots(f,p)
    if roots is None:return None
    assert len(roots)==3 and len(set(roots))==3
    assert all((x**3+a2*x*x+a1*x+a0)%p==0 for x in roots)
    return roots


def a(t):return (t-5)*(t+3)*(t*t+18*t-27)
def b(t):return (t-5)*(t+243)*(t*t-486*t-19683)


def witness(p,n=3):
    w=-729*pow(11,-1,p)%p
    paths=[([w],1)]
    for level in range(n):
        next_paths=[]
        for ts,d in paths:
            roots=forward(ts[-1],p)
            if roots is None:return None
            for s in roots:
                e=d*a(ts[-1])*b(s)%p
                if e==0:return None
                next_paths.append((ts+[s],e))
        paths=next_paths
    signs=[int(pow(d,(p-1)//2,p)==p-1) for _,d in paths]
    parities={j:[sum(signs[i:i+3**(n-j)])%2 for i in range(0,len(signs),3**(n-j))] for j in range(n+1)}
    components=[0] if parities[0][0] else []
    for j in range(1,n+1):
        if any(len(set(parities[j][i:i+3]))>1 for i in range(0,len(parities[j]),3)):
            components.append(j)
    return {'prime':p,'paths':[ts for ts,_ in paths],'transport_residues':[d for _,d in paths],
            'nonsquare_bits':signs,'descendant_parities':parities,'components_detected':components}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--bound',type=int,default=200000)
    parser.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'results'/'depth3_witnesses.json')
    args=parser.parse_args()
    found=[];components={3};scanned=0
    for p in primes_to(args.bound):
        scanned+=1
        w=witness(p)
        if w is None:continue
        found.append(w);components.update(w['components_detected'])
        print(f"p={p}: components {w['components_detected']}, cumulative {sorted(components)}",flush=True)
        if components==set(range(4)):break
    rank=sum(1 if j==0 else 2*3**(j-1) for j in components)
    report={'search_bound':args.bound,'primes_examined':scanned,'witnesses':found,
            'components_including_inherited_top_factor':sorted(components),'rank_lower_bound':rank,
            'rank_upper_bound':27,'exact_if_all_components_detected':rank==27}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2)+'\n')
    print('RESULT',json.dumps({k:v for k,v in report.items() if k!='witnesses'}),flush=True)

if __name__=='__main__':main()
