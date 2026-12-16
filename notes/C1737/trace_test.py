"""Exact seventh-power obstructions for the C1737 trace units."""
import json
from functools import cache
from math import isqrt
from pathlib import Path
import sys
from flint import nmod_poly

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
    for j in (1, 57, 85):
        value = 0*x
        for u in range(1,29):
            X, Y = pts[pow(u,-5,29)]
            scalar = pow(pow(root,u,q)-1,3,q)
            value += (scalar*X.pow_mod((87-j)//2,h)*Y) % h
        yield (f*value*value) % h, h

def certificate():
    remaining = {(j,c) for j in (1,57,85) for c in range(1,29)}
    rows = []
    for q in range(407, 100000, 406):
        if any(q % d == 0 for d in range(2,isqrt(q)+1)):
            continue
        root = next(t for t in range(2,q) if pow(t,29,q)==1)
        vals = list(residues(q,root))
        # Replay all norm entries with a different primitive root.
        def norms(vs):
            return [h.resultant(1-c*c*v) for v,h in vs for c in range(1,29)]
        assert norms(vals) == norms(residues(q,pow(root,3,q)))
        for j,(square,h) in zip((1,57,85),vals):
            for c in range(1,29):
                if (j,c) not in remaining:
                    continue
                norm = int(h.resultant(1-(c*c)*square))
                if pow(norm,(q-1)//7,q) not in (0,1):
                    rows.append([j,c,q,root,norm])
                    remaining.remove((j,c))
        if not remaining:
            break
    assert not remaining
    return json.dumps(sorted(rows),separators=(',',':'))+'\n'

if __name__ == '__main__':
    data = certificate()
    if sys.argv[1:] == ['--check']:
        if data != Path(__file__).with_suffix('.json').read_text():
            raise SystemExit("certificate mismatch")
        print('84 modular obstructions verified')
    elif not sys.argv[1:]:
        print(data,end='')
    else:
        raise SystemExit("expected --check or no arguments")
