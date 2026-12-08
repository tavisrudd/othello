#!/usr/bin/env python3
from verify_descent import *
R=json.loads((OUT/'descent.json').read_text());S=R['S'];bc=list(map(int,s.Poly(B,j).all_coeffs()))
def outside_square(n):
    n=abs(n)
    if not n:return True
    for p in S:
        while n%p==0:n//=p
    return isqrt(n)**2==n
survive=[];checks=[]
for a,b in R['H1_weak_survivors']:
    v=[outside_square(a+12288000*b),outside_square(hom(bc,a,b))]
    checks.append({'j':[a,b],'parity_tests':v})
    if all(v):survive.append([a,b])
assert survive==[[0,1]]
# Check the exact split-diagonal criterion in each determinant fibre.
exceptions=[]
for ell in list(s.primerange(7,300)):
    found=set()
    for a in range(1,ell):
        for b in range(1,ell):
            if a==b:continue
            if any(pow(a,3-i,ell)*pow(b,i-2,ell)%ell==1 for i in range(6)):found.add(a*b%ell)
    missing=set(range(1,ell))-found
    assert missing==({1} if gcd(ell-1,15)==1 else set())
    if missing:exceptions.append(int(ell))
print('PASS H1 residue+parity sieve, H<=500; survivors',survive)
print('PASS all split determinant fibres for primes 7<=ell<300; determinant-one failures',exceptions)
(OUT/'parity.json').write_text(json.dumps({'survivors':survive,'checks':checks,'determinant_one_failure_primes':exceptions},indent=2)+'\n')
