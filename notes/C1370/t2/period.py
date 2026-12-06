"""Rational AGM certificate for BST t=2, Neron dx/(2y+x).
Complete the square Y=y+x/2, then X=x-59/4 gives
Y²=X(X²+91X/2+17689/16). The normalized real 2-isogeny
X'=X+91/2+(17689/16)/X, Y'=Y(1-(17689/16)/X²)
has target Y'²=X'(X'-112)(X'+21) and preserves the differential.
The real-kernel/index-two lattice argument gives primitive source periods
u+=4K(3/19)/sqrt(133), u-=4K(16/19)/sqrt(133).
DW Prop3.3(2), n=3: Omega=u+u-³/(2pi), with no additional factor.
Replay: python3 notes/C1370/t2/period.py --check --pari /path/to/period-only.stdout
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
    r=Q(59,4); A=3*r+Q(5,4);B=3*r*r+Q(5,2)*r+416
    assert r**3+Q(5,4)*r*r+416*r-9617==0
    assert (A,B)==(Q(91,2),Q(17689,16))
    assert (-2*A,A*A-4*B)==(-91,-2352)
    assert -112+21==-91 and -112*21==-2352
    pi=16*base.atan_inv(5)-4*base.atan_inv(239)
    root=I(133).sqrt()
    plus=2*pi/(root*base.agm(Q(3,19)))
    minus=2*pi/(root*base.agm(Q(16,19)))
    omega=plus*minus*minus*minus/(2*pi)
    assert all(v.h-v.l<Q(1,10**125) for v in (plus,minus,omega))
    return {'schema':1,'case':'t2','minimal_model':[1,1,0,416,-9617],
      'quotient_roots':['-21','0','112'],'agm_iterations':13,'grid_digits':130,
      'pi':pi.output(),'u_plus':plus.output(),'u_minus':minus.output(),
      'Omega_DW_n3':omega.output(),
      'convention':'Neron dx/(2y+x); primitive eigenperiods; u_plus*u_minus^3/(2*pi)'}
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
    print('t2 rational AGM period certificate '+('verified' if a.check else 'written'))
if __name__=='__main__':main()
