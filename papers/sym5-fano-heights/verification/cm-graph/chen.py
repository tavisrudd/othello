"""Single-path Chen evaluation of the canonical mixed potential."""
import argparse

from flint import acb, acb_mat, acb_poly, acb_series, arb, ctx

from periods import (
    BRANCH_LEADING,
    SCALE,
    add_error,
    cup,
    diagnostics,
    hodge_columns,
    integrate_path,
    magnitude,
    poly_bound,
    sym_five,
    system,
    trace_loop,
)


I = acb(0, 1)


def u_connection(center, step):
    u = acb_poly([center, step])
    t, ell = u**2 - 5, 5*u**2 - 729
    m = ell+27*t
    b = (acb(SCALE**2)/18)*u
    a = (-acb(1)/6)*u*(ell*m+15*t*m+64*t*ell)
    c = (-acb(27*704**2)/(3*SCALE**4))*m*(ell+243*t)*b
    return t*ell*m, step*a, step*b, step*c


def periods_on_step(initial, center, step, order):
    denominator, a, b, c = u_connection(center, step)
    rows = [[[value] for value in row] for row in initial]
    for n in range(order-1):
        for j in range(2):
            v, w = rows[0][j], rows[1][j]
            top = sum(a[k]*v[n-k]+b[k]*w[n-k] for k in range(min(n, 5)+1))
            bottom = sum(c[k]*v[n-k]-a[k]*w[n-k] for k in range(min(n, 5)+1))
            for k in range(1, min(n, 6)+1):
                top -= denominator[k]*(n-k+1)*v[n-k+1]
                bottom -= denominator[k]*(n-k+1)*w[n-k+1]
            v.append(top/((n+1)*denominator[0]))
            w.append(bottom/((n+1)*denominator[0]))
    return [[acb_series(column, prec=order) for column in row] for row in rows], (a, b, c)


def polynomial(coefficients, argument):
    value = acb_series([], prec=argument.prec)
    for coefficient in reversed(coefficients):
        value = value*argument+coefficient
    return value


def series_cup(left, right):
    from math import comb

    return sum((-1)**k*comb(5,k)*left[k]*right[5-k] for k in range(6))


def step_enclosures(center, step, periods, vectors, numerators, poles, coeffs):
    delta = 2*magnitude(step)
    gaps = [(abs(center-pole).abs_lower()-delta).lower() for pole in poles]
    assert all(gap > 0 for gap in gaps)
    denominator_lower = arb(160)
    for gap in gaps:
        denominator_lower *= gap
    a, b, c = numerators
    bound_matrix = max(
        (poly_bound(a, 2)+poly_bound(b, 2)).upper(),
        (poly_bound(c, 2)+poly_bound(a, 2)).upper(),
    ) / denominator_lower.lower()
    growth = bound_matrix.exp()
    bound_period = max(magnitude(x) for row in periods for x in row)*(2*bound_matrix).exp()
    lo = (abs(center).abs_lower()-delta).lower()
    hi = magnitude(center)+delta
    assert lo > 0
    m_lower = (32*gaps[-2]*gaps[-1]).lower()
    common = magnitude(step)*BRANCH_LEADING*27**5 / (
        m_lower*SCALE**5*(2*arb.pi())**3
    )
    p_a = sum(magnitude(coef)*(hi**2/27)**i for i, coef in enumerate(coeffs))
    p_b = sum(magnitude(coef)*(27/lo**2)**i for i, coef in enumerate(coeffs))
    f_a = common*hi*p_a
    f_b = common*hi**4*p_b/3**7
    d_a = f_a*bound_period**5
    d_b = f_b*bound_period**5
    v_a = max(magnitude(x) for x in vectors[0])+2*d_a
    v_b = max(magnitude(x) for x in vectors[1])+2*d_b
    return bound_period, d_a, d_b, 16*(v_a*d_b+v_b*d_a), growth, f_a, f_b


def chen_step(center, step, periods, vectors, poles, coeffs, order):
    series, numerators = periods_on_step(periods, center, step, order)
    p, q = series[0]
    u = acb_series([center,step], prec=order)
    m = 32*(u**2-27)
    normalization = BRANCH_LEADING*27**5/(arb(SCALE)**5*(2*arb.pi()*I)**3)
    a = (normalization*step)*(u/m)*polynomial(coeffs,u**2/27)
    b = (-normalization*step/3**7)*(u**4/m)*polynomial(coeffs,27/(u**2))
    common = [p**(5-k)*q**k for k in range(6)]
    derivatives = [[factor*term for term in common] for factor in (a,b)]
    primitives = [
        [derivative.integral()+constant for derivative, constant in zip(row, vector)]
        for row, vector in zip(derivatives, vectors)
    ]
    integrand = (series_cup(primitives[0], derivatives[1])
                 + series_cup(primitives[1], derivatives[0]))/2
    bounds = step_enclosures(
        center, step, periods, vectors, numerators, poles, coeffs
    )
    period_bound, a_bound, b_bound, chen_bound, *_ = bounds
    period_tail = 2*arb(2)**(-order)
    # acb_series.integral truncates the last supplied derivative coefficient.
    integrated_tail = 2*period_tail
    new_periods = [[add_error(sum(col.coeffs()), period_bound*period_tail)
                    for col in row] for row in series]
    new_vectors = [[add_error(sum(col.coeffs()), bound*integrated_tail) for col in row]
                   for row, bound in zip(primitives, (a_bound,b_bound))]
    chen_value = sum(term/(n+1) for n, term in enumerate(integrand.coeffs()))
    return new_periods, new_vectors, add_error(chen_value, chen_bound*period_tail), bounds


def initialize(coeffs, initial, order):
    normalization = BRANCH_LEADING*27**5/(64*arb(SCALE)**5*(2*arb.pi()*I)**3)
    def source(X):
        periods, integrals, _ = integrate_path([acb(0),12*I,X+12*I,acb(X)],order)
        value = [normalization*(initial[r]+sum(coeffs[i]*integrals[i][r] for i in range(6)))
                 for r in range(6)]
        return periods, value

    periods, a = source(49)
    reciprocal_periods, reciprocal_v = source(arb(729)/49)
    isogeny = [[0,-1],[3,-3]]
    for i, row in enumerate(isogeny):
        image = sum(x*y for x,y in zip(row,reciprocal_periods[0]))
        assert (image+arb(7)/3*periods[0][i]).contains(0)
    transport = sym_five(list(zip(*isogeny)))
    b = [sum(x*y for x,y in zip(row,reciprocal_v))/3**5 for row in transport]
    return periods, (a,b)


def real_lift(vector, columns):
    difference = [v-v.conjugate() for v in vector]
    coordinates = acb_mat(columns).transpose().solve(acb_mat([[v] for v in difference]))
    return [v.conjugate()+sum(coordinates[k,0]*columns[k][i] for k in range(3,6))
            for i,v in enumerate(vector)]


def endpoint(periods, vectors):
    columns = hodge_columns(*periods[0])
    lifts = [real_lift(vector,columns) for vector in vectors]
    return (cup(vectors[0],lifts[1])+cup(vectors[1],lifts[0]))/2


def enclosure_radius(value):
    return magnitude(value-value.mid())


def error_update(period_error, vector_errors, vectors, bounds):
    """Propagate uncertainty in an incoming state without interval wrapping."""
    period, d_a, d_b, _, growth, f_a, f_b = bounds
    propagated_period = period_error*growth
    delta_monomial = 5*(period+propagated_period)**4*propagated_period
    derivative_errors = [factor*delta_monomial for factor in (f_a,f_b)]
    propagated_vectors = [error+derivative_error
                          for error,derivative_error in zip(vector_errors,derivative_errors)]
    base_vectors = [max(magnitude(x) for x in vector)+d
                    for vector,d in zip(vectors,(d_a,d_b))]
    ea,eb = propagated_vectors
    e_da,e_db = derivative_errors
    va,vb = base_vectors
    chen_error = 16*(ea*d_b+(va+ea)*e_db+eb*d_a+(vb+eb)*e_da)
    return propagated_period, propagated_vectors, chen_error


def integrate_chen_path(vertices,periods,vectors,poles,coeffs,order,recenter=False,certify=False):
    if certify:
        period_error = max(enclosure_radius(x) for row in periods for x in row)
        vector_errors = [max(enclosure_radius(x) for x in row) for row in vectors]
        chen_error = arb(0)
        periods = [[value.mid() for value in row] for row in periods]
        vectors = [[value.mid() for value in row] for row in vectors]
    total=acb(0)
    steps=0
    for start,end in zip(vertices,vertices[1:]):
        todo=[(start,end)]
        while todo:
            start,end=todo.pop()
            step=end-start
            distance=min(abs(start-pole).abs_lower() for pole in poles+[acb(0)])
            if (8 if certify else 4)*magnitude(step)>distance:
                mid=(start+end)/2
                todo.extend([(mid,end),(start,mid)])
                continue
            if recenter:
                start, step = start.mid(), step.mid()
            new_periods,new_vectors,increment,bounds=chen_step(
                start,step,periods,vectors,poles,coeffs,order
            )
            total+=increment
            if certify:
                period_error,vector_errors,additional=error_update(
                    period_error,vector_errors,vectors,bounds
                )
                period_error+=max(enclosure_radius(x) for row in new_periods for x in row)
                vector_errors=[error+max(enclosure_radius(x) for x in row)
                               for error,row in zip(vector_errors,new_vectors)]
                chen_error+=additional+enclosure_radius(total)
            periods,vectors=new_periods,new_vectors
            if recenter or certify:
                periods = [[value.mid() for value in row] for row in periods]
                vectors = [[value.mid() for value in row] for row in vectors]
                total = total.mid()
            steps+=1
    if certify:
        periods=[[add_error(x,period_error) for x in row] for row in periods]
        vectors=[[add_error(x,error) for x in row] for row,error in zip(vectors,vector_errors)]
        total=add_error(total,chen_error)
    return periods,vectors,total,steps


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--digits",type=int,default=120)
    parser.add_argument("--order",type=int,default=255)
    parser.add_argument("--bend",type=int,default=0)
    parser.add_argument("--reflect",action="store_true")
    parser.add_argument("--midpoint",action="store_true")
    parser.add_argument("--certify",action="store_true")
    parser.add_argument("--detour-control",action="store_true")
    args = parser.parse_args()
    assert not (args.midpoint and args.certify)
    ctx.dps=args.digits
    ctx.cap=args.order
    import mpmath as mp
    mp.mp.dps=args.digits-10
    loops=[trace_loop(pole,radius,args.order)
           for pole,radius in [(acb(5),2),(acb(27),4),(acb(arb(729)/5),10)]]
    coeffs,initial=diagnostics(*system(loops))
    periods,vectors=initialize(coeffs,initial,args.order)
    if args.midpoint:
        periods = [[value.mid() for value in row] for row in periods]
        vectors = [[value.mid() for value in row] for row in vectors]
        coeffs = [acb(value).mid() for value in coeffs]
        print("Chen evaluation is midpoint-only after recentering", flush=True)
    start_periods,start_vectors=periods,vectors
    initial_endpoint=endpoint(periods,vectors)
    p=arb(27).sqrt()
    target=I*p
    poles=[acb(arb(5).sqrt()),-acb(arb(5).sqrt()),
           acb(27/arb(5).sqrt()),-acb(27/arb(5).sqrt()),acb(p),-acb(p)]
    vertices=[acb(7)]+([acb(7,args.bend)] if args.bend else [])+[target]
    periods,vectors,total,steps=integrate_chen_path(vertices,periods,vectors,poles,coeffs,args.order,args.midpoint,args.certify)
    final_endpoint=endpoint(periods,vectors)
    correction=(4860/p)*((7-p)/(7+p)).log()
    value=-2*arb.pi()*(initial_endpoint-final_endpoint-total).imag+correction
    print("Chen path steps:",steps)
    print("L(7):",initial_endpoint.str(25))
    print("L(CM):",final_endpoint.str(25))
    print("Integral 7→CM:",total.str(25))
    print("Log correction:",correction.str(25))
    print("Canonical mixed value:",value.str(25))
    if args.detour_control:
        detour_periods,detour_vectors,detour_integral,detour_steps=integrate_chen_path(
            [acb(7),acb(7,3),target],start_periods,start_vectors,poles,coeffs,args.order,args.midpoint,args.certify
        )
        detour_endpoint=endpoint(detour_periods,detour_vectors)
        detour_value=-2*arb.pi()*(initial_endpoint-detour_endpoint-detour_integral).imag+correction
        print("Detoured path steps:", detour_steps)
        print("Detoured canonical mixed value:", detour_value.str(25))
        print("Difference from first path:", (detour_value-value).str(25))
    if args.reflect:
        reflected_periods,reflected_vectors,reflected_integral,reflected_steps=integrate_chen_path(
            [target,acb(-7)],periods,vectors,poles,coeffs,args.order,args.midpoint,args.certify
        )
        reflected_endpoint=endpoint(reflected_periods,reflected_vectors)
        reflected_value=-2*arb.pi()*(reflected_endpoint-final_endpoint+reflected_integral).imag-correction
        print("Reflected path steps:", reflected_steps)
        print("Canonical mixed value at −7:", reflected_value.str(25))
        print("Deck-oddness defect:", (value+reflected_value).str(25))


if __name__ == "__main__":
    main()
