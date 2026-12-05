"""Midpoint CM diagonal controls from the local cusp origin."""
import argparse,importlib.util,sys
from pathlib import Path
from flint import acb,arb,ctx
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'stage-b-cusp-anchor'))
from run import gauge,I,midpoint_step
from direct import equianharmonic
from periods import candidate
from infinity import evaluate_columns

spec=importlib.util.spec_from_file_location('diag_control',ROOT/'stage-b-diagonal-numeric'/'run.py')
diag=importlib.util.module_from_spec(spec);spec.loader.exec_module(diag)
BASE='-115676.1410483248211094790502921290836956256421287792910121665438854752230948909871712599756288836173'


def initial(order,steps):
    coef=candidate();cusp=gauge(coef);periods=equianharmonic();v=[acb(0)]*6
    r0=acb((arb(7)-arb(27).sqrt())**(arb(1)/6));integ=acb(0)
    for j in range(steps):
        periods,v,inc=midpoint_step((r0*j/steps).mid(),(r0/steps).mid(),periods,v,cusp,order)
        integ=(integ+inc).mid()
    tate=(2*arb.pi()*I)**3;g=[q(r0)/(r0**5*tate) for q in cusp[-1]]
    cols=evaluate_columns(*periods[0],*periods[1])
    orig=[x-sum(g0*col[j] for g0,col in zip(g,cols)) for j,x in enumerate(v)]
    ps=[[x/r0 for x in periods[0]],[x*r0 for x in periods[1]]]
    return coef,ps,orig


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--digits',type=int,default=100);ap.add_argument('--order',type=int,default=70);ap.add_argument('--steps',type=int,default=60);args=ap.parse_args();ctx.dps=args.digits;ctx.cap=args.order
    coef,periods,vector=initial(args.order,args.steps);start=acb(7);startL=diag.endpoint(periods,vector)
    vals={};p=arb(27).sqrt()
    print('MIDPOINT ONLY; no propagated error')
    for sign in (1,-1):
      for bend in (3,5):
        target=sign*p*I
        ps,v,integral,n=diag.path([start,start+sign*bend*I,target],periods,vector,coef,args.order)
        delta=-2*arb.pi()*(diag.endpoint(ps,v)-startL+integral+diag.correction(target)-diag.correction(start)).imag
        value=(arb(BASE)+delta).mid();vals[(sign,bend)]=value
        print('AA CM sign=%+d bend=%d steps=%d value=%s'%(sign,bend,n,value.str(45)),flush=True)
    plus=vals[(1,3)];minus=vals[(-1,3)];bb=minus/243
    print('BB CM by opposite Fricke sheet:',bb.str(45))
    print('AA plus minus 243 BB:',(plus-243*bb).str(20))
    print('upper path variation:',(vals[(1,3)]-vals[(1,5)]).str(20))
    print('lower path variation:',(vals[(-1,3)]-vals[(-1,5)]).str(20))

if __name__=='__main__':main()
