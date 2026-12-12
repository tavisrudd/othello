# C1446: the Gamma_0(3) modulus of the CM points tau = i*sqrt2 and i/sqrt2 (candidates for Y on the M_3 family)
# usage: uv run --with mpmath,sympy python m3_point.py
import mpmath as mp, sympy as sp
mp.mp.dps=40
def a(q): return mp.nsum(lambda m,n: q**(m*m+m*n+n*n),[-mp.inf,mp.inf],[-mp.inf,mp.inf])
def eta(tau): 
    q=mp.exp(2j*mp.pi*tau); return mp.exp(2j*mp.pi*tau/24)*mp.qp(q)
def E4(tau):
    q=mp.exp(2j*mp.pi*tau); return 1+240*mp.nsum(lambda n: n**3*q**n/(1-q**n),[1,mp.inf])
x=sp.symbols('x')
print('j=8000 quartic:',sp.factor(27*(1+8*x)**3-8000*x*(1-x)**3))
for name,tau in (('i*sqrt2',1j*mp.sqrt(2)),('i/sqrt2',1j/mp.sqrt(2))):
    q=mp.exp(2j*mp.pi*tau); A=a(q).real; c=(3*eta(3*tau)**3/eta(tau)).real
    X=c**3/A**3
    print(name,'x0=',mp.nstr(X,25),'z0=4x(1-x)=',mp.nstr(4*X*(1-X),25))
    print('   check E4-a^4(1+8x)=',mp.nstr(E4(tau).real-A**4*(1+8*X),5),' j-check',mp.nstr(27*(1+8*X)**3/(X*(1-X)**3),15))
    print('   minpoly x0:',mp.findpoly(X,4,maxcoeff=10**6),' minpoly z0:',mp.findpoly(4*X*(1-X),2,maxcoeff=10**7))
