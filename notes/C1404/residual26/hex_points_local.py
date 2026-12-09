"""Are the 4 conjugate points where each hexagon cone meets V(RQ) on R?  Numerical local test (60 digits):
Jacobian kernel of the 36 quadrics at the point, and min-norm Newton from start = p + delta*w (w random,
tangent to the kernel): landing distance / delta^2 bounded and final residual < 1e-50 => the germ of V(RQ) at p is positive-dimensional
in the kernel directions (a point of the 3-dim component R); an isolated cone line would pull back by ~delta."""
import json, re, mpmath as mp, sympy as sp, random
mp.mp.dps = 60
X = sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4'); u = sp.symbols('u1:5')
qs = [sp.sympify(s) for s in json.load(open('quadrics_Q.json'))['quadrics']]
Jq = [[sp.diff(q, x) for x in X] for q in qs]
fq = sp.lambdify(X, qs, 'mpmath'); fj = sp.lambdify(X, Jq, 'mpmath')
d = json.load(open('pieces.json')); rnd = random.Random(5)
comps = [l.split(' ', 4) for l in open('pieces_on_RQ.out') if l.startswith('COMP hex')]
out = []
for _, name, dim, deg, gens in comps:
    i = int(name[3:]); V = sp.Matrix([[sp.Rational(c) for c in v] for v in d['hexes'][i]]); basis = []
    for row in V.tolist():
        if sp.Matrix(basis + [row]).rank() > len(basis): basis.append(row)
    G = [sp.sympify(g.replace('^', '**')) for g in gens.strip().split(',')]
    sols = sp.solve_poly_system([g.subs(u[3], 1) for g in G], *u[:3])
    for s in sols:
        uv = [sp.N(v, 70) for v in s] + [1]
        p = mp.matrix([mp.mpmathify(str(sp.re(sum(uv[a] * basis[a][k] for a in range(4)).evalf(70)))) + 1j * mp.mpmathify(str(sp.im(sum(uv[a] * basis[a][k] for a in range(4)).evalf(70))))
                       for k in range(12)])
        p = p / mp.norm(p)
        res = max(abs(v) for v in fq(*p))
        J = mp.matrix(fj(*p)); U, S, Vh = mp.svd_c(J)
        sv = [S[k] for k in range(12)]; ker = sum(1 for v in sv if abs(v) < mp.mpf(10) ** -40)
        ratios = []
        for delta in (mp.mpf('1e-6'), mp.mpf('1e-9')):
            w = sum((mp.mpf(rnd.gauss(0, 1)) * Vh.H[:, kk] for kk in range(12) if abs(S[kk]) < mp.mpf(10) ** -40), mp.zeros(12, 1))
            w = w / mp.norm(w); z = p + delta * w; z0 = z.copy()
            for _ in range(30):
                f = mp.matrix(fq(*z)); Jz = mp.matrix(fj(*z))
                if mp.norm(f) < mp.mpf(10) ** -50: break
                Uz, Sz, Vz = mp.svd_c(Jz); step = mp.zeros(12, 1)
                for k in range(12):
                    if k in sorted(range(12), key=lambda j: -abs(Sz[j]))[:9]:
                        step += Vz.H[:, k] * ((Uz[:, k].H * f)[0] / Sz[k])
                z = z - step
            ratios.append((mp.nstr(mp.norm(z - z0) / delta ** 2, 3), mp.nstr(mp.norm(mp.matrix(fq(*z))), 2)))
        out.append((name, mp.nstr(res, 2), ker, ratios))
        print(out[-1])
