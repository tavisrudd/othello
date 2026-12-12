"""Independent finite checks from the cycle formula. Run with ordinary Python 3.10+."""
from math import comb, gcd
import json

if not __debug__:
    raise RuntimeError("Run without -O")


def dot(a, b, n):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) % n
                       for col in zip(*b)) for row in a)


def cycles(n):
    # Columns of T_k in V_1,...,V_4, V_5 = -sum of the basis.
    # Change basis to V_1,V_2,S_3,S_4.  No matrices from the supplied script.
    s = ((1,0,2,-3), (0,1,2,-2), (0,0,1,0), (0,0,0,1))
    t = ((1,0,-2,3), (0,1,-2,2), (0,0,1,0), (0,0,0,1))
    for k in range(1,6):
        direction = [int(i == k)-int(k == 5) for i in range(1,5)]
        row = [(-1)**(j-k+1)*comb(6-k,j-k) if j > k else
               (-1)**(6+k-j)*comb(k,j) if j < k else 0 for j in range(1,5)]
        raw = tuple(tuple(int(i == j)+r*x for j,x in enumerate(row))
                    for i,r in enumerate(direction))
        m = dot(t, dot(raw, s, n), n)
        assert tuple(r[2:] for r in m) == ((0,0),(0,0),(1,0),(0,1))
        yield tuple(r[:2] for r in m)


def expand(left, right, n):
    # Full four-row, two-column array. Last two implicit columns are fixed.
    part = dot(left, right[:2], n)
    return part[:2] + tuple(tuple((x+y) % n for x,y in zip(r,s))
                             for r,s in zip(part[2:],right[2:]))


def certify(p, k):
    n = p**k
    identity = ((1,0),(0,1),(0,0),(0,0))
    gs = tuple(cycles(n))
    # Check stabilization of the coinvariant map on all generators.
    q = (2,5,4,-11)
    for g in gs:
        assert dot((q,), g, gcd(n,10))[0] == tuple(x%gcd(n,10) for x in q[:2])
        assert (g[0][0]*g[1][1]-g[1][0]*g[0][1]) % n == 1
    seen = {identity[:2]: (identity, '')}
    todo = [identity[:2]]
    pivots, witnesses = {}, []
    for m in todo:
        current, word = seen[m]
        for i,g in enumerate(gs):
            candidate = expand(g, current, n)
            name = 'ABCDE'[i] + word
            key = candidate[:2]
            if key not in seen:
                seen[key] = (candidate, name)
                todo.append(key)
                continue
            prev, earlier = seen[key]
            # prev^{-1} candidate is a shear with rows u,v.
            u,v = [tuple((x-y)%n for x,y in zip(r,s))
                   for r,s in zip(candidate[2:],prev[2:])]
            second = v if p != 5 else tuple((x+y)%n for x,y in zip(u,v))
            divisor = gcd(n,10)
            assert all(x % divisor == 0 for x in second)
            row = list(u)
            if divisor != n:
                row.extend(x//divisor for x in second)
            # Allowed kernel modulo p times itself, not its ambient reduction.
            for j in range(len(row)):
                if row[j]%p == 0:
                    continue
                if j in pivots:
                    row = [(x-row[j]*y)%p for x,y in zip(row,pivots[j])]
                else:
                    pivots[j] = [(x*pow(row[j],-1,p))%p for x in row]
                    witnesses.append([earlier,name,u,v])
                    break
    assert len(seen) == (p*p-1)*p**(3*k-2)
    assert len(pivots) == (2 if n == gcd(n,10) else 4), (p,k,pivots,gs)
    kernel = n**4//gcd(n,10)**2
    return dict(modulus=n, plane=len(seen), kernel=kernel, image=kernel*len(seen),
                witness_pairs=witnesses)


print(json.dumps([certify(p,k) for p in (2,3,5) for k in (1,2)], sort_keys=True))
