"""Local preconditions only. Verify native traces independently by square counts."""
from math import isqrt
import sys

def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))

if not __debug__: raise RuntimeError("checks require assertions")
rows = [tuple(map(int, row.split())) for row in open(sys.argv[1])]
assert [p for p,a in rows] == [p for p in range(5,10001) if p!=29 and prime(p)]
print('p trace n ell s two_trace odd_n'.replace(' ', '\t'))
for p,a in rows:
    squares = {i*i%p for i in range(1,(p+1)//2)}
    n = p+1-a
    assert n == 1+sum(1 if not t else 2*int(t in squares)
                      for x in range(p) for t in [(x**3-3024*x-26136)%p])
    if p < 13: continue
    z,w = 261%p,81*pow(29,-1,p)%p
    if z not in squares or {z,w} & {0,1,5,-27%p}: continue
    s = next(i for i in range(1,(p+1)//2) if i*i%p==z)
    for ell in range(17,n+1):
        if n%ell or n%(ell**2)==0 or ell in (p,29) or not prime(ell): continue
        if any(pow(p,j,ell)==1 for j in (1,2,3)): continue
        print(p,a,n,ell,s,int((5*p*p+6*p+5)%ell==0),n%2,sep='\t')
# Extra witnesses at ell=89. Compare successive symmetric powers via
# z+z^{-1} = a^2/p-2 and the recurrence for z^i+z^{-i}.
traces = dict(rows)
def order(x,ell):
    return next(i for i in range(1,ell) if pow(x,i,ell)==1)
for ell in (61,89):
    print('# orders',ell,[(p,order(p,ell),order(p*p,ell)) for p in (2,3,5,11,29)])
ell = 89
print('# irreducible',next((p,a) for p,a in rows if p!=ell and pow(a*a-4*p,44,ell)==88))
for p in (5,11):
    a=traces[p]
    r=(a*a*pow(p,-1,ell)-2)%ell
    seq=[2,r]
    for i in range(2,11): seq.append((r*seq[-1]-seq[-2])%ell)
    for f in (1,2):
        t=(pow(p,f,ell)+pow(p,-f,ell))%ell
        print('# ratios',p,a,f,t,[i for i in range(1,6) if seq[i*f]==t])
print('# p=257 order',order(257,89))
print('# split test',order(6,89),[pow(2*pow(3,-1,89),i,89) for i in range(1,6)])
print('# inert square',[pow(2,i,89) for i in range(-4,7,2)])
