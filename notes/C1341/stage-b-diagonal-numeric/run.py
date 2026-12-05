"""Midpoint-only AA Chen potential with an infinity finite-part anchor."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'stage-b-periods'))
from flint import acb, acb_series, arb, ctx
from periods import BRANCH_LEADING, SCALE, cup, diagnostics, hodge_columns, system, trace_loop
from chen import I, initialize, magnitude, periods_on_step, polynomial, real_lift, series_cup


def step(center, delta, periods, vector, coeffs, order):
    series, _ = periods_on_step(periods, center, delta, order)
    p, q = series[0]
    u = acb_series([center,delta], prec=order)
    norm = BRANCH_LEADING*27**5/(arb(SCALE)**5*(2*arb.pi()*I)**3)
    source = norm*delta*u/(32*(u**2-27))*polynomial(coeffs,u**2/27)
    derivative = [source*p**(5-k)*q**k for k in range(6)]
    primitive = [d.integral()+v for d,v in zip(derivative,vector)]
    integrand = series_cup(primitive,derivative)
    updated_periods = [[sum(column.coeffs()).mid() for column in row] for row in series]
    updated_vector = [sum(column.coeffs()).mid() for column in primitive]
    integral = sum(term/(n+1) for n,term in enumerate(integrand.coeffs())).mid()
    return updated_periods, updated_vector, integral


def path(vertices, periods, vector, coeffs, order):
    p=arb(27).sqrt(); q=arb(5).sqrt(); w=27/q
    poles = [acb(q), -acb(q), acb(p), -acb(p), acb(w), -acb(w)]
    total=acb(0); count=0
    for left,right in zip(vertices,vertices[1:]):
        todo=[(left,right)]
        while todo:
            left,right=todo.pop(); delta=right-left
            distance=min(abs(left-pole).abs_lower() for pole in poles)
            if 4*magnitude(delta)>distance:
                mid=(left+right)/2
                todo.extend([(mid,right),(left,mid)])
                continue
            periods,vector,inc=step(left.mid(),delta.mid(),periods,vector,coeffs,order)
            total=(total+inc).mid();count+=1
    return periods,vector,total,count


def endpoint(periods, vector):
    sigma=real_lift(vector,hodge_columns(*periods[0]))
    return cup(vector,sigma)


def correction(u):
    return (-14580*(u**2-27).log()+82080*(u**2-5).log())/(2*arb.pi()*I)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--digits',type=int,default=80)
    ap.add_argument('--order',type=int,default=120)
    ap.add_argument('--step-order',type=int,default=80)
    ap.add_argument('--max-power',type=int,default=4)
    ap.add_argument('--bend',type=int,default=3)
    args=ap.parse_args(); assert args.bend != 0, "A nonzero bend avoids the I3 cusp"
    ctx.dps=args.digits;ctx.cap=args.order
    import mpmath as mp
    mp.mp.dps=args.digits-10
    loops=[trace_loop(pole,radius,args.order) for pole,radius in
           [(acb(5),2),(acb(27),4),(acb(arb(729)/5),10)]]
    coeffs,initial=diagnostics(*system(loops))
    periods, vectors=initialize(coeffs,initial,args.order)
    coeffs=[acb(c).mid() for c in coeffs]
    periods=[[x.mid() for x in row] for row in periods]; vector=[x.mid() for x in vectors[0]]
    L0=endpoint(periods,vector); base=acb(7)
    start_periods=periods; start_vector=vector
    print('midpoint-only; no rigorous error bound')
    print('target endpoint:',L0.str(18))
    target=acb(arb(27)/7)
    for sign in (1,-1):
        bend=sign*abs(args.bend)
        p2,v2,delta,nn=path([base,base+bend*I,target+bend*I,target],start_periods,start_vector,coeffs,args.step_order)
        dheight=(-2*arb.pi()*(endpoint(p2,v2)-L0+delta+correction(target)-correction(base)).imag).mid()
        print('target path bend=%d steps=%d hAA(27/7)-hAA(7)=%s'%(bend,nn,dheight.str(25)),flush=True)
        periods=start_periods; vector=start_vector; total=acb(0);start=base
        for power in range(1,args.max_power+1):
            end=acb(10**power)
            vertices=[start]
            if power == 2:
                vertices += [start+bend*I,end+bend*I]
            vertices += [end]
            periods,vector,inc,n=path(vertices,periods,vector,coeffs,args.step_order)
            total=(total+inc).mid()
            residual=endpoint(periods,vector)
            value=(-2*arb.pi()*(L0-residual-total+correction(base)-correction(end)).imag).mid()
            print('bend=%d U=10^%d steps=%d hAA(7)=%s hBB(7)=%s'%(bend,power,n,value.str(25),((value+dheight)/243).str(25)),flush=True)
            start=end

if __name__=='__main__': main()
