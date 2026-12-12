# C1446: second hop F1 -> FT, exact.  t2 = (f - c(t1))/(t1 (t1-ta)(t1-tb)),  f = (Y1 + a (u-u0))/((u-u0)(u-9/20)),
# c quadratic with c(0)=0, c(ta)=f_+ = (-40 sqrt3 + 40 i)/27, c(tb)=5 sqrt3/108.   The level sets are
# z^2 = Q4(t1;t2) and omega_model = du^dx/y = +-86400 dt2^dt1/sqrt(Q4).   PARI over Q(zeta_12).
# usage: uv run --with cypari2 python hop2_exact.py
import cypari2
pari=cypari2.Pari(); pari.allocatemem(256*10**6,512*10**6,silent=True)
gp=pari
gp("t2;t1;y;w")
gp("z=Mod(w,w^4-w^2+1)")            # zeta_12
gp("ii=z^3; s3=2*z-z^3")            # i, sqrt3  (zeta12 = (sqrt3+i)/2)
gp("ta=16/135; tb=2/135; fp=(-40*s3+40*ii)/27; mb=5*s3/108")
gp("N(t1,m)=1048576*m^4+5598720000*s3*m^3*t1^3-221184000*s3*m^3*t1^2+3542940000000*m^2*t1^5-186624000000*m^2*t1^4+249112968750000*s3*m*t1^7-9841500000000*s3*m*t1^6+17515755615234375*t1^9-2075941406250000*t1^8+246037500000000*t1^7")
gp("cc=polinterpolate([0,ta,tb],[0,fp,mb],t1)")
gp("e=(t1-ta)*(t1-tb)")
gp("NT=N(t1,t2*t1*e+cc)")
gp("Q4=NT/(t1^4*e^2)")
print('Q4 polynomial in t1:',gp("type(Q4)"),gp("poldegree(Q4,t1)"),' denominator check:',gp("denominator(Q4)==1"))
gp("a4=polcoeff(Q4,4,t1);a3=polcoeff(Q4,3,t1);a2=polcoeff(Q4,2,t1);a1=polcoeff(Q4,1,t1);a0=polcoeff(Q4,0,t1)")
gp("II=12*a4*a0-3*a3*a1+a2^2; JJ=72*a4*a2*a0+9*a3*a2*a1-27*a4*a1^2-27*a0*a3^2-2*a2^3")
gp("DD=4*II^3-JJ^2")
print('deg I,J,Disc in t2:',gp("poldegree(II,t2)"),gp("poldegree(JJ,t2)"),gp("poldegree(DD,t2)"))
print('lead a4 =',gp("a4"))
fa=gp("lift(factor(DD*Mod(1,w^4-w^2+1)))") if False else None
print('gcd(I,J) =',gp("lift(gcd(II,JJ))"))
print('Disc factorisation over Q(zeta12):')
print(gp("nffactor(nfinit(subst(w^4-w^2+1,w,y)), subst(subst(lift(DD/pollead(DD,t2)),w,y),t2,x))"))
# Moebius t = t2/(t2-p): IV* at 0 and infinity, I6 at 1
gp("p=-polcoeff(lift(gcd(DD,deriv(DD,t2))/1),0,t2)") if False else None
gp("p=(455625/112)*z^3-(1366875/224)*z")
gp("b1=-21961125/5096*z^3-6287625/2548*z; b0=-19057142109375/7990528*z^2-3363025078125/1997632")
print('check IV* at p: I(p),J(p) =',gp("subst(II,t2,p)"),gp("subst(JJ,t2,p)"))
gp("prodt=b0/(b0+p*b1+p^2); sumt=(2*b0+p*b1)/(b0+p*b1+p^2)")   # t+ t-, t+ + t-  for t=t2/(t2-p)
print('t+ t- =',gp("lift(prodt)"),'  t+ + t- =',gp("lift(sumt)"))
print('numeric:',gp("subst(lift(prodt),w,exp(I*Pi/6))"),gp("subst(lift(sumt),w,exp(I*Pi/6))"))
