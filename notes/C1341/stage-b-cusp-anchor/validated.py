"""Enclose the type-II cusp anchor in a regularized local frame."""
import argparse
from flint import acb, acb_poly, acb_series, arb, ctx
import mpmath as mp
from run import gauge,ROOT,I
from periods import add_error,BRANCH_LEADING,SCALE,cup,diagnostics,hodge_columns,magnitude,poly_bound,system,trace_loop
from chen import initialize,real_lift,enclosure_radius
from infinity import shift,series,evaluate_columns


def advance(start, step, periods, vector, data, order, radius=2):
    assert 2 <= radius <= 4
    D,C,alpha,U,_=data; coordinate=acb_poly([start,step]);den=shift(D,coordinate)
    lower=den[0].abs_lower()-sum(magnitude(den[k])*radius**k for k in range(1,len(den)))
    assert lower>0, 'Taylor disc denominator bound failed'
    a,b,c=[step*shift(q,coordinate) for q in C]
    rows=[[[entry] for entry in row] for row in periods]
    for n in range(order-1):
      for j in range(2):
        v,w=rows[0][j],rows[1][j]
        top=sum(a[k]*v[n-k]+b[k]*w[n-k] for k in range(min(n,max(len(a),len(b))-1)+1))
        bot=sum(c[k]*v[n-k]-a[k]*w[n-k] for k in range(min(n,max(len(a),len(c))-1)+1))
        for k in range(1,min(n,len(den)-1)+1):
          top-=den[k]*(n-k+1)*v[n-k+1];bot-=den[k]*(n-k+1)*w[n-k+1]
        v.append(top/((n+1)*den[0]));w.append(bot/((n+1)*den[0]))
    ps=[[acb_series(v,prec=order) for v in row] for row in rows]
    columns=evaluate_columns(*ps[0],*ps[1]);ds=series(den,order)
    aa=[series(step*shift(q,coordinate),order) for q in alpha]
    derivative=[sum(src*col[j] for src,col in zip(aa,columns))/ds for j in range(6)]
    primitive=[d.integral()+v for d,v in zip(derivative,vector)]
    integrand=cup(primitive,derivative)-series(step*shift(U,coordinate),order)/ds
    gm=max((poly_bound(a,radius)+poly_bound(b,radius)).upper(),(poly_bound(c,radius)+poly_bound(a,radius)).upper())/lower
    growth=gm.exp(); P=max(magnitude(v) for row in periods for v in row)*(radius*gm).exp()
    f=sum(poly_bound(step*shift(q,coordinate),radius) for q in alpha if len(q))/lower
    ub=poly_bound(step*shift(U,coordinate),radius)/lower
    d=f*P**5; v=max(magnitude(x) for x in vector)+radius*d
    jb=32*v*d+ub;tail=2*arb(radius)**(-order)
    pp=[[add_error(sum(v.coeffs()),P*tail) for v in row] for row in ps]
    vv=[add_error(sum(v.coeffs()),4*d*tail) for v in primitive]
    ii=add_error(sum(q/(j+1) for j,q in enumerate(integrand.coeffs())),jb*tail)
    return pp,vv,ii,(P,d,f,growth)


def integrate(periods,vector,data,r0,steps,order):
    ep=max(enclosure_radius(v) for row in periods for v in row);ev=max(enclosure_radius(v) for v in vector);ej=arb(0)
    periods=[[v.mid() for v in row] for row in periods];vector=[v.mid() for v in vector];total=acb(0)
    for j in range(steps):
      start=r0*(steps-j)/steps;step=-r0/steps
      pp,vv,inc,(P,d,f,growth)=advance(start,step,periods,vector,data,order)
      ep=ep*growth;ed=5*f*(P+ep)**4*ep;ev=ev+ed
      v=max(magnitude(x) for x in vector)+d
      ej+=32*(ev*d+(v+ev)*ed);total+=inc
      ep+=max(enclosure_radius(x) for row in pp for x in row);ev+=max(enclosure_radius(x) for x in vv);ej+=enclosure_radius(total)
      periods=[[x.mid() for x in row] for row in pp];vector=[x.mid() for x in vv];total=total.mid()
    return [[add_error(x,ep) for x in row] for row in periods],[add_error(x,ev) for x in vector],add_error(total,ej)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--digits',type=int,default=150);ap.add_argument('--order',type=int,default=300);ap.add_argument('--step-order',type=int,default=110);ap.add_argument('--steps',type=int,default=48);a=ap.parse_args()
    ctx.dps=a.digits;ctx.cap=a.order;mp.mp.dps=a.digits-10
    loops=[trace_loop(p,n,a.order) for p,n in [(acb(5),2),(acb(27),4),(acb(arb(729)/5),10)]]
    coeffs,initial=diagnostics(*system(loops)); data=gauge(coeffs)
    periods,vecs=initialize(coeffs,initial,a.order);vector=vecs[0]
    r0=acb((arb(7)-arb(27).sqrt())**(arb(1)/6));tate=(2*arb.pi()*I)**3
    periods=[[r0*x for x in periods[0]],[x/r0 for x in periods[1]]]
    columns=evaluate_columns(*periods[0],*periods[1]);gg=[poly(r0)/(r0**5*tate) for poly in data[-1]]
    vector=[x+sum(g*col[j] for g,col in zip(gg,columns)) for j,x in enumerate(vector)]
    endpoint=lambda pp,v:cup(v,real_lift(v,hodge_columns(*pp[0])))
    L0=endpoint(periods,vector);pp,vv,integral=integrate(periods,vector,data,r0,a.steps,a.step_order);L1=endpoint(pp,vv)
    p=arb(27).sqrt();logpart=-14580*(2*p/(7+p)).log()+82080*(arb(1)/2).log()
    delta=-2*arb.pi()*(L1-L0+integral).imag+logpart
    base=arb('-115676.141048324821109479 +/- 4.01e-19');value=base+delta
    print('steps',a.steps,'delta',delta.str(30));print('cusp AA enclosure',value.str(30));print('radius',enclosure_radius(value).str(12))

if __name__=='__main__':main()
