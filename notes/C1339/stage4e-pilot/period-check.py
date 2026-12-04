#!/usr/bin/env python3
"""Certified ball exclusions for the elliptic three-isogeny periods."""
from flint import acb, arb, ctx, fmpq

ctx.dps = 40
z = fmpq(-11)
w = fmpq(-729, 11)

def root_j(q):
    return (q + 27) * (q + 3)**3 / q

def axis_j(q):
    return (q + 27) * (q + 243)**3 / q**3

assert root_j(z) == axis_j(w) == fmpq(8192, 11)
assert axis_j(z) == root_j(w) == fmpq(-199794688, 1331)
axis = arb(-199794688) / 1331
root = acb(arb(8192) / 11)
lo = arb('0.131733450952141294')
hi = arb('0.131733450952141296')
assert acb(arb(1)/2, lo).modular_j().real < axis
assert acb(arb(1)/2, hi).modular_j().real > axis
# This ball contains both decimal endpoints, including rounding.
y = arb('0.131733450952141295', '1.1e-18')
tau = acb(arb(1)/2, y)
periods = [('3tau',3*tau)] + [(f'(tau+{k})/3',(tau+k)/3) for k in range(3)]
print('exact z axis = w root:', axis_j(z))
print('exact z root = w axis:', root_j(z))
print('endpoint j values bracket exact z axis: true')
print('axis modulus enclosure:',tau)
for label,t in periods:
    value=t.modular_j()
    matches=value.contains(root)
    assert matches == (label == '3tau')
    print(label,'j=',value,'contains target=',matches)
print('dual kernel z axis: a/3; dual kernel w axis: b/3')
