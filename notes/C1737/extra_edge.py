"""Degree-one obstruction at a third local direction of the chord paths."""
import paths
from paths import (fmpz, bound, primes, merge, residues, digest, eval_form,
                   json, Path, islice, ProcessPoolExecutor, sys)

BITS=840*216+10

def spec(q,twist=1):
    base=2
    while (r:=pow(base,(q-1)//29,q))==1:
        base+=1
    h,d,e=residues(q,pow(r,twist,q))
    # x = D^7 + 3*E*D^6 + 13*E^5. Pair the signs of D.
    even=(3*d**3+13*e**2)%h
    a=(e*even**2-d**7)%h
    g,z,_=a.xgcd(h)
    assert g==1
    v=int(h.resultant(a))
    # Differentiate with respect to the coefficient of E^5.
    # The paired polynomial has derivative 2 E^6 even.
    da=(2*e**3*even)%h
    u=int((da*z*h.derivative()%h)[419])
    return [v,v*u%q]

def reconstruct():
    bound()
    qs=list(islice(primes(),BITS//60+3))
    with ProcessPoolExecutor(max_workers=10) as pool:
        layer=[(fmpz(q),list(map(fmpz,v))) for q,v in zip(qs,pool.map(spec,qs,chunksize=3),strict=True)]
    qlast,check=layer.pop()
    assert spec(qs[0],3)==layer[0][1] and spec(qs[-1],3)==check
    while len(layer)>1:
        layer=[merge(layer[k],layer[k+1]) for k in range(0,len(layer)-1,2)]+(layer[-1:] if len(layer)%2 else [])
    m,v=layer[0]
    assert m>2**(BITS+1)
    v=[a if 2*a<m else a-m for a in v]
    assert all(0<abs(a)<2**BITS for a in v)
    assert [a%qlast for a in v]==check
    return v

def certify(v,d,coeff):
    first=json.loads(Path(__file__).with_name('paths.json').read_text())
    assert json.loads(paths.screen(coeff))==first
    w=abs(v)
    assert w%29**329==0 and w%29**330 and w%13==0
    for a,b,*_ in first['rows']:
        n,_=eval_form(coeff,a,b)
        g=w.gcd(n)
        while g>1:
            w//=g
            g=w.gcd(g)
    g=w.gcd(d)
    while g>1:
        w//=g
        g=w.gcd(g)
    assert w.gcd(fmpz(2*11*13*29))==1 and w.root(29)**29!=w
    return json.dumps(dict(bits=int(abs(v).bit_length()),derivative=digest(d),norm=digest(v),
                           clean_bits=int(w.bit_length()),power29=False),sort_keys=True)+'\n'

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    data=certify(*reconstruct(),paths.build())
    if sys.argv[1:]==['--check']:
        if data!=Path(__file__).with_suffix('.json').read_text():
            raise SystemExit('mismatch')
        print('extra edge passed')
    elif not sys.argv[1:]:
        print(data,end='')
    else:
        raise SystemExit('expected --check or no arguments')
