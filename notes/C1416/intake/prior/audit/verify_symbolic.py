#!/usr/bin/env python3
import json
from pathlib import Path
import sympy as s

HERE=Path(__file__).resolve().parent
x,t,u=s.symbols('x t u')
w=-s.Rational(729,11)

def g(t,u):return u**3-(t**3+36*t*t+270*t)*u*u-(729*t*t+26244*t)*u-531441*t

def primitive(expr,z):return s.Poly(expr,z,domain=s.QQ).clear_denoms()[1].primitive()[1].as_expr()

a=-27*(t-5)**2*(t+3)*(t+27)
b=54*(t-5)**3*(t+27)*(t*t+18*t-27)
delta=-16*(4*a**3+27*b*b)
assert s.factor(delta-2**12*3**12*t*(t+27)**2*(t-5)**6)==0
j=s.cancel(1728*4*a**3/(4*a**3+27*b*b))
assert s.cancel(j-(t+27)*(t+3)**3/t)==0
r=3*(t-5)*(t+27)
# x=3t^2+66t-405=3(t-5)(t+27).
assert s.expand(3*r**4+6*a*r*r+12*b*r-a*a)==0
assert s.expand(r**3+a*r+b-11664*(t-5)**3*(t+27))==0
f=primitive(g(w,t),t);h=primitive(g(t,w),t)
period1=s.factorint(s.numer(g(w,w)))
period2=s.factorint(s.resultant(f,h,t))
period3=s.factorint(s.resultant(f,s.resultant(g(t,u),h.subs(t,u),u),t))
coeffs=json.loads((HERE/'upgrade_results.json').read_text())['parabolic']['degree12_factor_descending']
P=s.Poly.from_list(coeffs,x)
Q=s.Poly(P.as_expr().subs(x,7**4*x),x,domain=s.QQ).monic()
# phi(n)^2/n >= 1/2, so phi(n)<=12 entails n<=288.
for n in range(1,289):
    if s.totient(n)<=12:assert s.gcd(Q,s.Poly(s.cyclotomic_poly(n,x),x,domain=s.QQ)).degree()==0
print(json.dumps(dict(root_curve=dict(discriminant=str(s.factor(delta)),j=str(s.factor(j)),kernel_x=str(s.factor(r)),kernel_y_squared=str(s.factor(r**3+a*r+b))),return_resultants={'1':{str(k):v for k,v in period1.items()},'2':{str(k):v for k,v in period2.items()},'3':{str(k):v for k,v in period3.items()}},parabolic_degree12_cyclotomic_factors=[]),indent=2))
