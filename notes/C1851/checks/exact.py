"""Exact derivation of the differential equations, first integrals, critical
constants and absolute-moment relations for sample skewness at n = 5 and 7.

Run:  uv run --no-project --with sympy python -I exact.py [--check exact.json]
Everything is rational arithmetic over Q, except algebraic critical values.
Input: the system of Proposition 2.2 of "Reconstructing the Distribution of
Sample Skewness at Fixed Sample Size" (eq:system there), re-proved here for
n = 5, 7 as polynomial identities modulo the sphere equations.
"""
import itertools, json, sys
from sympy import (Rational as R, Symbol, binomial, cancel, diff, expand, factor,
                   factorial, gamma, groebner, pi, simplify, solve, sqrt, symbols, Poly, gcd)

g = Symbol('g')


def check_system(n):
    """Sphere identities behind the system, as polynomial identities mod p1=0, p2=n."""
    x = symbols(f'x1:{n+1}')
    def e(j):
        if j < 0 or j > n: return 0
        if j == 0: return 1
        s = 0
        for c in itertools.combinations(x, j):
            m = 1
            for v in c: m *= v
            s += m
        return s
    # reduce modulo p1 = 0 by eliminating x_n; then p2 = n is a monic quadratic in x_{n-1}
    last = -sum(x[:-1])
    q = Poly(expand(sum(v**2 for v in x[:-1]) + last**2 - n), x[n-2])
    def red(p):
        p = Poly(expand(expand(p).subs(x[-1], last)), x[n-2])
        return expand(p.rem(q).as_expr()) == 0
    T = sum(v**3 for v in x)/n
    for j in range(3, n+1):
        ej = e(j); gr = [diff(ej, v) for v in x]
        # ambient degree-0 extension is avoided: Laplacian on the sphere of radius sqrt n
        # in the hyperplane of dimension N=n-1: n*Lap_S F = n*Lap_H F - j(j+N-2)F  for F homogeneous on H.
        lapH = sum(diff(ej, v, 2) for v in x) - sum(diff(ej, v, w) for v in x for w in x)/R(n)
        lhs1 = n*lapH - j*(j+n-3)*ej
        assert red(lhs1 + (n-j+2)*(n-j+1)*e(j-2) + j*(j+n-3)*ej)
        # grad_S T = 3(x_i^2 - 1 - T x_i)/n
        lhs2 = sum(3*(x[i]**2 - 1 - T*x[i])*gr[i] for i in range(n))
        assert red(lhs2 + 3*((j+1)*e(j+1) + (n-j+1)*e(j-1) + j*T*ej))


def equation(n):
    """Eliminate M_4..M_n: coefficients [a0..a_{n-2}] of the scalar equation."""
    def D(c):
        out = [0]*(len(c)+1)
        for i, a in enumerate(c):
            out[i] += diff(a, g); out[i+1] += a
        return out
    def lin(*ts):
        m = max(len(c) for _, c in ts); out = [0]*m
        for k, c in ts:
            for i, a in enumerate(c): out[i] += k*a
        return [expand(a) for a in out]
    f = [R(1)]
    Q = {3: [R(n)*g/3]}
    Qpp = {1: [R(0)], 2: lin((-R(n)/2, D(f)))}
    for j in range(3, n+1):
        rhs = lin(((n-j+2)*(n-j+1), Qpp[j-2]), (-3*(n-j+1), Qpp[j-1] if j > 3 else Qpp[2]),
                  (j*(n-2*j+3), Q[j]), (-3*j*g, D(Q[j])))
        Q[j+1] = lin((R(1, 3*(j+1)), rhs)); Qpp[j] = D(D(Q[j]))
    c = Q[n+1]
    return c


def skew(c):
    """L + L^* as coefficient list."""
    r = len(c)-1
    return [expand(c[j] + sum((-1)**i*binomial(i, j)*diff(c[i], g, i-j) for i in range(j, r+1)))
            for j in range(r+1)]


def concomitant(c, u, v):
    """B(u,v) with d/dg B(u,v) = u L v + v L u, for L skew. u, v: lists of jets."""
    # u*c_i*v^(i) = d/dg sum_{j<i} (-1)^j (c_i u)^(j) v^(i-1-j) + (-1)^i (c_i u)^(i) v
    tot = 0; r = len(c)-1
    for i in range(1, r+1):
        for j in range(i):
            cu = sum(binomial(j, l)*diff(c[i], g, j-l)*u[l] for l in range(j+1))
            tot += (-1)**j*cu*v[i-1-j]
    return expand(tot)


def run(n, scale):
    check_system(n)
    out = {}
    c = [expand(scale*a) for a in equation(n)]
    r = n-2
    assert len(c) == r+1 and all(a == 0 for a in skew(c))
    A = c[r]; w = (n-1)//2
    crit = {k: (n-2*k)/sqrt(R(k*(n-k))) for k in range(1, w+1)}
    assert all(simplify(A.subs(g, t)) == 0 for t in crit.values())
    out['operator'] = [str(factor(a)) for a in c]
    F = symbols(f'f0:{r+1}')
    Q = concomitant(c, F[:r], F[:r])
    # Q' = 2 f L f
    dQ = diff(Q, g) + sum(diff(Q, F[i])*F[i+1] for i in range(r))
    assert expand(dQ - 2*F[0]*sum(c[i]*F[i] for i in range(r+1))) == 0
    out['first_integral'] = str(Poly(Q, *F[:r]).as_expr())
    # one-sided term a*s^nu, s = eps*(g-t): Q = kappa*eps*a^2*A'(t)
    nu = R(n-4, 2); s = Symbol('s', positive=True)
    a1 = Symbol('a1')
    lead = [0]*(r+1)          # only A = a1*(g-t) and the skew partner (r/2) a1 D^{r-1} matter
    lead[r] = a1*g; lead[r-1] = R(r, 2)*a1
    jets = []
    h = s**nu
    for i in range(r): jets.append(diff(h, s, i))
    kappa = simplify(concomitant(lead, jets, jets).subs(g, s)/a1)
    out['kappa'] = str(kappa)
    volS = 2*pi**R(n-1, 2)/gamma(R(n-1, 2))
    const, dens = {}, {}
    total = 0; vals = []
    for k in range(1, w+1):
        ck = R(3*n, 2)/sqrt(R(k*(n-k)))
        K2 = simplify((binomial(n, k)*pi**R(n-2, 2)/(volS*gamma(R(n-2, 2))))**2/ck**(n-2))
        eps = -1 if k % 2 else 1
        jump = simplify(kappa*eps*K2*simplify(diff(A, g).subs(g, crit[k])))
        total = simplify(total + (jump if eps == -1 else -jump))
        out[f'K_{k}^2'] = str(K2); out[f'Q(one-sided {k})'] = str(jump); vals.append(total)
    out['Q on intervals, right to left'] = [str(v) for v in vals]
    ratio = [simplify(v/vals[0]) for v in vals]
    assert ratio == [R(1-(-1)**j*binomial(n-1, j), n) for j in range(1, w+1)]
    C0 = vals[-1]
    # pair L f = 0 with sgn(g) g^{2j}: <f, L(sgn g^{2j})> = 0 (L skew).
    d = Symbol('d'); z = {i: (Symbol(f'f{i}') if i % 2 == 0 else 0) for i in range(r+1)}
    z[0] = d
    m = {o: Symbol(f'm{o}') for o in (1, 3, 5, 7)}
    rels = []
    for j in range(0, w-1):
        ph = g**(2*j)
        # half-line integral of L f * g^{2j} over (0, infinity): boundary terms at 0 plus -(1/2) E[sgn * L(g^{2j})]
        B0 = 0
        for i in range(1, r+1):
            for l in range(i):
                # int c f^(i) ph = [sum (-1)^l (c ph)^(l) f^(i-1-l)] + (-1)^i int (c ph)^(i) f
                B0 -= (-1)**l*diff(expand(c[i]*ph), g, l).subs(g, 0)*z[i-1-l]
        Lp = expand(sum(c[i]*diff(ph, g, i) for i in range(r+1)))
        integ = -sum(co*m[mon[0]]/2 for mon, co in Poly(Lp, g).terms()) if Lp != 0 else 0
        rels.append(expand(B0 + integ))
    out['moment_relations'] = [str(x) for x in rels]
    # Even moments: E[(L g^{2k+1})(G)] = 0, against the printed formulas of Geary (1947), (1.2).
    N = R(n); pr = lambda top: __import__('math').prod(range(n+1, n+top+1, 2))
    mu = {0: R(1), 2: 6*(N-2)/pr(3), 4: 108*(N-2)*(N**2+27*N-70)/pr(9),
          6: 3240*(N-2)*(N**4+84*N**3+2695*N**2-15168*N+20020)/pr(15),
          8: 7*5*3**5*2**4*(N-2)*(N**6+171*N**5+13893*N**4+580401*N**3-5131014*N**2
                                  +14132268*N-12932920)/pr(21)}
    tested = 0
    for k in (1, 3, 5, 7):
        Lg = Poly(expand(sum(c[i]*diff(g**k, g, i) for i in range(r+1))), g)
        if Lg.degree() <= 8:
            assert sum(co*mu[mo[0]] for mo, co in Lg.terms()) == 0; tested += 1
    out['Geary_moment_identities_checked'] = tested
    sol = solve(rels, [z[2*j] for j in range(1, w)], dict=True)[0]
    Q0 = Q.subs(g, 0).subs({F[i]: z[i] for i in range(r)})
    Q0 = expand(expand(Q0).subs(sol))
    out['relation'] = f'{factor(Q0)} = {C0}'
    if n == 5:
        a = m[1]
        assert simplify(Q0/C0*R(80, 3)/pi**2 - d*(20*a-9*d)) == 0
        # cubic moment: pair with g|g|, phi''' = 4 delta
        Lp = expand(sum(c[i]*diff(g**2, g, i) for i in range(r+1)))
        rel = 4*A.subs(g, 0)*d + sum(co*m[mo[0]] for mo, co in Poly(Lp, g).terms())
        b = solve(rel, m[3])[0]; out['E|G|^3'] = str(expand(b))
        assert expand(b - (R(17, 22)*a - R(9, 154)*d)) == 0
    if n == 7:
        a, b = m[1], m[3]
        target = (5*(9289*a-10010*b)-5442*d)**2 - 1575*d*(100*a-39*d)
        assert simplify(Q0/C0*R(2016000)/pi**2 - target) == 0 or simplify(expand(Q0/C0*2016000/pi**2 - target)) == 0
    return out


def general(n):
    """Ingredients of the last section, n odd: skew-adjointness of the eliminated operator,
    its leading coefficient, kappa != 0, and K_k^2 A'(t_k) = (-1)^(k-1) C_n binom(n,k)."""
    c = equation(n); r = n-2; w = (n-1)//2
    assert all(a == 0 for a in skew(c))
    c = [expand(a/Poly(c[r], g).LC()) for a in c]; A = c[r]
    prod = 1
    for k in range(1, w+1): prod *= g**2 - R((n-2*k)**2, k*(n-k))
    assert expand(A - prod) == 0 and expand(c[r-1] - R(r, 2)*diff(A, g)) == 0
    nu = R(n-4, 2); s = Symbol('s', positive=True); jets = [s**nu]
    for i in range(r-1): jets.append(diff(jets[-1], s))
    lead = [0]*(r+1); lead[r] = g; lead[r-1] = R(r, 2)
    kappa = simplify(concomitant(lead, jets, jets).subs(g, s)); assert kappa != 0
    vol = 2*pi**R(n-1, 2)/gamma(R(n-1, 2))
    Cn = 2*(2*pi/3)**(n-2)/(vol*gamma(R(n-2, 2)))**2
    for k in range(1, w+1):
        t = (n-2*k)/sqrt(R(k*(n-k))); ck = R(3*n, 2)/sqrt(R(k*(n-k)))
        K2 = (binomial(n, k)*pi**R(n-2, 2)/(vol*gamma(R(n-2, 2))))**2/ck**(n-2)
        assert simplify(K2*diff(A, g).subs(g, t)/((-1)**(k-1)*Cn*binomial(n, k))) == 1
    return {'kappa': str(kappa), 'leading': str(factor(A)), 'C_n': str(simplify(Cn)),
            'Q on intervals, over -kappa*C_n':
                [str(1-(-1)**j*binomial(n-1, j)) for j in range(1, w+1)]}


res = {'n=5': run(5, R(-144, 5)), 'n=7': run(7, R(-5760, 7)),
       'general': {f'n={n}': general(n) for n in (5, 7, 9, 11)}}
txt = json.dumps(res, indent=1, sort_keys=True) + '\n'
if '--check' in sys.argv:
    assert open(sys.argv[sys.argv.index('--check')+1]).read() == txt
    print('match')
else:
    print(txt, end='')
