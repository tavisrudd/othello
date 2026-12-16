"""Bounded CRT and exclusive-support test, C1737."""
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from pathlib import Path
from functools import cache
import json
import sys
from flint import fmpz, fmpz_poly
from trace_test import residues

JS = (1,57,85)
KEYS = [(j,c) for j in JS for c in range(1,29)]
BITS = 840*504+10

def bound():
    x = fmpz_poly([0, 1])
    one = x**0
    f = x**3 - x**2 - 77*x + 289
    a, b, c, d = -4, -154, 1156, -7085

    @cache
    def psi(k):  # remove 2y at even indices
        if k == 1 or k == 2:
            return one
        if k == 3:
            return 3*x**4 + a*x**3 + 3*b*x**2 + 3*c*x + d
        if k == 4:
            return (2*x**6 + a*x**5 + 5*b*x**4 + 10*c*x**3 +
                    10*d*x**2 + (a*d-b*c)*x + b*d-c*c)
        m = k//2
        if k % 2 == 0:
            return psi(m)*(psi(m+2)*psi(m-1)**2-psi(m-2)*psi(m+1)**2)
        left = psi(m+2)*psi(m)**3
        right = psi(m-1)*psi(m+1)**3
        return left*(4*f)**2-right if m % 2 == 0 else left-right*(4*f)**2

    h = psi(29)
    assert h.degree()==420 and h[420]==29
    assert all(abs(h[k]) <= 29*1024**(420-k) for k in range(420))

def primes():
    q = 2**60-2**60%58+1
    for _ in range(BITS//60+3):
        while not fmpz(q).is_prime():
            q += 58
        assert 2**60 < q < 2**61
        yield q
        q += 58

def vector(q):
    base = 2
    while (r:=pow(base,(q-1)//29,q)) == 1:
        base += 1
    assert pow(r,29,q)==1
    out = []
    for s,h in residues(q,r):
        dh = h.derivative()
        for c in range(1,29):
            a = 1-c*c*s
            norm = int(h.resultant(a))
            g,z,_ = a.xgcd(h)
            assert g == 1
            trace = int(((dh*z) % h)[419])
            derivative = (2*norm*(420-trace)*pow(c,-1,q)) % q
            out.extend((norm,derivative))
    return out

def merge(left,right):
    m,u = left
    n,v = right
    t = pow(m,-1,n)
    return m*n,[a+m*((b-a)*t % n) for a,b in zip(u,v,strict=True)]

def reconstruct():
    bound()
    qs = list(primes())
    with ProcessPoolExecutor(max_workers=10) as pool:
        layer = [(fmpz(q),list(map(fmpz,v))) for q,v in zip(qs,pool.map(vector,qs,chunksize=4),strict=True)]
    qlast,check = layer.pop()
    while len(layer)>1:
        layer = [merge(layer[k],layer[k+1]) for k in range(0,len(layer)-1,2)] + (layer[-1:] if len(layer)%2 else [])
    m,vals = layer[0]
    assert m > 2**(BITS+1)
    vals = [v if 2*v<m else v-m for v in vals]
    assert all(0<abs(v)<2**BITS for v in vals)
    assert [v % qlast for v in vals]==check
    ns = dict(zip(KEYS,zip(vals[::2],vals[1::2]),strict=True))
    for j,c,q,_,v in json.loads(Path(__file__).with_name('trace_test.json').read_text()):
        assert ns[j,c][0]%q == v
    return ns

def certificate(ns):
    total = fmpz(1)
    for v,_ in ns.values():
        total *= abs(v)
    rows=[]
    for (j,c),(v,d) in ns.items():
        w = abs(v)
        g = w.gcd(total//w)
        while g>1:
            w //= g
            g = w.gcd(g)
        private = w
        g = w.gcd(d)
        while g>1:
            w //= g
            g = w.gcd(g)
        assert w.root(29)**29 != w and private.root(7)**7 != private
        rows.append(dict(j=j,c=c,bits=int(abs(v).bit_length()),
                         norm_sha256=sha256(str(v).encode()).hexdigest(),
                         derivative_sha256=sha256(str(d).encode()).hexdigest(),
                         shared=str(abs(v)//private),
                         excluded=str(private//w),
                         clean_bits=int(w.bit_length()),
                         power29=bool(w.root(29)**29==w),
                         seventh=bool(private.root(7)**7==private)))
    return json.dumps(rows,sort_keys=True,indent=1)+'\n'

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    ns = reconstruct()
    data=certificate(ns)
    if sys.argv[1:]==['--check']:
        assert data==Path(__file__).with_suffix('.json').read_text()
        print('mixed replay passed')
    elif not sys.argv[1:]:
        print(data,end='')
    else:
        raise SystemExit('expected --check or no arguments')
