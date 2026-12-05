"""Validated diagonal Chen finite parts in the regular s=1/u frame."""
import argparse
import sys
from math import comb
from pathlib import Path

from flint import acb, acb_mat, acb_poly, acb_series, arb, ctx
import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "stage-b-periods"))
from chen import enclosure_radius, real_lift
from periods import (
    BRANCH_LEADING, SCALE, add_error, cup, diagnostics, hodge_columns,
    integrate_path, magnitude, poly_bound, system, trace_loop,
)


I = acb(0, 1)


def moving_connection(vector, a, b, c):
    result = [(5-2*k)*a*vector[k] for k in range(6)]
    for k in range(5):
        result[k+1] += (5-k)*b*vector[k]
        result[k] += (k+1)*c*vector[k+1]
    return result


def series(poly, precision):
    return acb_series(poly.coeffs(), prec=precision)


def shift(poly, coordinate):
    shifted = acb_poly([])
    for coefficient in reversed(poly.coeffs()):
        shifted = shifted*coordinate + coefficient
    return shifted


def regular_system(coeffs):
    s = acb_poly([0, 1])
    T, L = 1-5*s*s, 5-729*s*s
    M = L+27*T
    den = T*L*M
    a = (-acb(1)/12)*(T.derivative()*L*M+3*L.derivative()*T*M+2*M.derivative()*T*L)
    b = (-acb(SCALE**2)/18)*s
    c = (-acb(27*704**2)/(3*SCALE**4))*M*(L+243*T)*b
    f = (-acb(BRANCH_LEADING)/SCALE**5)*sum(
        coef*27**(5-i)*s**(10-2*i) for i,coef in enumerate(coeffs)
    )
    denominator = series(den, 5)
    A, B, C = [series(poly, 5)/denominator for poly in (a,b,c)]
    F = series(f, 5)/series(M, 5)
    zero = acb(0)
    g5 = [F[0]/5]+[zero]*5
    g3 = moving_connection(g5, A[1], B[1], C[1])
    g3[0] += F[2]
    g3 = [x/3 for x in g3]
    g1 = [x+y for x,y in zip(
        moving_connection(g3,A[1],B[1],C[1]),
        moving_connection(g5,A[3],B[3],C[3]),
    )]
    g1[0] += F[4]
    G = [acb_poly([x,0,y,0,z]) for x,y,z in zip(g5,g3,g1)]
    numerator = [
        den*(s*g.derivative()-5*g)+s*term
        for g,term in zip(G,moving_connection(G,a,b,c))
    ]
    numerator[0] += f*T*L
    assert all(poly[k].contains(0) for poly in numerator for k in range(6))
    # The recurrences prove the first six coefficients vanish identically.
    alpha = [acb_poly(poly.coeffs()[6:]) for poly in numerator]
    tate = (2*arb.pi()*I)**3
    cup23 = (8*arb.pi()*I)**5/10
    multiplier = 3*g1[2]**2*cup23/tate**2
    residue = multiplier*B[1]
    assert (residue+135000/(2*arb.pi()*I)).contains(0)
    u_numerator = multiplier*(acb_poly(b.coeffs()[1:])-B[1]*den)
    assert u_numerator[0].contains(0)
    U = acb_poly(u_numerator.coeffs()[1:])
    return den, (a,b,c), [poly*(1/tate) for poly in alpha], U, G


def evaluate_columns(p,q,r,w):
    columns=[]
    for k in range(6):
        columns.append([
            sum(comb(5-i,k-j)*comb(i,j)*p**(5-i-k+j)*q**(i-j)*r**(k-j)*w**j
                for j in range(max(0,k+i-5),min(k,i)+1))/comb(5,k)
            for i in range(6)
        ])
    return columns


def local_step(start, step, periods, vector, data, poles, order):
    D, C, alpha, U, _ = data
    coordinate=acb_poly([start,step])
    den=shift(D,coordinate)
    a,b,c=[step*shift(poly,coordinate) for poly in C]
    rows=[[[entry] for entry in row] for row in periods]
    for n in range(order-1):
        for j in range(2):
            v,w=rows[0][j],rows[1][j]
            top=sum(a[k]*v[n-k]+b[k]*w[n-k] for k in range(min(n,5)+1))
            bottom=sum(c[k]*v[n-k]-a[k]*w[n-k] for k in range(min(n,5)+1))
            for k in range(1,min(n,6)+1):
                top-=den[k]*(n-k+1)*v[n-k+1]
                bottom-=den[k]*(n-k+1)*w[n-k+1]
            v.append(top/((n+1)*den[0]))
            w.append(bottom/((n+1)*den[0]))

    values=[[acb_series(col,prec=order) for col in row] for row in rows]
    columns=evaluate_columns(*values[0],*values[1])
    local_alpha=[series(step*shift(poly,coordinate),order) for poly in alpha]
    local_U=series(step*shift(U,coordinate),order)
    local_den=series(den,order)
    derivative=[
        sum(source*col[j] for source,col in zip(local_alpha,columns))/local_den
        for j in range(6)
    ]
    primitive=[d.integral()+v for d,v in zip(derivative,vector)]
    integrand=cup(primitive,derivative)-local_U/local_den

    distance=2*magnitude(step)
    gaps=[(abs(start-pole).abs_lower()-distance).lower() for pole in poles]
    denom=arb(5*729*864)
    for gap in gaps:
        assert gap>0
        denom*=gap
    den_lower=denom.lower()
    gm=max((poly_bound(a,2)+poly_bound(b,2)).upper(),
           (poly_bound(c,2)+poly_bound(a,2)).upper())/den_lower
    growth=gm.exp()
    P=max(magnitude(x) for row in periods for x in row)*(2*gm).exp()
    f=sum(poly_bound(step*shift(poly,coordinate),2) for poly in alpha if len(poly))/den_lower
    u_bound=poly_bound(step*shift(U,coordinate),2)/den_lower
    d=f*P**5
    v=max(magnitude(x) for x in vector)+2*d
    j_bound=32*v*d+u_bound
    tail=2*arb(2)**(-order)
    next_periods=[[add_error(sum(col.coeffs()),P*tail) for col in row] for row in values]
    next_vector=[add_error(sum(col.coeffs()),2*d*tail) for col in primitive]
    integral=add_error(sum(x/(i+1) for i,x in enumerate(integrand.coeffs())),j_bound*tail)
    return next_periods,next_vector,integral,(P,d,f,growth)


def integrate(vertices, periods, vector, data, order):
    poles=[acb(1/arb(5).sqrt()),acb(arb(5).sqrt()/27),acb(1/arb(27).sqrt())]
    poles += [-pole for pole in poles]
    ep=max(enclosure_radius(x) for row in periods for x in row)
    ev=max(enclosure_radius(x) for x in vector)
    ej=arb(0)
    periods=[[x.mid() for x in row] for row in periods]
    vector=[x.mid() for x in vector]
    total=acb(0)
    steps=0
    for start,end in zip(vertices,vertices[1:]):
        todo=[(start,end)]
        while todo:
            start,end=todo.pop()
            step=end-start
            if 8*magnitude(step)>min(abs(start-pole).abs_lower() for pole in poles):
                mid=(start+end)/2
                todo.extend([(mid,end),(start,mid)])
                continue
            next_periods,next_vector,increment,(P,d,f,growth)=local_step(
                start,step,periods,vector,data,poles,order
            )
            ep=ep*growth
            ed=5*f*(P+ep)**4*ep
            ev=ev+ed
            v=max(magnitude(x) for x in vector)+d
            ej+=32*(ev*d+(v+ev)*ed)
            total+=increment
            ep+=max(enclosure_radius(x) for row in next_periods for x in row)
            ev+=max(enclosure_radius(x) for x in next_vector)
            ej+=enclosure_radius(total)
            periods=[[x.mid() for x in row] for row in next_periods]
            vector=[x.mid() for x in next_vector]
            total=total.mid()
            steps+=1
    return (
        [[add_error(x,ep) for x in row] for row in periods],
        [add_error(x,ev) for x in vector],
        add_error(total,ej),steps,
    )


def initialize(coeffs, initial, order, data):
    periods, integrals, _ = integrate_path([acb(0),12*I,49+12*I,acb(49)],order)
    tate=(2*arb.pi()*I)**3
    normalization=BRANCH_LEADING*27**5/(64*arb(SCALE)**5*tate)
    v=[normalization*(initial[j]+sum(coeffs[i]*integrals[i][j] for i in range(6)))
       for j in range(6)]
    periods=[[7*x for x in periods[0]],[x/7 for x in periods[1]]]
    s=acb(1)/7
    G=data[-1]
    g=[poly(s)/(s**5*tate) for poly in G]
    columns=evaluate_columns(*periods[0],*periods[1])
    return periods,[value+sum(coeff*col[i] for coeff,col in zip(g,columns))
                    for i,value in enumerate(v)]


def endpoint(periods, vector):
    return cup(vector,real_lift(vector,hodge_columns(*periods[0])))


def log_supplement(s):
    return -14580*abs(1-27*s**2).log()+82080*abs(1-5*s**2).log()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--digits",type=int,default=125)
    parser.add_argument("--order",type=int,default=280)
    parser.add_argument("--step-order",type=int,default=95)
    args=parser.parse_args()
    ctx.dps=args.digits
    ctx.cap=args.order
    mp.mp.dps=args.digits-10
    loops=[trace_loop(pole,radius,args.order)
           for pole,radius in [(acb(5),2),(acb(27),4),(acb(arb(729)/5),10)]]
    coeffs,initial=diagnostics(*system(loops))
    data=regular_system(coeffs)
    print("Verified infinity gauge and residual coefficient",flush=True)
    periods,vector=initialize(coeffs,initial,args.order,data)
    s_a,s_b,offset=acb(1)/7,acb(7)/27,I/20
    p0,v0,j0,n0=integrate([s_a,s_a+offset,offset,acb(0)],
                          periods,vector,data,args.step_order)
    L0=endpoint(p0,v0)
    AA=-2*arb.pi()*(endpoint(periods,vector)-L0-j0).imag+log_supplement(s_a)
    print("Infinity segment steps:",n0,flush=True)
    print("Canonical AA at u=7:",AA.str(25),flush=True)
    pb,vb,jb,nb=integrate([s_a,s_a+offset,s_b+offset,s_b],
                          periods,vector,data,args.step_order)
    BB=(-2*arb.pi()*(endpoint(pb,vb)-L0+jb-j0).imag+log_supplement(s_b))/243
    print("Reciprocal segment steps:",nb)
    print("Canonical BB at u=7:",BB.str(25))


if __name__ == "__main__":
    main()
