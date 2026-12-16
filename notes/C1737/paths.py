"""Two-trace ideal paths. Exact norm form and deterministic endpoint screen."""
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from itertools import islice
from math import gcd
from pathlib import Path
import json
import sys
from flint import fmpz, fmpz_poly, nmod_poly
from mixed import bound, primes, merge
from functools import cache

BITS = 840*43
def residues(q, root):
    x = nmod_poly([0, 1], q)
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

    h = psi(29) * pow(29, -1, q)
    assert h.degree() == 420 and h.gcd(h.derivative()) == one
    def inv(t):
        g, z, _ = t.xgcd(h)
        assert g == one
        return z % h

    # multiples represented by (X,Y) for the point (X,y*Y)
    pts = {1: (x, one)}
    for k in range(2, 29):
        X, Y = pts[k-1]
        m = ((3*x*x-2*x-77)*inv(2*f) if k == 2 else
             (Y-one)*inv(X-x)) % h
        Z = (f*m*m+1-x-X) % h
        W = (m*(x-Z)-one) % h
        assert (W*W*f-Z**3+Z**2+77*Z-289) % h == 0
        pts[k] = Z, W
    assert pts[28] == (x, -one)
    odd = even = 0*x
    for u in range(1,29):
        k = pow(u,-5,29)
        X,Y = pts[k]
        Z,W = pts[(2*k)%29]
        r = pow(root,u,q)
        odd += (r*(Y-W)*inv(X-Z)) % h
        even += ((r-1)*(X-Z)**3) % h
    return h, (f*odd**2)%h, (even**2)%h

def form(q):
    base = 2
    while (r:=pow(base,(q-1)//29,q))==1:
        base += 1
    assert pow(r,29,q)==1
    h,d,e = residues(q,r)
    t = nmod_poly([0,1],q)
    p,b = t*0,t**0
    for k in range(421):
        v = int(h.resultant(k*e-d))
        p += (v-int(p(k)))*pow(int(b(k)),-1,q)%q*b
        b *= t-k
    h,d,e = residues(q,pow(r,3,q))
    for k in (431, -1, 997):
        assert int(p(k%q)) == int(h.resultant(k*e-d))
    return [int(p[i]) for i in range(421)]

def build():
    bound()
    qs = list(islice(primes(),BITS//60+3))
    with ProcessPoolExecutor(max_workers=10) as pool:
        layer = [(fmpz(q),list(map(fmpz,v))) for q,v in zip(qs,pool.map(form,qs,chunksize=2),strict=True)]
    qlast,check = layer.pop()
    while len(layer)>1:
        layer = [merge(layer[k],layer[k+1]) for k in range(0,len(layer)-1,2)] + (layer[-1:] if len(layer)%2 else [])
    m,vals = layer[0]
    assert m > 2**(BITS+1)
    vals = [v if 2*v<m else v-m for v in vals]
    assert all(abs(v)<2**BITS for v in vals)
    assert [v % qlast for v in vals]==check
    return vals

def shared(values):
    # Propagate the total product modulo each subtree product squared.
    levels = [values]
    while len(levels[-1])>1:
        v = levels[-1]
        levels.append([v[i]*v[i+1] for i in range(0,len(v)-1,2)] + (v[-1:] if len(v)%2 else []))
    rem = levels[-1]
    for v in reversed(levels[:-1]):
        rem = [rem[i//2] % (m*m) for i,m in enumerate(v)]
    return [m.gcd(r//m) for r,m in zip(rem,values,strict=True)]

def eval_form(coeff,a,b):
    aa,bb=fmpz(a*a),fmpz(b*b)
    value,deriv,scale=coeff[-1],fmpz(0),fmpz(1)
    for x in reversed(coeff[:-1]):
        scale *= aa
        deriv = deriv*bb+value
        value = value*bb+scale*x
    return value,2*b*deriv

def digest(x):
    return sha256(str(x).encode('ascii')).hexdigest()

def screen(coeff):
    p=fmpz_poly(coeff)
    assert p.degree()==420
    assert p.content()==2**560*29**47
    assert p(9)%13==0 and p.derivative()(9)%13!=0
    pairs=[(a,b) for a in range(1,65) for b in range(-64,65)
           if a%29 and gcd(a,b)==1 and (b-3*a)%13==0]
    assert len(pairs)==354 and len({b*pow(a,-1,29)%29 for a,b in pairs})==29
    results=[eval_form(coeff,a,b) for a,b in pairs]
    norms=[abs(v) for v,_ in results]
    gs=shared(norms)
    out=[]
    for (a,b),(v,d),g in zip(pairs,results,gs,strict=True):
        assert v and v%13==0 and d%13!=0
        assert v%29**47==0 and v%29**48
        w=abs(v)
        g = w.gcd(g*d)
        while g>1:
            w //= g
            g = w.gcd(g)
        assert w.gcd(fmpz(2*11*13*29))==1
        out.append([a,b,digest(v),digest(d),int(w.bit_length()),bool(w.root(29)**29==w)])
    return json.dumps(dict(coefficients=sha256(('\n'.join(map(str,coeff))+'\n').encode('ascii')).hexdigest(),
                           rows=out),sort_keys=True,separators=(',',':'))+'\n'

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    data=screen(build())
    if sys.argv[1:]==['--check']:
        if data != Path(__file__).with_suffix('.json').read_text():
            raise SystemExit('mismatch')
        print('path certificate verified')
    elif not sys.argv[1:]:
        print(data,end='')
    else:
        raise SystemExit('expected --check or no arguments')
