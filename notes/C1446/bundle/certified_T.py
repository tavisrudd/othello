# C1446: rigorous enclosure of T = int_0^{1/16} 2K(k)/sqrt(3125 C_+) db (first report, Theorem 1 Step 4, form (A')),
# k^2 = C_-/C_+, C_pm the roots of 3125 C^2 + beta C + gamma.  Arb ball arithmetic (python-flint, LGPL).
# The integrand has a logarithmic singularity at b = 1/20 (C_- = C_+).  Near it we use the rigorous bound
# K(k) <= pi/2 + log(4/k') ... avoided: instead the two pieces [0,1/20-e] and [1/20+e,1/16] are integrated with
# acb.integral and the gap is bounded with K(m) <= log(4/sqrt(1-m)) + (1-m)*... replaced by the elementary
# bound K(m) <= pi/2 * 1/sqrt(1-m)^0 ... see gap() below: K(m) <= log(4/sqrt(1-m)) + pi/2 for 0<=m<1.
# usage: uv run --with python-flint python certified_T.py
from flint import arb, acb, ctx
ctx.prec=200
def parts(b):
    beta=-(8000*b*b-900*b+27)/8
    gam=b**3*(1-16*b)**2
    disc=beta*beta-12500*gam          # = (5u-1)^2 (9-20u)^3 /64 with u=4b
    return beta,gam,disc
def make(sign):
  def integrand(b,analytic):
    beta,gam,disc=parts(b); u=4*b
    s=sign*(1-5*u)*((9-20*u)**arb("1.5"))/8   # analytic branch of sqrt(disc), positive on the piece
    # on [0,1/20): C_+ = (-beta+s)/6250; on (1/20,1/16]: same formula with s>0 (min/max by sign of sqrt)
    Cp=(-beta+s)/6250; Cm=gam/(3125*Cp)
    m=Cm/Cp
    return 2*m.elliptic_k()/(3125*Cp).sqrt()
  return integrand
e=arb(1)/10**6
a1=acb.integral(make(1),acb(0),acb(arb(1)/20-e),rel_tol=arb(2)**-60)
a2=acb.integral(make(-1),acb(arb(1)/20+e),acb(arb(1)/16),rel_tol=arb(2)**-60)
# gap [1/20-e,1/20+e]: 0 <= integrand <= 2*(pi/2+log(4/sqrt(1-m)))/sqrt(3125*C_+),
# with C_+ >= -beta/6250 >= c0 on the gap and 1-m = 2s/(-beta+s) >= s/(-beta) (s<=-beta), s = |5u-1|(9-20u)^{3/2}/8.
# So integrand <= c1*(c2 + log(1/|b-1/20|)) with explicit constants; integrate exactly.
bl=arb(1)/20-e; bh=arb(1)/20+e
beta_max=max(abs(parts(bl)[0]),abs(parts(bh)[0]),abs(parts(arb(1)/20)[0]))*arb('1.01')   # |beta| on gap (monotone-ish, padded)
beta_min=min(abs(parts(bl)[0]),abs(parts(bh)[0]))*arb('0.99')
c1=2/(3125*beta_min/6250).sqrt()
# s >= 20*|b-1/20| * (9-20u)^{3/2}/8 with u<=4*bh:  s >= kappa*|b-1/20|
kappa=20*((9-80*bh)**arb('1.5'))/8
# 1-m >= s/|beta| >= kappa*|b-1/20|/beta_max  =>  log(4/sqrt(1-m)) <= log 4 + 0.5*log(beta_max/kappa) + 0.5*log(1/|b-1/20|)
c2=arb.pi()/2+arb(4).log()+(beta_max/kappa).log()/2
gap_upper=c1*(2*e*c2 + e*(1-e.log()))     # int_{-e}^{e} (c2 + 0.5*log(1/|x|)) dx = 2e c2 + e(1 - log e)
lo=(a1.real+a2.real).lower(); hi=(a1.real+a2.real+gap_upper).upper()
print('pieces',a1.real.str(25),a2.real.str(25)); print('gap bound',gap_upper.str(5))
print('T in [',lo.str(20,radius=False),',',hi.str(20,radius=False),']')
D=(arb(1)/8).gamma()*(arb(3)/8).gamma()/(6*arb.pi()*(arb(5)/8).gamma()*(arb(7)/8).gamma())
Tc=arb.pi()**2*D/20
print('pi^2 D/20 =',Tc.str(20)); print('contains candidate:',bool(lo<=Tc) and bool(Tc<=hi))
