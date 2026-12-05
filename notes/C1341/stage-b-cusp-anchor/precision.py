"""Exact-source high-precision midpoint and bounded S-unit relation search."""
import argparse
from flint import acb, arb, arb_mat, ctx
import mpmath as mp
from run import gauge,I,midpoint_step
from periods import candidate,system,trace_loop,hodge_columns,cup
from chen import real_lift
from infinity import regular_system,initialize,integrate,endpoint,log_supplement,evaluate_columns


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--digits',type=int,default=200);ap.add_argument('--order',type=int,default=400);ap.add_argument('--step-order',type=int,default=150);ap.add_argument('--steps',type=int,default=48);a=ap.parse_args()
    ctx.dps=a.digits;ctx.cap=a.order;mp.mp.dps=a.digits-15
    loops=[trace_loop(p,n,a.order) for p,n in [(acb(5),2),(acb(27),4),(acb(arb(729)/5),10)]]
    matrix,_,rhs=system(loops);A=arb_mat([row[8:] for row in matrix]);b=arb_mat([[x] for x in rhs]);AT=A.transpose();sol=(AT*A).solve(AT*b)
    coeffs=candidate();initial=[-sol[i,0] for i in range(6)]
    infinity=regular_system(coeffs);periods,vector=initialize(coeffs,initial,a.order,infinity)
    s=acb(1)/7;offset=I/20;ip,iv,ij,steps=integrate([s,s+offset,offset,acb(0)],periods,vector,infinity,a.step_order)
    base=-2*arb.pi()*(endpoint(periods,vector)-endpoint(ip,iv)-ij).imag+log_supplement(s)
    print('infinity based value:',base.str(65),flush=True)
    # Recover original v and original period frame from the initialized infinity gauge.
    original_periods=[[x/7 for x in periods[0]],[x*7 for x in periods[1]]]
    cols=evaluate_columns(*periods[0],*periods[1]);tate=(2*arb.pi()*I)**3
    g=[q(s)/(s**5*tate) for q in infinity[-1]]
    original_v=[x-sum(g0*col[j] for g0,col in zip(g,cols)) for j,x in enumerate(vector)]
    data=gauge(coeffs);r0=acb((arb(7)-arb(27).sqrt())**(arb(1)/6))
    cps=[[r0*x for x in original_periods[0]],[x/r0 for x in original_periods[1]]]
    columns=evaluate_columns(*cps[0],*cps[1]);gg=[q(r0)/(r0**5*tate) for q in data[-1]]
    cv=[x+sum(g0*col[j] for g0,col in zip(gg,columns)) for j,x in enumerate(original_v)]
    cps=[[v.mid() for v in row] for row in cps];cv=[v.mid() for v in cv]
    endpt=lambda p,v:cup(v,real_lift(v,hodge_columns(*p[0])))
    L0=endpt(cps,cv);total=acb(0)
    for j in range(a.steps):
        r=r0*(a.steps-j)/a.steps;step=-r0/a.steps
        cps,cv,inc=midpoint_step(r.mid(),step.mid(),cps,cv,data,a.step_order);total=(total+inc).mid()
    p=arb(27).sqrt();corr=-14580*(2*p/(7+p)).log()+82080*(arb(1)/2).log()
    value=(base-2*arb.pi()*(endpt(cps,cv)-L0+total).imag+corr).mid()
    logc=-7680*value
    print('MIDPOINT ONLY; no propagated error')
    print('AA cusp:',value.str(65));print('log|c|:',logc.str(65))
    mp.mp.dps=min(60,a.digits//2)
    vv=mp.mpf(logc.mid().str(80,radius=False))
    for cap in (10**8,10**10,10**12):
      rel=mp.pslq(mp.matrix([vv,mp.log(2),mp.log(3),mp.log(5)]),tol=mp.mpf('1e-48'),maxcoeff=cap,maxsteps=10000)
      print('heuristic PSLQ coefficient cap',cap,':',rel)

if __name__=='__main__':main()
