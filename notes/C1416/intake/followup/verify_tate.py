#!/usr/bin/env python3
import csv, json
from pathlib import Path
import sympy as s
HERE=Path(__file__).resolve().parent
x,t=s.symbols('x t'); z=s.sqrt(3); q=11**4
A=-27*(t-5)**2*(t+3)*(t+27); B=54*(t-5)**3*(t+27)*(t*t+18*t-27)
r=3*(t-5)*(t+27); w=729/t
A1=s.factor(A-10*(3*r*r+A)); B1=s.factor(B-14*(5*r**3+3*A*r+2*B))
D=s.factor((B1/B.subs(t,w))/(A1/A.subs(t,w)))
assert s.cancel(A1-D**2*A.subs(t,w))==0
assert s.cancel(B1-D**3*B.subs(t,w))==0
assert D==t**2*(t-5)/(9*(5*t-729)) or s.cancel(D-t**2*(t-5)/(9*(5*t-729)))==0
for expr in [A1-t**4*A.subs(t,w), B1-t**6*B.subs(t,w)]:
    num=s.cancel(expr).as_numer_denom()[0]; assert s.Poly(num,t,modulus=11).is_zero
rows=list(csv.reader((HERE/'traces11.csv').open()))
A=[int(r[-1]) for r in rows if r[0]=='ordinary']; B=[int(r[-1]) for r in rows if r[0]=='twisted']
assert len(A)==5 and len(B)==3
simp=s.simplify
T=[simp((a+b/(27*z))/2) for a,b in zip(A,B)]
c=[s.Integer(1)]
for k in range(1,4): c.append(simp(-sum(c[k-i]*T[i-1] for i in range(1,k+1))/k))
choices=[]
for sign in (1,-1):
    C=c+[sign*q**(7-2*i)*c[i] for i in range(3,-1,-1)]
    t4=simp(-4*C[4]-sum(c[4-i]*T[i-1] for i in range(1,4)))
    a4=simp(t4+t4.subs(z,-z));choices.append(dict(sign=sign, predicted_trace4=int(a4)))
    if a4==A[3]: chosen=C;chosen_sign=sign
assert len([r for r in choices if r['predicted_trace4']==A[3]])==1
Pplus=s.Poly.from_list(chosen,x,extension=z); Pminus=s.Poly(Pplus.as_expr().subs(z,-z),x,extension=z)
P=s.Poly(s.expand(Pplus.as_expr()*Pminus.as_expr()),x,domain=s.ZZ)
assert -5*P.nth(9)-sum(P.nth(14-5+i)*A[i-1] for i in range(1,5))==A[4]
Q=s.Poly(P.as_expr().subs(x,q*x),x,domain=s.QQ).monic()
factors=[]; R=Q
for n in range(1,393):
    if s.totient(n)>14: continue
    f=s.Poly(s.cyclotomic_poly(n,x),x,domain=s.QQ); mult=0
    while R.rem(f).is_zero: R=R.exquo(f);mult+=1
    if mult: factors.append([n,mult])
assert R.degree()+sum(int(s.totient(n))*m for n,m in factors)==14
out=dict(ordinary_traces=A,correspondence_traces=B,first_coefficients=[str(x) for x in c],reciprocity_sign_candidates=choices,chosen_reciprocity_sign=chosen_sign,normalized_sector_determinant=-chosen_sign,sector_coefficients=[str(x) for x in chosen],characteristic_polynomial_descending=[int(v) for v in P.all_coeffs()],cyclotomic_factors=factors,normalized_remaining_factor=str(R.as_expr()),factorization=str(s.factor(P.as_expr())),plus_value=str(P.eval(q)),minus_value=str(P.eval(-q)))
print(json.dumps(out,indent=2))
