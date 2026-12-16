import itertools, sympy as sp
from math import comb
def midx(h,p): return [a for a in itertools.product(range(p+1),repeat=h) if sum(a)<=p]
def mon(x,a):
    r=sp.Integer(1)
    for xi,ai in zip(x,a): r*=xi**ai
    return r
for h,d,p in [(1,1,0),(1,1,1),(1,1,3),(1,2,2),(2,1,1),(2,1,2),(2,2,1),(2,2,2),(1,3,2)]:
    Mp=comb(h+p,h); keys=[[sp.Rational(i,max(p,1)) for i in a] for a in midx(h,p)]
    toks=[([sp.Integer(0)]*h,[0]*d)]+[(k,[int(i==j) for i in range(d)]) for j in range(d) for k in keys]
    n=len(toks); rho=[sp.Rational(1,2)]+[sp.Rational(1,2*(n-1))]*(n-1)
    rows=[[1]*n]
    for a in midx(h,p):
        for c in range(d):
            rows.append([sum(rho[i]*(toks[i][1][c]-toks[j][1][c])*mon([x+y for x,y in zip(toks[i][0],toks[j][0])],a) for i in range(n)) for j in range(n)])
    rk=sp.Matrix(rows).rank()
    print('finished',h,d,p,'tokens',n,'claimed',1+d*Mp,'rank',rk, 'OK' if rk==n==1+d*Mp else 'BAD')
N=2**20
flag=sum((73*i+19)%257<(9 if i<N//2 else 27) for i in range(N)); print('flags',flag, flag==73441)
import math
e=math.e; q=9/128
print('bound7',e*e/(2**7*math.factorial(8)),'bound6',2*q*(1-q)*e**1.5/(64*math.factorial(7)), flag/N<=q, (2/3)**32*400000)
