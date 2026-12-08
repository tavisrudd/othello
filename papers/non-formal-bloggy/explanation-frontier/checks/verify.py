from fractions import Fraction as F
from itertools import product
from math import prod


def reach(b, ps):
    s = F(1)
    for p in reversed(ps):
        s = 1 - (1 - p*s)**b
    return s


def telescoping(b, ps):
    s = [F(0)]*len(ps) + [F(1)]
    for k in reversed(range(len(ps))):
        s[k] = 1 - (1 - ps[k]*s[k+1])**b
    mu = [F(1)]
    for p in ps:
        mu.append(mu[-1]*b*p)
    ds = [1/(1-(1-p*s[k+1])**b)-1/(b*p*s[k+1]) for k,p in enumerate(ps)]
    rhs = 1/mu[-1] + sum(d/v for d,v in zip(ds, mu))
    assert 1/s[0] == rhs
    if b == 2:
        assert all(d == 1/(2*(2-p*s[k+1])) for k,(d,p) in enumerate(zip(ds,ps)))
        assert all(F(1,4) <= d <= F(1,2) for d in ds)
    return s[0]


def enumerate_binary_depth_two(p, r):
    probs = [p,p,r,r,r,r]
    return sum(prod(t if edge else 1-t for edge,t in zip(es,probs))
               for es in product((0,1), repeat=6)
               if (es[0] and (es[2] or es[3])) or (es[1] and (es[4] or es[5])))


for p in (F(1,4), F(1,2), F(3,4), F(1)):
    for r in (F(1,3), F(2,3), F(1)):
        assert enumerate_binary_depth_two(p,r) == reach(2,[p,r])
print('PASS: exact recursion vs all 64 edge configurations of the depth-two binary tree')

for b in (2,3,4):
    for ps in product((F(1,3), F(3,4), F(1)), repeat=4):
        assert telescoping(b,ps) == reach(b,ps)
print('PASS: 243 exact reciprocal-recursion identities; binary comparison constants')

for p in (F(1,2), F(3,5), F(3,4), F(1)):
    s = (2*p-1)/p**2
    assert s == 1-(1-p*s)**2
    assert reach(2,[p]*6) >= s
assert (2*F(3,4)-1)/F(3,4)**2 == F(8,9)
print('PASS: binary survival formula and 8/9 example')

for alpha in (1,2):
    ps = [F(n+1,n)**alpha/4 for n in range(1,101)]
    assert all(0 < p <= 1 for p in ps)
    assert prod(4*p for p in ps) == F(101)**alpha
print('PASS: polynomial-width examples, alpha=1 and 2')

# A noisy human signal about a fair latent bit; the AI has no extra signal.
for accuracy in (F(1,2), F(2,3), F(1)):
    joint = [[F(1,2)*(accuracy if theta == h else 1-accuracy) for theta in range(2)] for h in range(2)]
    ai_value = max(sum(row[a] for row in joint) for a in range(2))
    joint_value = sum(max(row) for row in joint)
    mean_tv = sum(sum(abs(v-F(1,4)) for v in row)/2 for row in joint)
    assert ai_value == F(1,2)
    assert joint_value == accuracy
    assert 0 <= joint_value-ai_value <= mean_tv
print('PASS: finite Bayesian example and total-variation gain bound')
print('These finite checks illustrate identities; they do not prove the infinite-limit statements or validate a cognitive model.')
