"""Enclose both diagonal Green functions by transport from the type-II cusp."""
import argparse
import math

from flint import acb, acb_series, acb_poly, arb, ctx

from chen import I, enclosure_radius, real_lift
from cusp import equianharmonic, gauge
from infinity import endpoint, evaluate_columns, log_supplement, regular_system, series, shift
from periods import add_error, candidate, cup, hodge_columns, magnitude, poly_bound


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


def path(vertices,periods,vector,data,order,radius,max_step):
    ep=max(enclosure_radius(v) for row in periods for v in row);ev=max(enclosure_radius(v) for v in vector);ej=arb(0)
    periods=[[v.mid() for v in row] for row in periods];vector=[v.mid() for v in vector];total=acb(0);count=0
    for left,right in zip(vertices,vertices[1:]):
      n=max(1,math.ceil(float(magnitude(right-left))/max_step))
      for j in range(n):
        start=left+(right-left)*j/n;step=(right-left)/n
        pp,vv,inc,(P,d,f,growth)=advance(start,step,periods,vector,data,order,radius)
        ep=ep*growth;ed=5*f*(P+ep)**4*ep;ev+=ed
        v=max(magnitude(x) for x in vector)+d
        ej+=32*(ev*d+(v+ev)*ed);total+=inc
        ep+=max(enclosure_radius(x) for row in pp for x in row);ev+=max(enclosure_radius(x) for x in vv);ej+=enclosure_radius(total)
        periods=[[x.mid() for x in row] for row in pp];vector=[x.mid() for x in vv];total=total.mid();count+=1
    return [[add_error(x,ep) for x in row] for row in periods],[add_error(x,ev) for x in vector],add_error(total,ej),count


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--target',default='1e-125');ap.add_argument('--digits',type=int,default=240);ap.add_argument('--order',type=int,default=280);ap.add_argument('--radius',type=int,default=4);ap.add_argument('--cusp-step',type=float,default=0.008);ap.add_argument('--infinity-step',type=float,default=0.002);a=ap.parse_args();assert 2 <= a.radius <= 4
    ctx.dps=a.digits;ctx.cap=a.order
    coef=candidate();cusp=gauge(coef);p0=equianharmonic();v0=[acb(0)]*6;r0=acb((arb(7)-arb(27).sqrt())**(arb(1)/6))
    cp,cv,ci,n=path([acb(0),r0],p0,v0,cusp,a.order,a.radius,a.cusp_step)
    Lc=cup(cv,real_lift(cv,hodge_columns(*cp[0])))
    p=arb(27).sqrt();corr=-14580*(2*p/(7+p)).log()+82080*(arb(1)/2).log()
    delta=-2*arb.pi()*(-Lc-ci).imag+corr
    tate=(2*arb.pi()*I)**3;g=[q(r0)/(r0**5*tate) for q in cusp[-1]];cols=evaluate_columns(*cp[0],*cp[1])
    ov=[x-sum(g0*col[j] for g0,col in zip(g,cols)) for j,x in enumerate(cv)]
    op=[[x/r0 for x in cp[0]],[x*r0 for x in cp[1]]]
    s=acb(1)/7;inf=regular_system(coef);ip=[[7*x for x in op[0]],[x/7 for x in op[1]]]
    cols=evaluate_columns(*ip[0],*ip[1]);ig=[q(s)/(s**5*tate) for q in inf[-1]]
    iv=[x+sum(g0*col[j] for g0,col in zip(ig,cols)) for j,x in enumerate(ov)]
    pp,vv,ii,m=path([s,s+I/20,I/20,acb(0)],ip,iv,inf,a.order,a.radius,a.infinity_step)
    base=-2*arb.pi()*(endpoint(ip,iv)-endpoint(pp,vv)-ii).imag+log_supplement(s)
    sb=acb(7)/27
    bp,bv,bi,nb=path([s,s+I/20,sb+I/20,sb],ip,iv,inf,a.order,a.radius,a.infinity_step)
    BB=(-2*arb.pi()*(endpoint(bp,bv)-endpoint(pp,vv)+bi-ii).imag+log_supplement(sb))/243
    value=base+delta;diff=value+69984*arb(3).log()
    print('cusp steps',n,'infinity steps',m,'reciprocal steps',nb)
    print('AA at 7',base.str(100));print('AA at 7 radius',enclosure_radius(base).str(30))
    print('BB at 7',BB.str(100));print('BB at 7 radius',enclosure_radius(BB).str(30))
    print('hAA cusp',value.str(150));print('candidate difference',diff.str(150));print('absolute upper',abs(diff).abs_upper().str(30))
    assert abs(diff).abs_upper()<arb(a.target)


if __name__ == "__main__":
    main()
