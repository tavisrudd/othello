"""Verify the orbit certificate directly without the generator or FLINT."""
from pathlib import Path
from itertools import product
from math import prod
import json

data=json.loads(Path(__file__).with_name('orbit.json').read_text())
q=7309
m=q*q
assert all(q%i for i in range(2,86))
def cubic(x):
    return (x-1)*x*x-77*x+289
assert 1+q+sum(0 if cubic(i)%q==0 else 1 if pow(cubic(i),3654,q)==1 else -1
               for i in range(q))==7395
X,Y=data['R']
z=data['z']
assert (Y*Y-cubic(X))%m==0 and z%q!=1 and pow(z,29,m)==1
pts=[None,(X,Y)]
for j in range(2,29):
    x,y=pts[-1]
    slope=((3*X**2-2*X-77)*pow(2*Y,-1,m) if j==2 else
           (y-Y)*pow(x-X,-1,m))%m
    r=(slope*slope+1-x-X)%m
    pts.append((r,(slope*(X-r)-Y)%m))
assert pts[-1]==(X,-Y%m)

# Literal scalar action on both R and zeta, no reindexing.
A=[]
for k in range(28):
    a=0
    for d in range(1,29):
        x,y=pts[pow(2,k,29)*pow(d,-5,29)%29]
        a+=(pow(z,d*4**k,m)-1)**3*pow(x,43,m)*y
    A.append(a%m)
T=[sum(((-pow(2,-j,29)+14)%29-14)*A[(i+j)%28] for j in range(28))%m
   for i in range(28)]
assert T==data['T'] and all((T[i]+T[i+14])%m==0 for i in range(14))
distinguish=[]
assert sorted((r['u'],r['sign']) for r in data['rows'])==sorted(product((1,12,17,28),(-1,1)))
for row in data['rows']:
    u=row['u']
    # Linear terms suffice through 105 since 2*57>105.
    b=[2*(1-pow(16,57+12*i,29))*c%29 for i,c in enumerate(row['c'])]+[0]
    assert b[0]==row['sign']%29
    assert [sum(b[j]*b[i-j] for j in range(i+1))%29 for i in range(5)]==[1,u,0,0,25]
    B=[(1+29*row['b']+pow(t,57,m)*sum(c*pow(t,12*j,m) for j,c in enumerate(row['c'])))%m
       for t in T]
    assert B==row['B'] and B[0] and [i for i,x in enumerate(B) if x%q==0]==[0]
    v=[int(not x%q) for x in B]
    h=[v[k]-v[(k+14)%28] for k in range(28)]
    div=[h[k]-h[(k+4)%28] for k in range(28)]
    assert sum(a*pow(2,-k,29) for k,a in enumerate(div))%29==28
    # Two poles of 2z along the even J-orbit through 0.
    a=B[0]//q
    v0=B[14]*B[4]*pow(a*B[18],-1,q)%q
    v24=B[24]*B[14]*pow(a*B[10],-1,q)%q
    distinguish.append((v0-(v0+v24)*pow(7,-1,q))%q)
    r=[B[k]*pow(B[(k+14)%28],-1,q)%q for k in range(1,28,4)]
    y=[r[i-1]*pow(r[i%7],-1,q)%q for i in range(1,8)]
    assert row['Y']==y and prod(y)%q==1
    # Derivative by the inverse-pair product, not the resultant.
    g=1
    for s in product((-1,1),repeat=5):
        if s==(1,)*5: continue
        h=y[1]*prod(pow(y[i],v,q) for i,v in enumerate(s,2))%q
        g=g*(y[0]+pow(y[0],-1,q)-h-pow(h,-1,q))%q
    assert g*(y[0]-pow(y[0],-1,q))%q==row['scale']!=0
assert distinguish==[6297,526,3280,5677,1584,3698,735,4884]
print("8 principal orbits, local digits, gradients and distinct projections verified")
