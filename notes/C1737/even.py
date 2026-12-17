"""Integral basis data for the degree-420 half-trace field. See even.org."""
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
import sys
from flint import fmpz_poly as Z, nmod_poly as P, nmod_mat as Mat

p, n = 29, 420
X = Z([19, 1])
g = X**3-X**2-77*X+289

@cache
def psi(k):
    # Divide by 2y at even indices. The argument is x = 19 + X.
    if k in (1, 2):
        return Z([1])
    a, b, c, d = -4, -154, 1156, -7085
    if k == 3:
        return 3*X**4+a*X**3+3*b*X**2+3*c*X+d
    if k == 4:
        return 2*X**6+a*X**5+5*b*X**4+10*c*X**3+10*d*X**2+(a*d-b*c)*X+b*d-c*c
    m = k//2
    if k%2 == 0:
        return psi(m)*(psi(m+2)*psi(m-1)**2-psi(m-2)*psi(m+1)**2)
    left = psi(m+2)*psi(m)**3
    right = psi(m-1)*psi(m+1)**3
    return left*(4*g)**2-right if m%2 == 0 else left-right*(4*g)**2

def divisor(j):
    k, l = divmod(j-14, 29) if j >= 14 else (-1,0)
    k += 1
    return 2**(4*j//3)*11**(3*k*(k-1)//2+3*k*l//29)

@cache
def point_data():
    f = psi(29)
    assert f.degree()==n and f[n]==29 and f[0]%29 and all(f[i]%29==0 for i in range(1,n))
    # b_0=1, b_j=(polynomial part of psi29/Z^(420-j))/divisor(j), j>0.
    den = 1
    for j in range(n):
        den *= divisor(j)
    # Change from monomials has determinant 29^419/den.
    # Nonmonic polynomial discriminant = root discriminant times 29^838.
    assert abs(f.discriminant()) == den**2 * 2**280 * 11**392 * 29**419
    return f

def doubling():
    u = P([0,1],p)
    t = 1+19*u
    h = t**3-t**2*u-77*t*u**2+289*u**3
    den = (3*t**2-2*t*u-77*u**2)**2 - 4*h*(18*u+2*t)
    return (4*u*h*den.inverse_series_trunc(n)) % (u**n)

@cache
def correction():
    u = P([0,1],p)
    mod = u**n
    phi = doubling()
    v = u
    T = P([],p)
    for a in range(14):
        T += pow(4,-a,p)*v
        v = v.compose_mod(phi,mod)
    T *= pow(14,-1,p)
    assert v==u and T[1]==1 and T.compose_mod(phi,mod)==4*T
    rows = []
    powers = []
    v = P([1],p)
    for s in range(1,n):
        v = (v*T)%mod
        if 2*s + 30*(10*s%28) >= 840:
            powers.append(s)
            rows.append([int(v[i])*divisor(n-i)%p for i in range(1,n)])
    mat, rank = Mat(rows,p).rref()
    assert rank==len(powers)==195
    red = [[(int(mat[i,j])+14)%p-14 for j in range(n-1)] for i in range(rank)]
    assert [next(j+1 for j,c in enumerate(row) if c) for row in red]==powers
    return powers, red

def basis():
    """Return all rows before Fourier transport as (numerator in x−19, denominator)."""
    f = point_data()
    powers, red = correction()
    piv = dict(zip(powers,red))
    q = [Z([1])]+[Z([f[n-j+i] for i in range(j+1)]) for j in range(1,n)]
    yield q[0],1
    for i in range(1,n):
        j = n-i
        if i not in piv:
            yield q[j],divisor(j)
            continue
        # All later terms have dividing denominators.
        a = sum(c*(divisor(j)//divisor(n-l))*q[n-l]
                for l,c in enumerate(piv[i],1) if c)
        yield a,29*divisor(j)

def record():
    point_data()
    powers, red = correction()
    digest = sha256()
    bits = 0
    count = 0
    for a,d in basis():
        count += 1
        bits = max(bits,*(int(abs(c)).bit_length() for c in a))
        digest.update((str(d)+':' + ','.join(map(str,a))+'\n').encode('ascii'))
    assert count==n
    return dict(degree=count, pivot_count=len(powers), pivot_sum=sum(powers),
                nonzero=sum(bool(c) for row in red for c in row),
                max_numerator_bits=bits,
                rows_sha256=sha256(bytes(c+14 for row in red for c in row)).hexdigest(),
                basis_sha256=digest.hexdigest())

if __name__ == '__main__':
    out=json.dumps(record(),sort_keys=True,indent=2)+'\n'
    if sys.argv[1:]==['--check']:
        assert out==Path(__file__).with_suffix('.json').read_text()
    else:
        print(out,end='')
