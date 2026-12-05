#!/usr/bin/env python3
"""Compare both seven-torsion transport maps with PARI/GP group arithmetic.

Usage: nix shell nixpkgs#pari -c python3 notes/C1349/graphs/transport/control.py
"""
import json
import subprocess
import verify as v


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
F=ellinit([Mod({q[0]},p),Mod({q[1]},p)]);T=ellinit([Mod(-3024,p),Mod(-26136,p)]);
c=Mod(1/58,p);H=[Mod({x},p),Mod({y},p)];{setup}
for(i=1,6,P=ellmul(E,H,i);{transform} R=[Q[1]/Mod(96,p)^2,Q[2]/Mod(96,p)^3];print(lift(R)));
'''
    proc = subprocess.run(['gp','-fq'], input=gp, text=True, capture_output=True, check=True)
    if proc.stderr:
        raise RuntimeError(proc.stderr)
    return [tuple(json.loads(line)) for line in proc.stdout.splitlines()]


def main():
    rows = []
    for p in (167, 223):
        z = 261 % p
        w = 729*pow(261,-1,p) % p
        c = pow(58,-1,p)
        rz, q = v.curve(z,p)
        rw, _ = v.curve(w,p)
        target = (-3024%p,-26136%p)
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
                direct.append(v.scale(P,96,p))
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
