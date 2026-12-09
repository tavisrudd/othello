#!/usr/bin/env python3
import csv,json
from fractions import Fraction as F
from pathlib import Path
import sympy as s
HERE=Path(__file__).resolve().parent
x=s.Symbol('x')
def reciprocal(T,n,q):
    c=[1]
    for i in range(1,len(T)+1):
        a=-sum(c[i-j]*T[j-1] for j in range(1,i+1)); assert a%i==0;c.append(a//i)
    choices=[]
    for sign in [-1,1]:
        a=c[:n//2+1]
        if n%2==0 and a[-1]!=sign*a[-1]:continue
        a += [sign*q**(n-2*i)*a[i] for i in range((n-1)//2,-1,-1)]
        if a[:len(c)]==c and len(a)==n+1: choices.append((sign,s.Poly.from_list(a,x)))
    assert len(choices)==1
    return choices[0]
def report(T,n,q):
    sign,P=reciprocal(T,n,q);R=s.Poly(P.as_expr().subs(x,q*x),x,domain=s.QQ).monic(); fs=[]
    # phi(n)^2 >= n/2; degree at most 14 implies n<=392.
    for j in range(1,2*n*n+1):
        if s.totient(j)>n:continue
        f=s.Poly(s.cyclotomic_poly(j,x),x,domain=s.QQ); m=0
        while R.rem(f).is_zero:R=R.exquo(f);m+=1
        if m:fs.append([j,m])
    return dict(traces=T,reciprocity_sign=sign,polynomial=str(P.as_expr()),factorization=str(s.factor(P.as_expr())),normalized_cyclotomic_factors=fs,normalized_remaining_factor=str(R.as_expr()))
T=[int(r[-1]) for r in csv.reader((HERE/'traces5.csv').open()) if r[0]=='7']
C=report(T,7,625)
T=[int(r[-1]) for r in csv.reader((HERE/'redesign_traces5.csv').open())]
R=report(T,14,625)
assert C['normalized_cyclotomic_factors']==[[1,1]]
assert R['normalized_cyclotomic_factors']==[[1,1],[2,1]]
def hodge(m):
    d=[-m+m//2+(m+4*p)//6 for p in range(m+1)]
    h=[-1-d[0]]+[2+d[p-1]-d[p] for p in range(1,m+1)]+[-1-d[0]]
    assert sum(h)==2*m and h==h[::-1] and h[(m+1)//2]==2
    return dict(degrees=d,hodge_numbers=h)
w=F(-729,11);A=17**2*43**2;B=2*107**2*11**2;k=F(B-A,B+A);a=w-(w-5)*k*k
assert a<0 and a not in [0,-27] and (w-a)/(w-5)==k*k
for p in [17,43,107]: assert (a-5).numerator%(p*p)==0 and a.denominator%p!=0
residues={p:(a.numerator*pow(a.denominator,-1,p))%p for p in [5,7,11,17,43,107]}
assert residues=={5:2,7:5,11:5,17:5,43:5,107:5}
D=[d for d in [1,-1,2,-2,3,-3,6,-6] if s.kronecker_symbol(d,5)==s.kronecker_symbol(d,11)==1]; assert D==[1,-6]
print(json.dumps(dict(collision_at_5=C,redesign_at_5=R,hodge={m:hodge(m) for m in range(1,32,2)},redesign=dict(root=str(w),kappa=str(k),branch=str(a),residues=residues),conditional_quadratic_characters=D),indent=2))
