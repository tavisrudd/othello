"""Check the supplied basis via tripling, without constructing an eigenparameter."""
import json
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from flint import nmod_poly as P, nmod_mat as Mat
from even import basis, psi, g

n = 420
f = psi(29)
assert f*psi(3)==psi(17)*psi(15)*psi(13)**2-(4*g)**2*psi(14)*psi(12)*psi(16)**2
depths = [0]*14+[3*k for k in range(1,15) for _ in range(29)]
D = [2**int(Fraction(4*j,3))*11**(sum(depths[:j])//29) for j in range(n)]
u = P([0,1],29)
mod = u**n

def reverse(h,k):
    return P([int(h[k-j])%29 for j in range(k+1)],29)

# x(3R)=x(R)-4g(R) (psi_4/(2y))(R)/psi_3(R)^2.
a = reverse(psi(3),4)**2
b = a-4*reverse(g,3)*reverse(psi(4),6)
phi = u*a*b.inverse_series_trunc(n)%mod
assert phi[1]==9 and len({pow(9,i,29) for i in range(14)})==14
v = u
for _ in range(14):
    v = v.compose_mod(phi,mod)
assert v==u
v = P([1],29)
action = []
for i in range(1,n):
    v = v*phi%mod
    action.append([int(v[j]) for j in range(1,n)])

# Decode every surviving coefficient by triangular elimination in characteristic zero.
piv = [i for i in range(1,n) if i+15*((10*i)%28)>=n]
rows = []
digest = sha256()
bits = 0
for i,(h,d) in enumerate(basis()):
    digest.update(('%d:%s\n'%(d,','.join(str(h[j]) for j in range(h.degree()+1)))).encode())
    bits = max(bits,max(abs(int(t)).bit_length() for t in h))
    if i==0:
        assert h==1 and d==1
        continue
    assert h.degree()==n-i and d==D[n-i]*(29 if i in piv else 1)
    # Multiply h by X^i. Successive high terms determine the quotients.
    rem = h.left_shift(i)
    r = [0]*(n-1)
    for l in range(i,n):
        if not rem[n+i-l]:
            continue
        scale = D[n-i]//D[n-l]
        assert D[n-i]==scale*D[n-l]
        c,t = divmod(int(rem[n+i-l]),29*scale)
        assert t==0 and -14<=c<=14
        r[l-1] = c
        rem -= c*scale*f.right_shift(l).left_shift(i)
    assert rem==0 and r[i-1]==1
    if i in piv:
        assert sum(abs(r[k-1]) for k in piv)==1
        rows.append(r)
    else:
        assert sum(map(abs,r))==1
assert i==419 and len(rows)==len(piv)==195
C = [[x*pow(D[n-j],-1,29)%29 for j,x in enumerate(r,1)] for r in rows]
A = Mat(C,29)
assert A.rank()==195 and Mat(C+(A*Mat(action,29)).tolist(),29).rank()==195
expected = json.loads(Path(__file__).with_name('even.json').read_text())
assert expected==dict(degree=i+1,pivot_count=len(rows),pivot_sum=sum(piv),
    max_numerator_bits=bits,nonzero=sum(x!=0 for r in rows for x in r),
    basis_sha256=digest.hexdigest(),
    rows_sha256=sha256(bytes(14+x for r in rows for x in r)).hexdigest())
print('420 rows decoded, tripling-stable rank 195, both hashes verified')
