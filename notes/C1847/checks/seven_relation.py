# n=7: d = density of G at 0, a = E|G|, b = E|G|^3, G = sqrt(7) T. Values from odd_relation.py.
from mpmath import mpf,mp,sqrt,pi,nstr
import numpy as np
mp.dps=25
f,m1,m3=mpf('1.764726929329111990505485'),mpf('0.1835432655849723426914027'),mpf('0.01990084710569192775237356')
d,a,b=f/sqrt(7),sqrt(7)*m1,7*sqrt(7)*m3
Y=5*(9289*a-10010*b)-5442*d
print('d,a,b',nstr(d,15),nstr(a,15),nstr(b,15)); print('Y^2 - 1575 d(100a-39d) =',nstr(Y**2-1575*d*(100*a-39*d),18),' 2016000/pi^2 =',nstr(2016000/pi**2,18))
rng=np.random.default_rng(3);s=[]
for _ in range(40):
    x=rng.normal(size=(500000,7));x-=x.mean(1,keepdims=True);s.append(np.abs((x**3).mean(1)/(x**2).mean(1)**1.5))
s=np.concatenate(s);print('simulation a,b,d',s.mean(),(s**3).mean(),(s<.02).mean()/.04)
