#!/usr/bin/env python3
"""Independent meet-in-the-middle certificate using cubic-algebra norms modulo p^2."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'results'
PRIMES = (17, 43, 107, 7057, 479533)


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def add(a, b, m):
    r = [0]*max(len(a),len(b))
    for i, x in enumerate(a):
        r[i] = x
    for i, x in enumerate(b):
        r[i] = (r[i]+x) % m
    return trim(r)


def neg(a, m):
    return [(-x) % m for x in a]


def mul(a, b, m):
    if not a or not b:
        return []
    # Nonnegative coefficients, with enough padding to prevent carries
    # between coefficients of the exact integer convolution.
    width = (2*m.bit_length()+min(len(a),len(b)).bit_length()+7)//8
    A = int.from_bytes(b''.join(x.to_bytes(width,'little') for x in a),'little')
    B = int.from_bytes(b''.join(x.to_bytes(width,'little') for x in b),'little')
    C = (A*B).to_bytes(width*(len(a)+len(b)-1),'little')
    return trim([int.from_bytes(C[i:i+width],'little') % m
                 for i in range(0,len(C),width)])


def step(coeff_desc, m):
    """Monic polynomial of all next parameters; no division by a nonunit."""
    d = len(coeff_desc)-1
    q2 = [0,729 % m,36 % m]
    q1 = [0,0,531441 % m,26244 % m,270 % m]
    q0 = [0]*7+[(-1) % m]

    def z_times(r):
        a,b,c = r
        return (neg(mul(c,q0,m),m),
                add(a,neg(mul(c,q1,m),m),m),
                add(b,neg(mul(c,q2,m),m),m))

    r = ([coeff_desc[0] % m],[],[])
    for k, f in enumerate(coeff_desc[1:],1):
        a,b,c = z_times(r)
        r = (add(a,[0]*(2*k)+[f % m],m),b,c)
    a,d1,g = r
    b,e,h = z_times(r)
    c,f,i = z_times((b,e,h))

    def sub(a,b):
        return add(a,neg(b,m),m)

    det = add(sub(mul(a,sub(mul(e,i,m),mul(f,h,m)),m),
                  mul(b,sub(mul(d1,i,m),mul(f,g,m)),m)),
              mul(c,sub(mul(d1,h,m),mul(e,g,m)),m),m)
    assert not any(det[:4*d])
    out = det[4*d:]
    assert len(out)==3*d+1
    inv = pow(out[-1],-1,m)
    return [c*inv % m for c in out[::-1]]


def gcd_desc(a, b, p):
    a = trim([x % p for x in a[::-1]])
    b = trim([x % p for x in b[::-1]])
    while b:
        inv = pow(b[-1],-1,p)
        while len(a)>=len(b):
            k = len(a)-len(b)
            c = a[-1]*inv % p
            for i,x in enumerate(b):
                a[i+k] = (a[i+k]-c*x) % p
            trim(a)
        a,b = b,a
    return [x*pow(a[-1],-1,p) % p for x in a]


def evaluate(a, x, m):
    v = 0
    for c in a:
        v = (v*x+c) % m
    return v


def derivative(a):
    return [c*(len(a)-i-1) for i,c in enumerate(a[:-1])]


def meet(a, b, p):
    h = gcd_desc(a,b,p)
    answer = {'gcd_degree':len(h)-1}
    if len(h)==1:
        return dict(answer,status='absent')
    if len(h)!=2:
        return dict(answer,status='ambiguous')
    r = -h[0] % p
    da,db = evaluate(derivative(a),r,p),evaluate(derivative(b),r,p)
    answer.update({'common_root':r,'derivative_A':da,'derivative_B':db})
    if not da or not db:
        return dict(answer,status='ambiguous')
    assert evaluate(a,r,p)==evaluate(b,r,p)==0
    lift = (r-p*(evaluate(a,r,p*p)//p)*pow(da,-1,p)) % (p*p)
    assert evaluate(a,lift,p*p)==0
    v = evaluate(b,lift,p*p)
    assert v%p==0
    return dict(answer,status='one' if v else 'higher',
                lifted_root=lift,reversed_polynomial_value_mod_p2=v)


def main():
    OUT.mkdir(exist_ok=True)
    report = {}
    for p in PRIMES:
        m = p*p
        forward = [[1,729*pow(11,-1,m) % m]]
        backward = [[1,-729*pow(5,-1,m) % m]]
        for _ in range(6):
            forward.append(step(forward[-1],m))
            backward.append(step(backward[-1],m))
        details = []
        for n in range(1,13):
            a,b = n//2,n-n//2
            # T^deg B_b(729/T), with descending coefficient ordering.
            rev = [c*pow(729,i,m) % m for i,c in enumerate(backward[b][::-1])]
            d = meet(forward[a],rev,p)
            d.update({'depth':n,'forward_degree':3**a,'backward_degree':3**b})
            assert d['status']!='ambiguous',(p,n,d)
            details.append(d)
        report[str(p)]={'details':details,'last_polynomial_degrees':[len(forward[-1])-1,len(backward[-1])-1]}
        print(p, *[d['status'] for d in details])
    walks = json.loads((OUT/'walk_certificate.json').read_text())
    for p in PRIMES:
        assert [d['status'] for d in report[str(p)]['details']]==walks['all_depth_status_through_12'][str(p)]
    (OUT/'norm_certificate.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASS independent resultant method agrees with every walk status (60 prime-depth pairs).')


if __name__ == '__main__':
    main()
