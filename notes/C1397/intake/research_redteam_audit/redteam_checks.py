from math import gcd
# Exact enumeration of the split determinant-one condition; this is a check of
# the lemma's arithmetic, not a test of whether a particular Galois coset occurs.
def split_pairs(l,d):
    return [(a,b) for a in range(1,l) for b in range(1,l) if a!=b and a*b%l==d and any(pow(a,5-i,l)*pow(b,i,l)%l==d*d%l for i in range(6))]
for l in [7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]:
    assert bool(split_pairs(l,1))==((l-1)%3==0 or (l-1)%5==0)
    assert all(split_pairs(l,d) for d in range(2,l))
assert not split_pairs(23,1) and 22&(22-1)
print('split determinant-one test: l=23 singleton {1} fails without contextual 6-smooth index hypothesis')
# Independent cyclic subgroup counts in (Z/N)^2. Count generators, divide by phi(N).
for N in range(1,101):
    phi=sum(gcd(x,N)==1 for x in range(N)); count=sum(gcd(gcd(x,y),N)==1 for x in range(N) for y in range(N))//phi
    n=N; formula=N
    for p in range(2,N+1):
        if n%p==0:
            formula=formula//p*(p+1)
            while n%p==0:n//=p
    assert count==formula
print('cyclic-subgroup count formula independently checked for N=1..100; general proof in report')
