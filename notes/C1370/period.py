"""Portable rational AGM certificate, t=6 only. Replay: python3 notes/C1370/period.py.

Completing the square and setting X=x-7/4 gives
Y²=X(X²+11X/2+441/16), with omega=dX/(2Y).
The normalized quotient X'=X+11/2+(441/16)/X,
Y'=Y(1-(441/16)/X²) has equation Y'²=X'(X'-16)(X'+5)
and pulls dX'/(2Y') back to omega. The real rational kernel has
order two. The source has connected real locus, the target two components;
on identity circles the map has degree two. Thus u+=2u+'; the index-two
lattice inclusion and rhombic source lattice imply u-=2u-'. The target
root integrals give u+'=2K(5/21)/sqrt(21), u-'=2K(16/21)/sqrt(21).
K(m)=pi/(2 AGM(1,sqrt(1-m))). DW Prop 3.3(2) gives
Omega=u+ u-³/(2pi), using primitive conjugation eigenlattices.
All interval endpoints and operations below are rational; sqrt uses isqrt.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import argparse
import json
import re

GRID=10**130
def down(x): return (x.numerator*GRID//x.denominator)/Q(GRID)
def up(x): return -down(-x)
class I:
    def __init__(self,l,h=None):
        self.l=down(Q(l)); self.h=up(Q(l if h is None else h))
        assert self.l<=self.h
    def __add__(self,b):
        b=iv(b); return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self): return I(-self.h,-self.l)
    def __sub__(self,b): return self+-iv(b)
    def __mul__(self,b):
        b=iv(b); a=[x*y for x in (self.l,self.h) for y in (b.l,b.h)]
        return I(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=iv(b); assert b.l>0; return self*I(1/b.h,1/b.l)
    def sqrt(self):
        assert self.l>=0
        a=isqrt(self.l.numerator*GRID*GRID//self.l.denominator)
        b=isqrt(self.h.numerator*GRID*GRID//self.h.denominator)
        return I(Q(a,GRID),Q(b+1,GRID))
    def output(self):
        def dec(q):
            n=q.numerator*GRID//q.denominator
            return str(n//GRID)+'.'+str(n%GRID).zfill(130)
        return {'lo':dec(self.l),'hi':dec(self.h)}
def iv(x): return x if isinstance(x,I) else I(x)
def atan_inv(p):
    n=240; t=Q(1,p)
    s=sum((-1)**k*t**(2*k+1)/(2*k+1) for k in range(n))
    e=(-1)**n*t**(2*n+1)/(2*n+1)
    return I(min(s,s+e),max(s,s+e))
def agm(m):
    a,b=I(1),I(1-m).sqrt()
    for _ in range(13): a,b=(a+b)/2,(a*b).sqrt()
    assert a.h-b.l<Q(1,10**125)
    return I(b.l,a.h)
def certificate():
    # Exact completion/translation and quotient identities.
    r=Q(7,4); A=3*r+Q(1,4); B=3*r*r+r/2+Q(35,2)
    assert r**3+r*r/4+Q(35,2)*r-Q(147,4)==0
    assert (A,B)==(Q(11,2),Q(441,16))
    assert (-2*A,A*A-4*B)==(-11,-80)
    assert Q(-16)+5==-11 and Q(-16)*5==-80
    pi=16*atan_inv(5)-4*atan_inv(239)
    root=I(21).sqrt()
    plus=2*pi/(root*agm(Q(5,21)))
    minus=2*pi/(root*agm(Q(16,21)))
    omega=plus*minus*minus*minus/(2*pi)
    return {'schema':1,'case':'t6','minimal_model':[1,0,1,17,-37],
      'quotient_roots':['-5','0','16'],'agm_iterations':13,'grid_digits':130,
      'pi':pi.output(),'u_plus':plus.output(),'u_minus':minus.output(),
      'Omega_DW_n3':omega.output(),
      'convention':'Neron dx/(2y+x+1); primitive eigenperiods; u_plus*u_minus^3/(2*pi)'}
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--check',action='store_true')
    p.add_argument('--pari',type=Path,help='check numerical period agreement to 95 decimals')
    a=p.parse_args()
    path=Path(__file__).with_name('t6')/'period.json'
    data=json.dumps(certificate(),sort_keys=True,indent=2)+'\n'
    if a.check: assert path.read_text()==data
    else: path.write_text(data)
    if a.pari:
        txt=a.pari.read_text()
        assert all('Warning:' in line for line in txt.splitlines() if '***' in line)
        obj=json.loads(data)
        for key in ('u_plus','u_minus','Omega_DW_n3'):
            v=Q(re.search('^'+key+r' = ([0-9.]+)$',txt,re.M)[1])
            l,h=Q(obj[key]['lo']),Q(obj[key]['hi'])
            assert l-Q(1,10**95)<v<h+Q(1,10**95),(key,v)
        print('PARI eigenperiods and DW period agree to 95 decimal places (numerical)')
    print('t6 rational AGM period certificate '+('verified' if a.check else 'written'))
