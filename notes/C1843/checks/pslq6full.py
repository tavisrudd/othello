from mpmath import *
mp.dps=170
x,f=[mpf(t) for t in open('x6.txt').read().split()]
exec(open('abs_moment.py').read().split("from math import gcd")[1].split("print('n5 f0")[0].replace('F6=','F6=1*'))
dg=int(-log10(abs(f-F6)/F6)) ; print('digits',dg); dg=min(dg-8,160); mp.dps=dg
A=[1,2,3,5,6,10,15,30]
for nm,extra in (('none',[]),('1/pi',[F6/pi]),('f',[F6]),('1',[mpf(1)])):
    B=[x*F6]+[F6**2*sqrt(r) for r in A]+[sqrt(q)/pi**2 for q in A]+extra
    z=pslq(B,maxcoeff=10**15,maxsteps=10**6)
    print(nm,'random level',round(dg/len(B),2),'found',nstr(log10(max(map(abs,z))),4) if z else None,z)
