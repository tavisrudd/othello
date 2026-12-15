#!/usr/bin/env python3
"""Fit and simplify the generating functions for k = 0..3. Needs SymPy.

Fits are overdetermined linear algebra modulo a prime on exact counts. They are
computed identities and are not proofs.
"""
import sys
sys.dont_write_bytecode=True
from check_enumeration import table,fit,P
from sympy import symbols,Poly,factor,expand,nsolve,log,symmetrize,groebner,factor_list
x,y,s,p,t=symbols('x y s p t')
sg=lambda a:a if a<P//2 else a-P
def insym(q):
    f,r,m=symmetrize(expand(q),x,y,formal=True); assert r==0
    e1,e2=[a for a,_ in m]
    return expand(f.subs({e1:1-s,e2:p},simultaneous=True))
for k,size,tot in ((0,10,1),(1,12,3),(2,14,5),(3,14,10)):
    T=table(k,size); _,_,(n,q)=fit(T,min(tot,size//2),tot); assert n==1
    c0=pow(q[0,0],P-2,P); Q=sum(sg(v*c0%P)*x**a*y**b for (a,b),v in q.items())
    G=sum(T[i][j]*x**i*y**j for i in range(size+1) for j in range(size+1))
    N=sum(c*x**a*y**b for (a,b),c in Poly(expand(Q*G),x,y).terms() if a<=size and b<=size and a+b<=size)
    assert Poly(N,x,y).total_degree()<=tot
    print('k',k,'Q =',factor(insym(Q)),' N =',factor(insym(N)))
    D=Poly(expand(Q.subs({x:t,y:t})),t); Nd=Poly(expand(N.subs({x:t,y:t})),t)
    print('   Q(t,t) =',factor(D.as_expr()),' gcd with N:',factor(D.gcd(Nd).as_expr()))
    r=min(a for a in D.nroots(n=20) if a.is_real and a>0)
    print('   t =',r,' bits per R:',-2*log(r,2).n(12))
