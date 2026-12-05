"""Type-II gauge construction and midpoint cusp potential pilot."""
import argparse
import sys
from pathlib import Path
from fractions import Fraction
from flint import acb, acb_poly, acb_series, arb, ctx
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'stage-b-periods'),str(ROOT/'stage-b-diagonal-balls')]
from periods import BRANCH_LEADING,SCALE,cup,diagnostics,hodge_columns,magnitude,system,trace_loop
from chen import I,initialize,real_lift
from infinity import moving_connection,evaluate_columns,series


def gauge(coeffs):
    r=acb_poly([0,1]); p=acb(arb(27).sqrt())
    v=2*p*r**6+r**12; u=p+r**6
    T=22+v; L=-594+5*v; M0=32*(2*p+r**6); D=T*L*M0
    aN=(-acb(1)/6)*u*(L*r**6*M0+15*T*r**6*M0+64*T*L)
    a0=D+6*aN
    # D0(0)=64 p T(0)L(0), while 6aN(0)=−64 p T(0)L(0).
    assert a0[0].contains(0)
    a=acb_poly(a0.coeffs()[1:])
    b=(acb(SCALE**2)/3)*r*u
    cN0=(-acb(27*704**2)/(3*SCALE**4))*(acb(SCALE**2)/18)*M0*(L+243*T)*u
    c=6*r**3*cN0
    pp=sum(coef*(u**2*(acb(1)/27))**i for i,coef in enumerate(coeffs))
    source=(6*acb(BRANCH_LEADING)*27**5/acb(SCALE)**5)*u*pp*T*L
    A,B,C=[series(q,5)/series(D,5) for q in (a,b,c)]
    F=series(source,5)/series(D,5)
    zero=acb(0); g5=[F[0]/5]+[zero]*5
    g3=[v/3 for v in moving_connection(g5,A[1],B[1],C[1])];g3[0]+=F[2]/3
    g1=[x+y for x,y in zip(moving_connection(g3,A[1],B[1],C[1]),moving_connection(g5,A[3],B[3],C[3]))];g1[0]+=F[4]
    G=[acb_poly([x,0,y,0,z]) for x,y,z in zip(g5,g3,g1)]
    nums=[D*(r*g.derivative()-5*g)+r*q for g,q in zip(G,moving_connection(G,a,b,c))]; nums[0]+=source
    # Formally r*g'−5g and the three recurrences cancel coefficients
    # 0,2,4; parity cancels 1,3,5.  Interval checks are only guards.
    assert all(q[k].contains(0) for q in nums for k in range(6))
    tate=(2*arb.pi()*I)**3;cup23=(8*arb.pi()*I)**5/10
    alpha=[acb_poly(q.coeffs()[6:])*(1/tate) for q in nums]
    multiplier=3*g1[2]**2*cup23/tate**2
    residue=multiplier*B[1]
    # Exact algebraic principal part, independent of interval overlap.
    b1=Fraction(-15625,39204); f0=Fraction(770301940419,6103515625)
    g12=Fraction(4,3)*f0*b1*b1
    assert g12 == Fraction(2673,100)
    assert Fraction(1536,5)*g12*g12*b1 == -87480
    def contains_fraction(x,q):
        return (x-acb(q.numerator)/q.denominator).contains(0)
    assert contains_fraction(B[1],b1) and contains_fraction(F[0],f0)
    assert contains_fraction(g1[2],g12)
    print('gauge residue:',residue.str(20),flush=True)
    print('expected residue:',(-6*14580/(2*arb.pi()*I)).str(20),flush=True)
    assert (residue+6*14580/(2*arb.pi()*I)).contains(0)
    num=multiplier*(acb_poly(b.coeffs()[1:])-B[1]*D)
    # B[1] is the constant coefficient of b/r/D, so this coefficient
    # vanishes identically before interval evaluation.
    assert num[0].contains(0)
    U=acb_poly(num.coeffs()[1:])
    return D,(a,b,c),alpha,U,G


def midpoint_step(start,step,periods,vec,data,order):
    D,C,alpha,U,_=data;coord=acb_poly([start,step])
    from infinity import shift
    den=shift(D,coord);a,b,c=[step*shift(q,coord) for q in C]
    values=[[[v] for v in row] for row in periods]
    for n in range(order-1):
      for j in range(2):
        v,w=values[0][j],values[1][j]
        top=sum(a[k]*v[n-k]+b[k]*w[n-k] for k in range(min(n,max(len(a),len(b))-1)+1))
        bot=sum(c[k]*v[n-k]-a[k]*w[n-k] for k in range(min(n,max(len(a),len(c))-1)+1))
        for k in range(1,min(n,len(den)-1)+1):
          top-=den[k]*(n-k+1)*v[n-k+1];bot-=den[k]*(n-k+1)*w[n-k+1]
        v.append(top/((n+1)*den[0]));w.append(bot/((n+1)*den[0]))
    ps=[[acb_series(v,prec=order) for v in row] for row in values]
    cols=evaluate_columns(*ps[0],*ps[1]); denom=series(den,order)
    aa=[series(step*shift(q,coord),order) for q in alpha]
    derivative=[sum(a0*col[j] for a0,col in zip(aa,cols))/denom for j in range(6)]
    prim=[d.integral()+v for d,v in zip(derivative,vec)]
    integrand=cup(prim,derivative)-series(step*shift(U,coord),order)/denom
    return ([[sum(v.coeffs()).mid() for v in row] for row in ps],
            [sum(v.coeffs()).mid() for v in prim],
            sum(v/(k+1) for k,v in enumerate(integrand.coeffs())).mid())


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--digits',type=int,default=120);ap.add_argument('--order',type=int,default=255);ap.add_argument('--step-order',type=int,default=60);ap.add_argument('--steps',type=int,default=40);a=ap.parse_args()
    ctx.dps=a.digits;ctx.cap=a.order;mp.mp.dps=a.digits-10
    loops=[trace_loop(p,n,a.order) for p,n in [(acb(5),2),(acb(27),4),(acb(arb(729)/5),10)]]
    coeffs,initial=diagnostics(*system(loops));data=gauge(coeffs)
    periods,vecs=initialize(coeffs,initial,a.order);v=vecs[0]
    r0=acb((arb(7)-arb(27).sqrt())**(arb(1)/6));TATE=(2*arb.pi()*I)**3
    periods=[[r0*x for x in periods[0]],[x/r0 for x in periods[1]]]
    columns=evaluate_columns(*periods[0],*periods[1]);gg=[poly(r0)/(r0**5*TATE) for poly in data[-1]]
    v=[x+sum(g*col[j] for g,col in zip(gg,columns)) for j,x in enumerate(v)]
    periods=[[q.mid() for q in row] for row in periods];v=[q.mid() for q in v]
    def endpoint(p,v):return cup(v,real_lift(v,hodge_columns(*p[0])))
    start=endpoint(periods,v);total=acb(0)
    for j in range(a.steps):
        x=r0*(a.steps-j)/a.steps;step=-r0/a.steps
        periods,v,inc=midpoint_step(x.mid(),step.mid(),periods,v,data,a.step_order);total=(total+inc).mid()
    end=endpoint(periods,v);p=arb(27).sqrt()
    logcorrection=-14580*(2*p/(7+p)).log()+82080*(arb(1)/2).log()
    delta=(-2*arb.pi()*(end-start+total).imag+logcorrection).mid()
    base=arb('-115676.141048324821109479')
    print('MIDPOINT ONLY; no certified error bound')
    print('steps',a.steps,'delta h',delta.str(25))
    print('h_AA at cusp',(base+delta).str(25))

if __name__=='__main__':main()
