"""Portable rational AGM certificate for BST t=4/3, Neron dx/(2y).

Set X=x-7. Then y²=X(X²+22X+169). The normalized real
2-isogeny X'=X+22+169/X, y'=y(1-169/X²) has target
y'²=X'(X'-48)(X'+4), and pulls back dX'/(2y') to dX/(2y).
The rational real kernel and connected source/two-component target give
u+=2u+'; lattice index two gives u-=2u-'. Thus
u+=4K(1/13)/sqrt(52), u-=4K(12/13)/sqrt(52).
Primitive conjugation eigenperiods and DW Prop3.3(2), n=3, give
Omega=u+u-³/(2pi). The negative-discriminant index is already included.
Replay: python3 notes/C1370/t4-3/period.py --check --pari notes/C1370/t4-3/pari.out
"""
import argparse
import importlib.util
import json
from pathlib import Path
import re
import sys
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('c1370_rational_period',HERE.parent/'period.py')
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
Q,I=base.Q,base.I
def certificate():
    r=Q(7); A=3*r+1;B=3*r*r+2*r+8
    assert r**3+r*r+8*r-448==0
    assert (A,B)==(22,169)
    assert (-2*A,A*A-4*B)==(-44,-192)
    assert -48+4==-44 and -48*4==-192
    pi=16*base.atan_inv(5)-4*base.atan_inv(239)
    root=I(52).sqrt()
    plus=2*pi/(root*base.agm(Q(1,13)))
    minus=2*pi/(root*base.agm(Q(12,13)))
    omega=plus*minus*minus*minus/(2*pi)
    assert all(v.h-v.l<Q(1,10**125) for v in (plus,minus,omega))
    return {'schema':1,'case':'t4-3','minimal_model':[0,1,0,8,-448],
      'quotient_roots':['-4','0','48'],'agm_iterations':13,'grid_digits':130,
      'pi':pi.output(),'u_plus':plus.output(),'u_minus':minus.output(),
      'Omega_DW_n3':omega.output(),
      'convention':'Neron dx/(2y); primitive eigenperiods; u_plus*u_minus^3/(2*pi)'}
def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');p.add_argument('--pari',type=Path);a=p.parse_args()
    obj=certificate(); data=json.dumps(obj,sort_keys=True,indent=2)+'\n';path=HERE/'period.json'
    if a.check: assert path.read_text()==data
    else: path.write_text(data)
    if a.pari:
        txt=a.pari.read_text();assert all('Warning:' in line for line in txt.splitlines() if '***' in line)
        for key in ('u_plus','u_minus','Omega_DW_n3'):
            v=Q(re.search('^'+key+r' = ([0-9.]+)$',txt,re.M)[1]); l,h=Q(obj[key]['lo']),Q(obj[key]['hi'])
            assert l-Q(1,10**95)<v<h+Q(1,10**95),(key,v)
        print('PARI eigenperiods and DW period agree to 95 decimal places (numerical)')
    print('t4-3 rational AGM period certificate '+('verified' if a.check else 'written'))
if __name__=='__main__':main()
