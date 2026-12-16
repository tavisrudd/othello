"""No-monodromy path from the type-II good fibre to infinity."""
import argparse
from flint import acb,arb,ctx
from run import gauge,I,midpoint_step
from periods import candidate,cup,hodge_columns
from chen import real_lift
from infinity import regular_system,integrate,endpoint,log_supplement,evaluate_columns


def equianharmonic():
    p=arb(27).sqrt();T=arb(22);L=arb(-594);M0=64*p
    B=54*arb(-704)**3*M0*(L*L-486*L*T-19683*T*T)/1000**6
    assert B>0
    e1=acb(-B.root(3));zeta=acb(-arb(1)/2,arb(3).sqrt()/2)
    e2=e1*zeta;e3=e1*zeta.conjugate();span=(e1-e3).sqrt();m=(e2-e3)/(e1-e3)
    w1=m.elliptic_k()/span;w3=I*(1-m).elliptic_k()/span
    eta1=span*m.elliptic_e()-e1*w1;eta3=(eta1*w3-I*arb.pi()/2)/w1
    out=[[4*w1,4*w3],[-4*eta1,-4*eta3]]
    assert ((out[0][0]*out[1][1]-out[0][1]*out[1][0])-8*arb.pi()*I).contains(0)
    return out


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--digits',type=int,default=120);ap.add_argument('--order',type=int,default=100);ap.add_argument('--steps',type=int,default=60);a=ap.parse_args();ctx.dps=a.digits;ctx.cap=a.order
    coeffs=candidate();cusp=gauge(coeffs);pp=equianharmonic();v=[acb(0)]*6;r0=acb((arb(7)-arb(27).sqrt())**(arb(1)/6));total=acb(0)
    for j in range(a.steps):
       pp,v,inc=midpoint_step((r0*j/a.steps).mid(),(r0/a.steps).mid(),pp,v,cusp,a.order)
       total=(total+inc).mid()
    cp=pp;cv=v;Lc=cup(cv,real_lift(cv,hodge_columns(*cp[0])))
    p=arb(27).sqrt();corr=-14580*(2*p/(7+p)).log()+82080*(arb(1)/2).log()
    delta=-2*arb.pi()*(-Lc-total).imag+corr
    tate=(2*arb.pi()*I)**3;g=[q(r0)/(r0**5*tate) for q in cusp[-1]];cols=evaluate_columns(*cp[0],*cp[1])
    original_v=[x-sum(g0*col[j] for g0,col in zip(g,cols)) for j,x in enumerate(cv)]
    original_p=[[x/r0 for x in cp[0]],[x*r0 for x in cp[1]]]
    s=acb(1)/7;inf=regular_system(coeffs)
    ip=[[7*x for x in original_p[0]],[x/7 for x in original_p[1]]]
    cols=evaluate_columns(*ip[0],*ip[1]);ig=[q(s)/(s**5*tate) for q in inf[-1]]
    iv=[x+sum(g0*col[j] for g0,col in zip(ig,cols)) for j,x in enumerate(original_v)]
    pp,vv,jj,n=integrate([s,s+I/20,I/20,acb(0)],ip,iv,inf,a.order)
    base=-2*arb.pi()*(endpoint(ip,iv)-endpoint(pp,vv)-jj).imag+log_supplement(s)
    result=(base+delta).mid()
    print('MIDPOINT, cusp and infinity; cusp endpoint set to zero by flat shift')
    print('infinity steps',n)
    print('h_AA(7)',base.str(60))
    print('delta',delta.str(60))
    print('h_AA cusp',result.str(60))
    print('difference from candidate',(result+69984*arb(3).log()).str(60))

if __name__=='__main__':main()
