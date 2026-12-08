#!/usr/bin/env python3
from sieve import *
from sympy.ntheory.residue_ntheory import sqrt_mod

def mult(k,P,p):
    r=None
    while k:
        if k&1:r=add(r,P,p)
        k//=2
        if k:P=add(P,P,p)
    return r

def good_point(d,n,p):
    R=mult(n,(0,77%p),p)
    if R is None:
        hs=sqrt_mod(-27,p,all_roots=True);ab=[(int(h),1) for h in hs]
    elif R[0]==0:ab=[(0,1),(1,0)]
    else:
        x=R[0];disc=(1116*1116-108*x*x)%p
        ab=[((1116+int(z))*pow(2*x%p,-1,p)%p,1) for z in sqrt_mod(disc,p,all_roots=True)]
    def sq(x):return x%p==0 or pow(x%p,(p-1)//2,p)==1
    return any(sq((a*a+27*b*b)*d) and sq(hom(Q,a,b)*d) for a,b in ab)

def exact_m(m,p):
    # Check Hasse interval has exactly one multiple of m
    if abs(p+1-m)**2>4*p:return False
    if abs(p+1-2*m)**2<=4*p:return False
    if p+1-2*isqrt(p)<1:return False
    z=(0,77%p)
    return mult(m,z,p) is None and all(mult(m//q,z,p) is not None for q in s.factorint(m))

def main():
    source=json.loads(Path(__file__).with_name('results').joinpath('mw_sieve.json').read_text())
    out={}
    for d in [31,1]:
        rs=source['results'][str(d)];M=rs['M'];R=rs['R'];used=set(rs['used']);steps=[]
        for m in s.divisors(M):
            if m<20 or m>10000000:continue
            lo=max(7,m+1-2*isqrt(m)-3);hi=m+1+2*isqrt(m)+4
            for p in s.primerange(lo,hi):
                p=int(p)
                if p in used or p in [2,3,5,11,31,251]:continue
                if not exact_m(m,p):continue
                new=[r for r in R if good_point(d,r%m,p)]
                if len(new)<len(R):
                    print('d',d,'p',p,'m',m,'remaining',len(new),flush=True)
                    steps.append({'p':p,'m':m,'before':len(R),'after':len(new)})
                    R=new
                if not R or (d==1 and len(R)==4):break
            if not R or (d==1 and len(R)==4):break
        out[d]={'M':M,'R':R,'steps':steps}
    Path(__file__).with_name('results').joinpath('refine.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
