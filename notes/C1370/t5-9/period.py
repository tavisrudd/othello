"""Rational rectangular-period certificate for BST t=5/9, Neron dx/(2y).
The cubic factors as (x-43)(x²+44x-1340), with real roots
43, -22+4sqrt(114), -22-4sqrt(114). Set D=65+4sqrt(114)
and m=8sqrt(114)/D. Direct real-root integrals give primitive eigenperiods
u+=2K(m)/sqrt(D), u-=2K(1-m)/sqrt(D). The lattice is rectangular:
its real and imaginary primitive generators form an integral basis.
DW Prop3.3(1), n=3: Omega=2*u+*u-³/(2pi)=u+*u-³/pi.
The factor two is essential and differs from the negative-discriminant branch.
Replay: python3 notes/C1370/t5-9/period.py --check --pari notes/C1370/t5-9/period-pari.out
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
def agm_interval(m):
    a,b=I(1),(I(1)-m).sqrt()
    for _ in range(13):a,b=(a+b)/2,(a*b).sqrt()
    assert a.h-b.l<Q(1,10**125)
    return I(b.l,a.h)
def certificate():
    assert 44-43==1 and -1340-43*44==-3232 and 43*1340==57620
    assert 44**2+4*1340==16*4*114
    assert 65**2>16*114
    pi=16*base.atan_inv(5)-4*base.atan_inv(239)
    rad=I(114).sqrt(); D=65+4*rad; m=8*rad/D
    assert 0<m.l<m.h<1
    root=D.sqrt()
    plus=pi/(root*agm_interval(m))
    minus=pi/(root*agm_interval(I(1)-m))
    omega=plus*minus*minus*minus/pi
    assert all(v.h-v.l<Q(1,10**125) for v in (plus,minus,omega))
    return {'schema':1,'case':'t5-9','minimal_model':[0,1,0,-3232,57620],
      'cubic_roots':['-22-4*sqrt(114)','-22+4*sqrt(114)','43'],
      'discriminant_sign':1,'period_lattice':'rectangular','DW_multiplier':2,
      'agm_iterations':13,'grid_digits':130,'m':m.output(),
      'pi':pi.output(),'u_plus':plus.output(),'u_minus':minus.output(),
      'Omega_DW_n3':omega.output(),
      'convention':'Neron dx/(2y); primitive rectangular eigenperiods; 2*u_plus*u_minus^3/(2*pi)'}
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
    print('t5-9 rational AGM period certificate '+('verified' if a.check else 'written'))
if __name__=='__main__':main()
