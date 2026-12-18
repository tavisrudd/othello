# CRT the relation f_2(0) = a f_0(0) + b E_0|T| and the beta=0 recurrence over primes.
import subprocess,sys,re,math
from fractions import Fraction
n,S=sys.argv[1:3]
def isp(m): return all(pow(a,m-1,m)==1 for a in (2,3,5,7,11,13,17))
ps=[];m=(1<<61)-1
while len(ps)<4:
    if isp(m): ps.append(m)
    m-=2
import os
from concurrent.futures import ThreadPoolExecutor as T
run=lambda p:eval(subprocess.run([sys.executable,'zero_one.py',n,S],env={**os.environ,'PR':str(p)},capture_output=True,text=True).stdout.strip().splitlines()[-1])
out=list(T(4).map(run,ps))
def crt(xs):
    x,M=0,1
    for r,p in zip(xs,ps): x+=M*((r-x)*pow(M,-1,p)%p);M*=p
    a,b,u,v=M,x,0,1
    while 2*b*b>M: q=a//b;a,b,u,v=b,a-q*b,v,u-q*v
    return Fraction(b,v)
vals=[str(crt(c)) for c in zip(*out)]
print('a,b',vals[:2]);print('rec',vals[2:])
