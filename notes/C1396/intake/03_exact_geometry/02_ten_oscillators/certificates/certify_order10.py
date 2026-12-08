"""Exact rank, support, local cone and Hessian certificates for Paley(9)."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb
import sympy as sp

N = 10
ALL = (1 << N) - 1
PRIME = 101
GRID = list(product(range(3), repeat=2))
C = sp.Matrix(N, N, lambda i, j: 0 if i == j else 1 if 0 in (i, j) or any(a == b for a, b in zip(GRID[i-1], GRID[j-1])) else -1)
assert C*C == 9*sp.eye(N)
M = C.tolist()

@lru_cache(None)
def indices(mask):
    return tuple(i for i in range(N) if mask >> i & 1)

@lru_cache(None)
def subsets(mask):
    return tuple(sum(1 << i for i, b in zip(indices(mask), v) if b)
                 for v in product((0, 1), repeat=mask.bit_count()))

@lru_cache(None)
def ordered_rank(s, t):
    if not s or not t:
        return 0
    assert not s & t
    # Every square minor is at most 5 x 5, with absolute determinant < 101.
    A = [[M[i][j] % PRIME for j in indices(t)] for i in indices(s)]
    k = 0
    for j in range(len(A[0])):
        pivot = next((v for v in range(k, len(A)) if A[v][j]), None)
        if pivot is None:
            continue
        A[k], A[pivot] = A[pivot], A[k]
        inverse = pow(A[k][j], -1, PRIME)
        A[k] = [(a * inverse) % PRIME for a in A[k]]
        for v in range(k+1, len(A)):
            h = A[v][j]
            if h:
                A[v] = [(a-h*b) % PRIME for a, b in zip(A[v], A[k])]
        k += 1
        if k == len(A):
            break
    return k

def rank(s, t):
    return ordered_rank(*sorted((s, t)))

def full(s, t, r):
    return (all(rank(s ^ (1 << i), t) == r for i in indices(s)) and
            all(rank(s, t ^ (1 << j)) == r for j in indices(t)))

def exact_supports():
    result = {}
    for s in range(1, ALL):
        for t in subsets(ALL ^ s):
            if t:
                r = rank(s, t)
                if r < min(s.bit_count(), t.bit_count()) and full(s, t, r):
                    result[s, t] = r
    return result

def components(strata):
    result = {}
    for (s, t), r in strata.items():
        unused = ALL ^ s ^ t
        contained = any((a or b) and (s | a, t | b) in strata and
                        rank(s | a, t) == r and rank(s, t | b) == r
                        for a in subsets(unused) for b in subsets(unused ^ a))
        if not contained:
            result[s, t] = r
    return result

def profile(strata):
    return Counter((s.bit_count(), t.bit_count(), r) for (s, t), r in strata.items())

def projective_count(s, t):
    coeff = Counter()
    for a in subsets(s):
        coeff[a.bit_count()-rank(a, t)] += (-1)**((s ^ a).bit_count())
    carry, out = 0, []
    for i in range(max(coeff), 0, -1):
        carry += coeff[i]
        out.append(carry)
    assert carry + coeff[0] == 0
    return tuple(out[::-1])

def sample_kernel(A):
    B = A.nullspace()
    for k in range(7, 30):
        v = sum((k**i*b for i, b in enumerate(B)), sp.zeros(A.cols, 1))
        if all(v):
            return v
    raise AssertionError('No full-support sample')

def normal_cone_test(s, t):
    S, T, U = indices(s), indices(t), indices(ALL ^ s ^ t)
    R = C.extract(T, S)
    z, w = sp.zeros(N, 1), sp.zeros(N, 1)
    for i, a in zip(S, sample_kernel(R)):
        z[i] = a
    for i, a in zip(T, sample_kernel(R.T)):
        w[i] = a
    m = len(U)
    assert m > 0
    # Fix the first coordinate on each support; opposite supported
    # coordinates and the common product have zero first derivative.
    iz, iw = S[1:]+U, T[1:]+U
    L = sp.zeros(N, len(iz)+len(iw))
    for j, k in enumerate(iz):
        L[:, j] = sp.eye(N)[:, k]*(C*w)[k]-sp.diag(*w)*C[:, k]
    for j, k in enumerate(iw, len(iz)):
        L[:, j] = sp.diag(*z)*C[:, k]-sp.eye(N)[:, k]*(C*z)[k]
    vectors = [sp.Matrix([v[iz.index(k)] for k in U] +
                         [v[len(iz)+iw.index(k)] for k in U]) for v in L.nullspace()]
    K = sp.Matrix.hstack(*vectors).columnspace()
    d = len(K)
    assert d == (2 if len(S) == 2 else 1)
    xs = sp.symbols('x:'+str(d))
    v = sp.Matrix.hstack(*K)*sp.Matrix(xs)
    quadrics = [sp.expand(v[i]*v[i+m]-v[0]*v[m]) for i in range(1, m)]
    if d == 1:
        assert any(f != 0 for f in quadrics)
    else:
        # Both affine chart y=1 and its missing point [1:0].
        assert any(f.subs({xs[0]: 1, xs[1]: 0}) != 0 for f in quadrics)
        assert sp.gcd_list([f.subs(xs[1], 1) for f in quadrics]) in (1, -1)
    return 2**(m-1)

def sign_vectors(eigenvalue):
    result = []
    for u in product((-1, 1), repeat=9):
        v = sp.Matrix((1,)+u)
        if C*v == eigenvalue*v:
            result.append(v)
    return result

def spectral_checks(strata):
    plus, minus = sign_vectors(3), sign_vectors(-3)
    assert len(plus) == len(minus) == 6
    oriented = [sp.Matrix([1]+[(-1 if i == j else 1) for i, k in GRID]) for j in range(3)]
    oriented += [sp.Matrix([-1]+[(1 if k == j else -1) for i, k in GRID]) for j in range(3)]
    V = sp.Matrix.hstack(*oriented)
    assert C*V == 3*V and V.T*V == 12*sp.eye(6)-2*sp.ones(6)
    assert V*V.T == 6*sp.eye(10)+2*C
    triples = {min(tuple(v), tuple(-x for x in v)) for v in V.tolist()}
    assert len(triples) == 10 and all(sum(v) == 0 for v in triples)
    def cuts(vectors):
        S = {sum(1 << i for i, (a, b) in enumerate(zip(s, t)) if a == b)
             for s, t in combinations(vectors, 2)}
        return S | {ALL ^ s for s in S}
    pc, mc = cuts(plus), cuts(minus)
    assert len(pc) == len(mc) == 30 and not pc & mc
    assert {(s, t) for s, t in strata if (s | t) == ALL} == {(s, ALL ^ s) for s in pc | mc}
    # All 15 pairs have the same cut spectrum and corresponding Hessian law.
    for s, t in combinations(plus, 2):
        G = sp.diag(*s)*C*sp.diag(*s)
        S = [i for i in range(N) if s[i] == t[i]]
        T = [i for i in range(N) if s[i] != t[i]]
        if len(S) > len(T):
            S, T = T, S
        R = G.extract(S, T)
        assert (R*R.T).eigenvals() == {8: 3, 0: 1}
    # Quartic identity after switching at a binary vertex.
    edges = list(combinations(range(5), 2))
    A = sp.Matrix(10, 5, lambda i, j: int(j in edges[i]))
    P = sp.eye(10)-A*(A.T*A).inv()*A.T
    u = sp.symbols('u:4', real=True)
    v = sp.Matrix((*u, -sum(u)))
    x = A*v
    q = sp.Rational(3, 4)*(P*x.applyfunc(lambda a: a*a)).norm()**2
    p2, p4 = sum(a*a for a in v), sum(a**4 for a in v)
    assert sp.expand(q-(13*p2*p2-20*p4)/8) == 0
    v = sp.Matrix([3, 3, -2, -2, -2])
    assert (A*v).dot(A*v) == 90
    assert (13*v.dot(v)**2-20*sum(a**4 for a in v))/8 == sp.Rational(1875, 2)
    print('Spectral simplex, all full-cut supports, pair exchange spectra, quartic identity: passed')

if __name__ == '__main__':
    strata = exact_supports()
    expected = {(2,2,1):540,(2,3,1):360,(3,2,1):360,(2,4,1):90,(4,2,1):90,
                (4,4,2):90,(4,6,3):30,(6,4,3):30}
    assert profile(strata) == Counter(expected)
    print('Exact-support strata:', len(strata), sorted(profile(strata).items()))
    maximal = components(strata)
    assert profile(maximal) == Counter({k:v for k,v in expected.items() if k[0]+k[1]-2*k[2]-2 == 2})
    print('Reduced irreducible boundary components:', len(maximal), sorted(profile(maximal).items()))
    total = Counter()
    types = Counter((s.bit_count(),t.bit_count(),projective_count(s,t),projective_count(t,s)) for s,t in strata)
    for (p,q,f,g),c in sorted(types.items()):
        print('Support and point polynomial coefficients:',p,q,f,g,c)
        for i,a in enumerate(f):
            for j,b in enumerate(g):
                total[i+j] += c*a*b
    assert total == Counter({0:-210,1:-120,2:330})
    print('Boundary polynomial: 330 Q^2 - 120 Q - 210; Euler characteristic 0')
    multiplicities = Counter()
    for (s,t),r in maximal.items():
        p,q = s.bit_count(),t.bit_count()
        if p+q == N:
            e = 1
        elif p <= q:
            e = normal_cone_test(s,t)
        else:
            e = normal_cone_test(t,s)
        multiplicities[p,q,e] += 1
    assert multiplicities == Counter({(2,4,8):90,(4,2,8):90,(4,4,2):90,(4,6,1):30,(6,4,1):30})
    print('Generic normal-cone multiplicities:', sorted(multiplicities.items()))
    segre = sum(e*comb(p+q-2*rank(s,t)-2,p-rank(s,t)-1)
                for (s,t) in maximal for p,q in [(s.bit_count(),t.bit_count())]
                for e in [1 if p+q==N else 2**(N-p-q-1)])
    D = comb(18,9); g7 = D-segre
    assert (segre,D,g7,g7**3//D**2) == (1860,48620,46760,43250)
    print('Leading Segre degree, generic Bezout degree, g7, isolated-solution upper bound:',segre,D,g7,g7**3//D**2)
    spectral_checks(strata)
    print('ALL EXACT ASSERTIONS PASSED')
