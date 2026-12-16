from fractions import Fraction as F
from math import gcd
def add(P,Q,a2,a4):
    if P is None:return Q
    if Q is None:return P
    if P[0]==Q[0]:
        if P[1]+Q[1]==0:return None
        l=(3*P[0]**2+2*a2*P[0]+a4)/(2*P[1])
    else:l=(Q[1]-P[1])/(Q[0]-P[0])
    x=l*l-a2-P[0]-Q[0];return (x,l*(P[0]-x)-P[1])
tors=[];c=0
for a in range(-60,61):
    for b in range(-60,61):
        if a*b==0 or a>=b or gcd(a,b)!=1: continue
        s,p,D=a+b,a*b,a-b;a2=F(D*D-3*p);a4=F(-3*p*D*D);P=(F(4*p),F(2*p*s))
        assert P[1]**2==P[0]*(P[0]+D*D)*(P[0]-3*p)
        Q=P;o=None
        for k in range(1,13):
            if Q is None:o=k;break
            Q=add(Q,P,a2,a4)
        c+=1
        if o or Q is None: tors.append((a,b))
print('pairs',c,'P torsion only at',tors)
