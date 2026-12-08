#!/usr/bin/env python3
"""Certificate for all-depth ramification and cumulative independence to depth 12."""
import json
from collections import Counter
from functools import lru_cache
from math import isqrt, lcm
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'results'
PRIMES = (17, 43, 107, 7057, 479533)


def g(t, s):
    return s**3 - (t**3 + 36*t*t + 270*t)*s*s - (729*t*t + 26244*t)*s - 531441*t


def derivative(t, s):
    return 3*s*s - 2*(t**3 + 36*t*t + 270*t)*s - (729*t*t + 26244*t)


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def rem(a, b, p):
    a = a[:]
    inv = pow(b[-1], -1, p)
    while len(a) >= len(b):
        k = len(a) - len(b)
        c = a[-1]*inv % p
        for i, x in enumerate(b):
            a[i+k] = (a[i+k] - c*x) % p
        trim(a)
    return a


def gcd(a, b, p):
    while b:
        a, b = b, rem(a, b, p)
    return [x*pow(a[-1], -1, p) % p for x in a] if a else []


def mulmod(a, b, f, p):
    if not a or not b:
        return []
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i+j] = (r[i+j]+x*y) % p
    return rem(r, f, p)


def powmod(a, n, f, p):
    r = [1]
    while n:
        if n & 1:
            r = mulmod(r, a, f, p)
        n >>= 1
        if n:
            a = mulmod(a, a, f, p)
    return r


def roots_fast(t, p):
    f = [-531441*t % p, -(729*t*t+26244*t) % p,
         -(t**3+36*t*t+270*t) % p, 1]
    r = powmod([0, 1], p, f, p) + [0, 0]
    r[1] = (r[1]-1) % p
    h = gcd(f, trim(r), p)

    def split(q):
        if len(q) <= 1:
            return []
        if len(q) == 2:
            return [-q[0]*pow(q[1], -1, p) % p]
        for shift in range(p):
            a = powmod([shift, 1], (p-1)//2, q, p) or [0]
            a[0] = (a[0]-1) % p
            d = gcd(q, trim(a), p)
            if 1 < len(d) < len(q):
                rs = split(d)
                rest = q[:]
                for root in rs:
                    z = [0]*(len(rest)-1)
                    z[-1] = rest[-1]
                    for j in range(len(z)-2, -1, -1):
                        z[j] = (rest[j+1]+root*z[j+1]) % p
                    assert (rest[0]+root*z[0]) % p == 0
                    rest = z
                return rs+split(rest)
        raise AssertionError('failed to split a squarefree split polynomial')

    rs = sorted(split(h))
    assert len(rs) == len(h)-1 and len(rs) == len(set(rs))
    assert all(g(t, s) % p == 0 for s in rs)
    return rs


def roots_brute(t, p):
    return [s for s in range(p) if g(t, s) % p == 0]


def good_prime(p):
    assert p > 11 and all(p%d for d in range(2, isqrt(p)+1))
    assert -2816 % p and -784 % p
    squares = bytearray(p)
    for x in range(1, p):
        squares[x*x % p] = 1
    trace = 0
    for x in range(p):
        v = (x**3-x*x+3*x+1) % p
        if v:
            trace += 1-2*squares[v]
    D = 4*p-trace*trace
    assert D > 0 and trace % p != 0
    assert isqrt(D)**2 != D
    assert D % 3 or isqrt(D//3)**2 != D//3
    return {'p': p, 'trace': trace, 'point_count': p+1-trace,
            'negative_frobenius_discriminant': D,
            'ordinary': True, 'special_CM_fields_excluded': True}


def trajectory(p, root_solver, stop=None, max_cycle=100000):
    """Exact multiplicities of rational reduced paths, lifted modulo p^2."""
    q = p*p
    state = ((-729*pow(11, -1, q) % q, 1),)
    seen = {}
    states = []

    @lru_cache(None)
    def roots(t):
        return root_solver(t, p)

    @lru_cache(None)
    def children(t):
        assert t % p != 0
        out = []
        for s in roots(t % p):
            assert s % p and g(t, s) % p == 0
            d = derivative(t, s) % p
            assert d
            u = (s-p*(g(t, s)//p)*pow(d, -1, p)) % q
            assert g(t, u) % q == 0
            out.append(u)
        return out

    for n in range(max_cycle):
        if stop is None and state in seen:
            return {'preperiod': seen[state], 'period': n-seen[state], 'states': states}
        seen[state] = n
        states.append(state)
        if stop is not None and n == stop:
            return {'states': states}
        nxt = Counter()
        for t, count in state:
            for u in children(t):
                nxt[u] += count
        state = tuple(sorted(nxt.items()))
    raise AssertionError('trajectory limit reached')


def at(data, n):
    states = data['states']
    if n < len(states):
        return states[n]
    a, b = data['preperiod'], data['period']
    return states[a+(n-a) % b]


def status(p, state):
    hits = [(t, c) for t, c in state if t % p == 5]
    if not hits:
        return 'absent'
    if len(hits) == 1 and hits[0][1] == 1:
        return 'one' if hits[0][0] != 5 else 'higher'
    return 'multiple'


def main():
    OUT.mkdir(exist_ok=True)
    primes = [good_prime(p) for p in PRIMES]
    cycles = {}
    for p in (17, 43, 107):
        brute = trajectory(p, roots_brute)
        fast = trajectory(p, roots_fast)
        assert brute == fast
        cycles[p] = brute
        print(f'PASS p={p}: independent root enumeration; preperiod={brute["preperiod"]}, period={brute["period"]}')
    assert [(cycles[p]['preperiod'], cycles[p]['period']) for p in (17, 43, 107)] == [(0,16),(1,14),(0,424)]
    for p, data in cycles.items():
        a, b = data['preperiod'], data['period']
        for n in range(max(1,a), a+b+1):
            v = status(p, at(data,n))
            if p == 43:
                assert v == ('higher' if n % 14 == 7 else 'one')
            elif p == 17:
                expected = 'absent' if n % 2 == 0 else ('higher' if n % 16 == 5 else 'one')
                assert v == expected
            else:
                assert v == ('one' if n % 8 == 5 else 'absent')
    period = lcm(*(x['period'] for x in cycles.values()))
    for n in range(1, period+1):
        assert any(status(p,at(cycles[p],n))=='one' for p in cycles)
        if n % 2:
            assert any(status(p,at(cycles[p],n))=='one' for p in (17,107))
        else:
            assert status(43,at(cycles[43],n))=='one'
            assert all(status(p,at(cycles[p],n))=='absent' for p in (17,107))
    print(f'PASS all positive depths: combined period {period}; parity separation')
    histories = {p: trajectory(p, roots_fast, stop=12) for p in PRIMES}
    for p in (17,43,107):
        assert all(at(cycles[p],n)==at(histories[p],n) for n in range(13))
    selected = (3,6,9,12)
    order = (7057,479533,17,43)
    matrix = [[status(p,at(histories[p],n)) for n in selected] for p in order]
    expected = [['one','absent','absent','absent'],
                ['absent','one','absent','absent'],
                ['one','absent','one','absent'],
                ['one','one','one','one']]
    assert matrix == expected
    print('PASS triangular depth-12 certificate:')
    for p, row in zip(order,matrix):
        print(p, *row)
    table = {str(p): [status(p,at(histories[p],n)) for n in range(1,13)] for p in PRIMES}
    d = {'prime_checks': primes, 'cycles': cycles, 'combined_period': period,
         'histories_through_12': histories, 'depths': selected, 'prime_order': order,
         'matrix': matrix, 'all_depth_status_through_12': table}
    (OUT/'walk_certificate.json').write_text(json.dumps(d,indent=2)+'\n')
    print('PASS wrote walk_certificate.json')


if __name__ == '__main__':
    main()
