"""C1737. Minimal homogeneous lifts at 71. Input is the paths.py binary norm."""
from hashlib import sha256
from pathlib import Path
import json, sys
from flint import fmpz, fmpz_poly as Z, nmod_poly as P, fmpz_mat
from paths import shared, digest
from tri import strip

def read(path):
    raw = Path(path).read_bytes()
    assert sha256(raw).hexdigest() == json.loads(Path('paths.json').read_text())['coefficients']
    c = list(map(fmpz, raw.decode('ascii').split()))
    assert len(c) == 421
    t = Z([0,1])
    return Z(c)(t*t)

def shapes(F,q):
    p = P([int(x%q) for x in F],q)
    factors = p.factor()[1]
    assert p.degree()==840 and all(e==1 for h,e in factors)
    n = 14 if q==71 else 28
    assert sorted(h.degree() for h,e in factors)==[n//2]*(56//n)+[n]*(812//n)
    return sorted(tuple((int(c)+q//2)%q-q//2 for c in h) for h,e in factors if h.degree()==n)

def test(F,g):
    h=Z(list(g))
    r=F%h
    N=h.resultant(r)
    # The upper left minor of multiplication by r in Z[X]/h.
    rows=[]
    for _ in range(13):
        rows.append([r[i] for i in range(13)])
        r=r.left_shift(1)%h
    minor=fmpz_mat(rows).det()
    aux=h.resultant(F.derivative()%h)
    assert N%71==0
    return N,minor,aux

def opposite(h):
    return tuple((-1)**i*c for i,c in enumerate(h))

def label(g):
    a,b,c=-g[13],g[12],-g[11]
    return (c-a*b+10*a**3)%29

def lifts(F):
    hs=shapes(F,71)
    assert all(opposite(h) in hs for h in hs)
    assert sum(opposite(h)==h for h in hs)==2
    for h in hs:
        if h<opposite(h):
            assert label(h)
            yield h

def old(F):
    result=fmpz(1)
    from paths import eval_form
    coeff=list(F)[::2]
    for a,b,check,*_ in json.loads(Path("paths.json").read_text())["rows"]:
        v,_=eval_form(coeff,a,b)
        assert digest(v)==check
        result*=abs(v)
    return result

def certificate(F):
    shapes(F,971)
    gs=list(lifts(F))
    assert len(gs)==28
    vals=[test(F,g) for g in gs]
    ns=[abs(v[0]) for v in vals]
    bad=2*11*29*71*971*F[840]
    previous=old(F)
    rows=[]
    for g,(n,m,a),common in zip(gs,vals,shared(ns),strict=True):
        assert n%71**14==0 and n%71**15
        w=strip(n,bad*m*a*common*previous.gcd(n))
        assert w.root(29)**29!=w
        rows.append([g,label(g),digest(n),w.bit_length(),digest(w)])
    return json.dumps(rows,separators=(',',':'))+'\n'

if __name__=='__main__':
    out=certificate(read(sys.argv[1]))
    if sys.argv[2:]==['--check']:
        assert out==Path('detector.json').read_text()
        print('verified 28 opposite pairs')
    else:
        print(out,end='')
