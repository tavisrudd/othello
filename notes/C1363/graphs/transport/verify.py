#!/usr/bin/env python3
"""Transport eight marked graph JSON files to the common target over the two C1363 primes.

C1363: fibre constants (u = 9/5, z = 405, w = 9/5, c = 1/75, target [0,0,0,-72,-36],
scale 360) come from fibre.py; the u = 3/2 bundle hard-coded 261, 81/29, 1/58, 96.

The fixed-line sums, detector formulas, smoothness and geometric identities are
inputs; this verifier checks their finite-field consequences independently.
"""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import fibre


def add(P, Q, a, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    X, Y = Q
    if x == X and (y + Y) % p == 0:
        return None
    slope = ((3*x*x+a)*pow(2*y, -1, p) if P == Q else
             (Y-y)*pow(X-x, -1, p)) % p
    r = (slope*slope-x-X) % p
    return (r, (slope*(x-r)-y) % p)


def mul(n, P, a, p):
    Q = None
    while n:
        if n & 1:
            Q = add(Q, P, a, p)
        P = add(P, P, a, p)
        n //= 2
    return Q


def curve(z, p):
    d = z - 5
    root = (-27*d*d*(z+3)*(z+27), 54*d**3*(z+27)*(z*z+18*z-27))
    quotient = (-27*d*d*(z+27)*(z+243), 54*d**3*(z+27)*(z*z-486*z-19683))
    return tuple(v % p for v in root), tuple(v % p for v in quotient)


def points(a, b, p):
    assert (4*a**3+27*b*b) % p
    square = {}
    for y in range(p):
        square.setdefault(y*y % p, []).append(y)
    return [(x, y) for x in range(p) for y in square.get((x**3+a*x+b) % p, [])]


def on_curve(P, a, b, p):
    return P is None or (P[1]**2-P[0]**3-a*P[0]-b) % p == 0


def first_seven(a, b, p):
    return next(P for P in points(a, b, p) if mul(7, P, a, p) is None)


def velu(P, a, b, t, p):
    if P is None or P[0] == t:
        return None
    x, y = P
    v = (3*t*t+a) % p
    u = (t**3+a*t+b) % p
    d = pow((x-t) % p, -1, p)
    return ((x+2*v*d+4*u*d*d) % p,
            y*(1-2*v*d*d-8*u*d*d*d) % p)


def scale(P, c, p):
    if P is None:
        return None
    return (P[0]*pow(c, -2, p) % p, P[1]*pow(c, -3, p) % p)


def transport_prime(p, records, detector):
    z, w, c = fibre.mod(fibre.Z, p), fibre.mod(fibre.W, p), fibre.mod(fibre.C, p)
    rz, q = curve(z, p)
    rw, _ = curve(w, p)
    target = (fibre.TARGET[0] % p, fibre.TARGET[1] % p)
    K = fibre.SCALE
    assert q == (K**4*target[0] % p, K**6*target[1] % p)
    assert rw == (c**4*q[0] % p, c**6*q[1] % p)
    n = len(points(*target, p)) + 1
    assert n % 7 == 0 and n % 49 and (p-1) % 7
    G = first_seven(*target, p)
    coefs, relations = detector['raw_to_unit_graph'], detector['raw_relations']
    details, columns = [], {}
    for source, root, value in [('z', rz, z), ('w', rw, w)]:
        pair = [d for d in records if d['source'] == source]
        if not pair:  # C1363: a column not measured at this prime
            continue
        assert len(pair) == 2 and (pair[0]['s'] + pair[1]['s']) % p == 0
        images = []
        for data in pair:
            s = data['s'] % p
            assert s*s % p == value and s != 1 and data['parameter'] == value
            assert data['root_a4_a6'] == list(root)
            order = len(points(*root, p)) + 1
            assert data['order'] == order and order % 7 == 0 and order % 49
            H = tuple(data['seven_torsion_generator'])
            assert H == first_seven(*root, p)
            values = [[v % 7 for v in cl['logs']] for cl in data['classes']]
            u, v = values[0][0], values[0][2]
            a, b, t = (values[i][0] for i in (1, 2, 3))
            assert values == [[u,u,v,v,0], [a,0,0,0,0], [b,0,0,0,0], [t,t,t,0,0]]
            raw = [u,v,a,b,t]
            assert all(sum(x*y for x,y in zip(raw, r)) % 7 == 0 for r in relations)
            log = 8*sum(x*y for x,y in zip(raw, coefs)) % 7
            P = mul(log, H, root[0], p)
            if source == 'z':
                t = 3*(z-5)*(z+27) % p
                # Vélu for the kernel with x-coordinate t, followed by 9.
                Q = velu(P, *root, t, p)
                assert on_curve(Q, *q, p)
                Q = mul(9, Q, q[0], p)
            else:
                Q = scale(P, c, p)
                assert on_curve(Q, *q, p)
            images.append(Q)
            details.append({'source': source, 's': s, 'raw': raw, 'root_log': log,
                            'root_point': P, 'quotient_point': Q,
                            'fixed_line_counts': [cl['count'] for cl in data['classes']]})
        trace = add(*images, q[0], p)
        half = mul(4, trace, q[0], p)
        assert mul(2, half, q[0], p) == trace
        P = scale(half, K, p)
        assert on_curve(P, *target, p)
        log = next(i for i in range(7) if mul(i, G, target[0], p) == P)
        columns['A' if source == 'z' else 'B'] = {'point': P, 'log': log}
    return {'p': p, 'target_order': n, 'target_generator': G,
            'markings': details, **columns}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--detectors', required=True, type=Path,
                        help='JSON map from prime to existing reducer output')
    parser.add_argument('raw', nargs='+', type=Path)
    args = parser.parse_args()
    data = [json.loads(path.read_text()) for path in args.raw]
    detectors = json.loads(args.detectors.read_text())
    primes = sorted({d['p'] for d in data})
    assert set(primes) <= set(fibre.PRIMES)
    rows = [transport_prime(p, [d for d in data if d['p'] == p], detectors[str(p)])
            for p in primes]
    print(json.dumps({'rows': rows,
                      'conditions': ['raw fixed-line sums are correct',
                                     'supplied detector formulas are correct',
                                     'marked cubic threefolds are smooth',
                                     'associated genus-2 curves D satisfy the detector hypotheses',
                                     'geometric transport identities apply']},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
