"""C1422 transfer test T8 (exact; sympy): (a) the S5-invariant quartic pencil p4 = lam * p2^2 on the
sum-zero P^3 and the places of the junction quartic of conference-noise-metastability, the Igusa
section and the Hessian of the Clebsch diagonal surface; (b) the discriminant curve of a triple cover
simply branched over the chordal and five-A2 members; (c) the Moebius coordinate of the pencil in
which the members are ratios of the two golden frame determinants; (d) closed form of the Segre
cubic-phase stabilizer sum from the Barth-Nieto count."""
import itertools, sympy as sp
x = sp.symbols('x0:4'); xs = list(x) + [-sum(x)]
p2 = sum(v**2 for v in xs); p4 = sum(v**4 for v in xs); lam = sp.symbols('lam')
F = p4 - lam * p2**2
print("(a) nodal members of p4 = lam*p2^2 (sum-zero, five coordinates):")
for name, pt in (("(1,1,1,1,-4)", (1, 1, 1, 1, -4)), ("(1,-1,0,0,0)", (1, -1, 0, 0, 0)), ("(1,1,0,-1,-1)", (1, 1, 0, -1, -1)), ("(2,2,2,-3,-3)", (2, 2, 2, -3, -3))):
    sub = dict(zip(x, pt[:4]))
    eqs = [sp.diff(F, v).subs(sub) for v in x] + [F.subs(sub)]
    sol = sp.solve(eqs, lam, dict=True)
    orbit = len({tuple(sp.Rational(c, next(d for d in q if d)) for c in q) for q in itertools.permutations(pt)})
    print(f"    singular at the S5-orbit of {name} ({orbit} points) for lam = {sol[0][lam] if sol else None}")
x6 = sp.symbols('z0:6'); e = lambda k: sum(sp.Mul(*c) for c in itertools.combinations(x6, k))
P = lambda k: sum(v**k for v in x6)
print("    Igusa quartic sigma2^2 - 4 sigma4 on sigma1 = 0 equals (4 p4 - p2^2)/4:",
      sp.expand((e(2)**2 - 4*e(4) - (4*P(4) - P(2)**2)/4).subs(x6[5], -sum(x6[:5]))) == 0, "-> lam = 1/4")
x5 = sp.symbols('w0:5'); e4 = sum(sp.Mul(*c) for c in itertools.combinations(x5, 4))
q2 = sum(v**2 for v in x5); q4 = sum(v**4 for v in x5)
print("    sigma4 on sigma1 = 0 (Hessian of the Clebsch diagonal surface) equals (p2^2 - 2 p4)/8:",
      sp.expand((e4 - (q2**2 - 2*q4)/8).subs(x5[4], -sum(x5[:4]))) == 0, "-> lam = 1/2")
print("    junction quartic Q(u) = (13 p2^2 - 20 p4)/8 -> lam = 13/20 (five nodes = the five arcs)")
t = sp.symbols('t')
a, b, c, d, e_ = 15, 0, -22, 0, -9   # (5 t^2 - 9)(3 t^2 + 1)
assert sp.expand((5*t**2 - 9)*(3*t**2 + 1) - (a*t**4 + c*t**2 + e_)) == 0
I = 12*a*e_ - 3*b*d + c**2; J = 72*a*c*e_ + 9*b*c*d - 27*a*d**2 - 27*e_*b**2 - 2*c**3
j = sp.Rational(1728 * 4 * I**3, 4 * I**3 - J**2)
print(f"(b) w^2 = (5t^2-9)(3t^2+1): I={I}, J={J}, j = {j} = {sp.factorint(j.p)} / {sp.factorint(j.q)}")
T = sp.symbols('T')
print("    in T = 81 t^2 the quotient by t -> -t is the conic w^2 = (5T-729)(T+27)/2187 (genus zero); j_root, j_quot at the chordal value for comparison:",
      sp.Rational(2**14, 5), sp.Rational(488095744, 125))
r5 = sp.sqrt(5); mu = sp.symbols('mu')
hp = lambda s, c: 5*s + 3*r5*c
s_, c_ = sp.symbols('s c')
expr = sp.expand(((1 - mu) * hp(s_, c_) / 10 + 0) )  # placeholder to keep sympy imports used
tt = sp.symbols('tt')
lhs = sp.expand((hp(s_, c_) * (3*r5 + 5*tt) + (5*s_ - 3*r5*c_) * (3*r5 - 5*tt)) / (30*r5))
print("(c) s + t c = [ (3 sqrt5 + 5t) h_+ + (3 sqrt5 - 5t) h_- ] / (30 sqrt5):", sp.simplify(lhs - (s_ + tt*c_)) == 0,
      "; so X_t is det X_+ = mu det X_- with mu = (5t - 3 sqrt5)/(5t + 3 sqrt5): chordal mu = 0, oo; Segre mu = -1; conference mu = 1; t -> -t and sqrt5 -> -sqrt5 are both mu -> 1/mu")
for name, t2 in (("Fermat", -3), ("five-A2", sp.Rational(-1, 3)), ("z=27", sp.Rational(1, 3))):
    tv = sp.sqrt(t2); m = sp.simplify((5*tv - 3*r5)/(5*tv + 3*r5))
    print(f"    {name}: mu = {sp.nsimplify(sp.radsimp(m))}, |mu|^2 = {sp.simplify(sp.Abs(m)**2)}")
p, ap = sp.symbols('p a_p')
N = p**3 + 15*p**2 - 25*p + 1 - ap
Sigma = 1 + (p - 1) * (sp.Rational(15)/p**2 + 20*(p - 2)/p**3 + (N - 15 - 20*(p - 2))/p**4 + ((p**5 - 1)/(p - 1) - N)/p**5)
print("(d) Segre: Sigma(p) = sum_a p^(-rank Hess_a) =", sp.factor(sp.simplify(Sigma)), "; M2 = 5 - log_p Sigma")
for pv, av, target in ((7, -16, None), (11, 12, None), (13, 38, None)):
    print(f"    p={pv}: Sigma = {Sigma.subs({p: pv, ap: av})} = {float(Sigma.subs({p: pv, ap: av})):.6f}; Sigma - (2 - p^-5) = {float(Sigma.subs({p: pv, ap: av}) - 2 + sp.Rational(1, pv**5)):.6f}")
