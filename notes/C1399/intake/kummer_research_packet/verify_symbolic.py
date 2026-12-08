#!/usr/bin/env python3
"""Optional SymPy cross-check: exact rational identities and integer resultants."""
import json
from pathlib import Path
import sympy as s

OUT = Path(__file__).resolve().parent/'results'


def main():
    t,u = s.symbols('t u')
    def g(t,u):
        return u**3-(t**3+36*t**2+270*t)*u**2-(729*t**2+26244*t)*u-531441*t
    J1=(t+27)*(t+243)**3/t**3
    J3=(t+27)*(t+3)**3/t
    assert s.cancel(J1.subs(t,729/t)-J3)==0
    assert s.cancel((u+27)*(u+243)**3-J3*u**3-(u-729/t)*g(t,u))==0
    assert s.cancel(g(729/u,729/t)-3**18*g(t,u)/(t**3*u**3))==0
    assert s.cancel(J1-1728-(t*t-486*t-19683)**2/t**3)==0
    assert s.cancel(J3-1728-(t*t+18*t-27)**2/t)==0
    assert s.cancel(s.diff(J1,t)-(t+243)**2*(t*t-486*t-19683)/t**4)==0
    assert s.cancel(s.diff(J3,t)-3*(t+3)**2*(t*t+18*t-27)/t**2)==0
    assert J1.subs(t,-s.Rational(729,11))==s.Rational(8192,11)
    assert 16*s.discriminant(t**3-t**2+3*t+1,t)==-2816
    assert (3*t**4-4*t**3+18*t*t+12*t-13).subs(t,-1)==0
    def points(p):
        return 1+sum(sum((y*y-x**3+x*x-3*x-1)%p==0 for y in range(p)) for x in range(p))
    assert points(7)==10 and points(13)==18
    assert [x for x in range(13) if (3*x**4-4*x**3+18*x*x+12*x-13)%13==0]==[0,5,6,12]
    print('PASS exact modular, reciprocal, derivative, model and Borel-input identities')
    forward=[s.Poly(11*t+729,t)]
    backward=[s.Poly(5*t-729,t)]
    for family in (forward,backward):
        for _ in range(3):
            h=s.Poly(s.resultant(family[-1].as_expr(),g(t,u),t),u).primitive()[1]
            family.append(s.Poly(h.as_expr().subs(u,t),t))
    primes=(17,43,107,7057,479533)
    norms=json.loads((OUT/'norm_certificate.json').read_text())
    rows=[]
    for n in range(1,7):
        a,b=n//2,n-n//2
        B=backward[b]
        C=s.Poly.from_list([int(c)*729**i for i,c in enumerate(B.all_coeffs()[::-1])],t).primitive()[1]
        assert all(int(forward[a].LC())%p and int(C.LC())%p for p in primes)
        R=abs(int(s.resultant(forward[a],C,t)))
        assert R
        vals={}
        for p in primes:
            v=0;z=R
            while z%p==0:
                z//=p;v+=1
            vals[p]=v
            status=norms[str(p)]['details'][n-1]['status']
            assert status==('absent' if v==0 else 'one' if v==1 else 'higher')
        rows.append({'depth':n,'exact_resultant_decimal':str(R) if R.bit_length()<12000 else None,
                     'exact_resultant_hex':hex(R),'bit_length':R.bit_length(),'valuations':vals})
        print('depth',n,'resultant bits',R.bit_length(),'valuations',vals)
    (OUT/'exact_resultants.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('PASS exact integer resultant valuations agree with modular and walk methods.')


if __name__=='__main__':
    main()
