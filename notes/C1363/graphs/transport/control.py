#!/usr/bin/env python3
"""Compare both seven-torsion transport maps with PARI/GP group arithmetic.
"""
import json
import os
import subprocess
import verify as v
import fibre


def pari(p, z, root, q, H, source):
    a, b = root
    x, y = H
    if source == 'z':
        t = 3*(z-5)*(z+27) % p
        setup = f'f=ellisogeny(E,x-Mod({t},p))[2];'
        transform = 'Q=ellisogenyapply(f,P);Q=ellmul(F,Q,9);'
    else:
        setup = ''
        transform = 'Q=[P[1]/c^2,P[2]/c^3];'
    gp = f'''p={p};E=ellinit([Mod({a},p),Mod({b},p)]);
F=ellinit([Mod({q[0]},p),Mod({q[1]},p)]);
c=Mod({fibre.C},p);H=[Mod({x},p),Mod({y},p)];{setup}
for(i=1,6,P=ellmul(E,H,i);{transform} R=[Q[1]/Mod({fibre.SCALE},p)^2,Q[2]/Mod({fibre.SCALE},p)^3];print(lift(R)));
'''
    proc = subprocess.run([os.environ.get('GP', 'gp'), '-fq'], input=gp, text=True, capture_output=True, check=True)
    if proc.stderr:
        raise RuntimeError(proc.stderr)
    return [tuple(json.loads(line)) for line in proc.stdout.splitlines()]


def main():
    rows = []
    for p in fibre.PRIMES:
        z = fibre.mod(fibre.Z, p)
        w = fibre.mod(fibre.W, p)
        c = fibre.mod(fibre.C, p)
        rz, q = v.curve(z,p)
        rw, _ = v.curve(w,p)
        target = (fibre.TARGET[0]%p, fibre.TARGET[1]%p)
        G = v.first_seven(*target,p)
        factors = {}
        for source, root in [('z',rz),('w',rw)]:
            H = v.first_seven(*root,p)
            direct = []
            for i in range(1,7):
                P = v.mul(i,H,root[0],p)
                if source == 'z':
                    t = 3*(z-5)*(z+27) % p
                    P = v.mul(9,v.velu(P,*root,t,p),q[0],p)
                else:
                    P = v.scale(P,c,p)
                direct.append(v.scale(P,fibre.SCALE,p))
            assert direct == pari(p,z,root,q,H,source)
            factor = next(i for i in range(7) if v.mul(i,G,target[0],p) == direct[0])
            factors[source] = {'root_generator': H, 'unit_transport_log': factor,
                               'one_marking_half_trace_log': 4*factor%7,
                               'matching_markings_half_trace_log': factor,
                               'images_of_nonzero_multiples': direct}
        rows.append({'p':p, 'target_generator':G, 'sources':factors})
    print(json.dumps({'rows':rows},sort_keys=True,indent=2))


if __name__ == '__main__':
    main()
