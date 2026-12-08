#!/usr/bin/env python3
from math import gcd,isqrt
from fractions import Fraction as F
from pathlib import Path
import json, warnings
import sympy as s
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
OUT=Path(__file__).parent/'results'
h,j,u=s.symbols('h j u');w=h**3+9*h*h+27*h
A=h*h+27
Q=25*h**6+4320*h**5+670761*h**4+6018624*h**3+18110547*h*h+3149280*h+492075
P=A*Q
Jnum=(w+27)*(w+3)**3;Jden=w
B=48828125*j**3-2905405697713962414326169600*j**2-1103478004447658994263213998080*j-247046233292997838215327351046144
C=25*u**3+4320*u*u+668736*u+5785344

def ints(v):return {str(p):e for p,e in s.factorint(abs(int(v))).items()}
def hom(coeff,a,b):
    v=coeff[0];bp=1
    for c in coeff[1:]:bp*=b;v=v*a+c*bp
    return v
QC=list(map(int,s.Poly(Q,h).all_coeffs()))
PC=list(map(int,s.Poly(P,h).all_coeffs()))
D=[1,2,3,6,31,62,93,186]

def projective(p,k):
    m=p**k
    yield from ((x,1) for x in range(m))
    yield from ((1,y) for y in range(0,m,p))

def dfilter(d,p,k):
    m=p**k;sq={d*x*x%m for x in range(m)}
    return sum((a*a+27*b*b)%m in sq and hom(QC,a,b)%m in sq for a,b in projective(p,k))

def mod_allowed(p,full):
    vals=[];neg3=pow((-3)%p,(p-1)//2,p);pp=s.Poly(P,h,modulus=p)
    for r in range(p):
        if (r*(r-1728)*(r+12288000)*int(B.subs(j,r)))%p==0:
            vals.append(r);continue
        f=s.Poly(Jnum-r*Jden,h,modulus=p)
        fs=f.factor_list()[1];ok=True
        for g,e in fs:
            if e!=1:ok=True;break
            d=g.degree();v=int(g.resultant(pp))%p
            if not v:ok=True;break
            if pow(v,(p-1)//2,p)==p-1 and (full or neg3==1 or d%2==0):ok=False;break
        if ok:vals.append(r)
    return vals+[p]

def main():
    R=s.resultant(A,Q,h);assert ints(R)=={'2':16,'3':21,'31':2}
    assert s.cancel(h**8*P.subs(h,27/h)-27**4*P)==0
    assert s.cancel(P/h**4-(u*C).subs(u,h+27/h))==0
    assert s.Poly(s.diff(C,u),u).discriminant()<0 and C.subs(u,-10)<0<C.subs(u,-9)
    assert s.discriminant(u*C,u)!=0 and s.discriminant((u*u-108)*u*C,u)!=0
    assert s.factor(s.resultant(A,Jnum-j*Jden,h))==59049*(j+12288000)**2
    assert s.expand(s.resultant(Q,Jnum-j*Jden,h)-150094635296999121*B**2)==0
    der=s.fraction(s.cancel(s.diff(Jnum/Jden,h)))[0]
    bads=[2,3,5,s.discriminant(P,h),s.resultant(P,Jden,h),s.resultant(P,der,h)]
    S=sorted(set().union(*(set(s.factorint(abs(int(v)))) for v in bads)))
    assert s.rem(sum(c*Jnum**(3-i)*Jden**i for i,c in enumerate(s.Poly(B,j).all_coeffs())),Q,h)==0
    assert s.rem(Jnum+12288000*Jden,A,h)==0
    print('PASS resultants, reciprocal identity, quotient genera and branch polynomials; S=',S,flush=True)
    remaining=D[:];local=[]
    for p,k in [(2,8),(3,6),(31,2),(5,3)]+[(int(p),1) for p in s.primerange(7,200) if p!=31]:
        row={str(d):dfilter(d,p,k) for d in remaining}
        local.append({'p':p,'power':k,'counts':row});remaining=[d for d in remaining if row[str(d)]]
        if len(remaining)==1:break
    print('Sextic descent candidates:',remaining,flush=True)
    pts=[];bound=500
    for b in range(1,bound+1):
        for a in range(-bound,bound+1):
            if gcd(a,b)!=1:continue
            v=hom(PC,a,b)
            if v>=0 and isqrt(v)**2==v:pts.append([a,b,isqrt(v)])
    print('Y finite height points (positive z, H<=500):',pts,flush=True)
    ec={}
    for p in [7,11,13,17]:
        ec[str(p)]=1+sum((y*y+y-x**3-129*x*x-930*x-6006)%p==0 for x in range(p) for y in range(p))
    assert gcd(ec['7'],ec['11'])==1
    sieve=[]
    for p in [int(p) for p in s.primerange(7,102) if p not in S]:
        full=mod_allowed(p,True);weak=full if p%3==1 else mod_allowed(p,False)
        assert set(full)<=set(weak)
        sieve.append({'p':p,'full_count':len(full),'weak_count':len(weak),'full_allowed':full,'weak_allowed':weak})
        print('H1 sieve',p,len(full),len(weak),'out of',p+1,flush=True)
    survivors=[];weak_survivors=[];HB=500
    for b in range(1,HB+1):
        for a in range(-HB,HB+1):
            if gcd(a,b)!=1:continue
            r=[]
            for row in sieve:
                p=row['p'];v=(a*pow(b,-1,p))%p if b%p else p;r.append((row,v))
                if v not in row['weak_allowed']:break
            else:
                weak_survivors.append([a,b])
                if all(v in row['full_allowed'] for row,v in r):survivors.append([a,b])
    print('H1 bounded search H<=500: weak',len(weak_survivors),'full',len(survivors),flush=True)
    report={'S':S,'resultant_A_Q':str(R),'disc_B':ints(s.discriminant(B,j)),'descent_local':local,'descent_remaining':remaining,'Y_height_bound':bound,'Y_points':pts,'elliptic_counts':ec,'H1_sieve':sieve,'H1_height_bound':HB,'H1_weak_survivors':weak_survivors,'H1_full_survivors':survivors}
    (OUT/'descent.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':main()
