# C1389 stage 0: Frobenius shadows (ELS arXiv:2412.02015 Def 2.8) of the global cubic twist
#   X'_t : G_t(l, l^s, l^{s^2}) = 0,  G_t = x^4+y^4+z^4+(t-2)(x^2y^2+x^2z^2+y^2z^2),
# with l the linear form of ELS Cor 4.6 over K = Q(zeta7)^+ and s a generator of Gal(K/Q).
# Usage: sage twisted_shadow.sage T1,T2,.. P1,P2,.. OUT.json
# Per (t,p): #X'(F_p), #J(F_p)=L(1), order of the shadow 4*X'(F_p) - N*K (Sage Hess Jacobian),
# order re-checked by Riemann-Roch (o*D principal, (o/q)*D not), L-polynomial re-checked by
# direct point counts over F_p, F_p^2, F_p^3. Ergodis has no curve/Jacobian arithmetic
# (ergodis docs/computational-mathematics.md routes Jacobians to PARI/Sage), hence Sage.
import sys, json
Qa.<a> = QQ[]
Kf.<al> = NumberField(a^3 + a^2 - 2*a - 1)   # alpha = zeta7 + zeta7^-1
sig = Kf.hom([al^2 - 2])
assert sig(sig(sig(al))) == al and sig(al) != al
S.<x,y,z,t> = Kf[]
l0 = (-1+al+al^2)*x + (1+al)*y + (-1-al^2)*z
def conj(f, h): return f.map_coefficients(h)
l1 = conj(l0, sig); l2 = conj(l1, sig)
def G(X,Y,Z,tt): return X^4+Y^4+Z^4+(tt-2)*(X^2*Y^2+X^2*Z^2+Y^2*Z^2)
Ft = G(l0,l1,l2,t)
QS.<x,y,z,t> = QQ[]
Fq = QS({e: QQ(c) for e,c in Ft.dict().items()})   # fails if coefficients not rational
M = matrix(Kf, [[l.monomial_coefficient(v) for v in (S.gen(0),S.gen(1),S.gen(2))] for l in (l0,l1,l2)])
detM2 = QQ(M.det()^2)
def shadow(tt, p):
    F = Fq.subs(t=tt)
    den = F.denominator(); F = F*den
    k = GF(p); P3.<X,Y,Z> = k[]
    Fp = P3({(e[0],e[1],e[2]): k(c) for e,c in F.dict().items()})
    if Fp.total_degree()!=4: return None
    C = Curve(Fp)
    if not C.is_smooth(): return None
    # choose a projective frame with (0:1:0) off the curve so the chart z=1 has degree 4 in v
    for (A,B,Cc) in [(X,Y,Z),(X,Z,Y),(Y,X,Z),(X,Y+X,Z),(X,Y+Z,Z),(X,Y+X+Z,Z),(X,Y+2*X+Z,Z),(X,Y+X+2*Z,Z)]:
        Fc = Fp(A,B,Cc)
        if Fc.monomial_coefficient(Y^4) != 0: break
    else:
        return None
    Kx.<u> = FunctionField(k); R.<V> = Kx[]
    f = Fc(u, V, 1)
    assert f.degree() == 4
    Lf.<v> = Kx.extension(f)
    assert Lf.genus() == 3
    pls = Lf.places(1)
    N = len(pls)
    Lp = Lf.L_polynomial(); h = Lp(1)
    assert N == p + 1 + Lp.list()[1]
    def count(kk):
        q = p^kk; Fq.<w> = GF(q); RR.<T> = Fq[]
        c = 0
        for xv in Fq:
            g = Fp(xv, T, 1); c += len(g.roots()) if g != 0 else q
        g = Fp(T, 1, 0); c += len(g.roots())          # z=0, y=1
        c += 1 if Fp(1,0,0) == 0 else 0               # (1:0:0)
        return c
    Lc = Lp.list(); assert len(Lc) == 7
    # #X(F_{p^k}) = p^k + 1 - sum alpha_i^k ; Newton from reversed L-poly coefficients
    cs = [Lc[1], Lc[2], Lc[3]]
    s1 = -cs[0]; s2 = s1*(-cs[0]) - 2*cs[1]; s3 = -(cs[0]*s2 + cs[1]*s1 + 3*cs[2])
    for kk, sk in ((1, s1), (2, s2), (3, s3)):
        assert count(kk) == p^kk + 1 - sk, (p, kk)
    if N == 0:
        o = 1
    else:
        can = Lf(u).differential().divisor()
        assert can.degree() == 4
        D = 4*sum(pls) - N*can
        J = Lf.jacobian()
        o = J(D).order()
        assert (o*D).dimension() == 1 and all(((o//q)*D).dimension() == 0 for q in prime_divisors(o))
    return dict(t=str(tt), p=int(p), inert=bool(p%7 in (2,3,4,5)), npts=int(N), J=int(h),
                Jfac=str(factor(h)), order=int(o), ordfac=str(factor(o)) if o>1 else "1",
                Lpoly=str(Lp))
if __name__ == "__main__" and len(sys.argv) > 2:
    ts = [QQ(s) for s in sys.argv[1].split(',')]
    ps = [int(s) for s in sys.argv[2].split(',')]
    outpath = sys.argv[3]
    out = []
    for tt in ts:
        for p in ps:
            if p in (2,7): continue
            r = shadow(tt, p)
            if r is None: continue
            out.append(r); print(json.dumps(r), flush=True)
    with open(outpath, 'w') as fh:
        json.dump(dict(schema='c1389-twisted-shadow-v1', sage=str(version()), detM2=str(detM2.factor()), rows=out), fh, indent=1, sort_keys=True)
        fh.write('\n')
