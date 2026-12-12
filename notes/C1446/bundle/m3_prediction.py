# C1446: what the candidate closed form predicts for the form constant on the Gamma_0(3)+ family.
# If Y = E_beta0 with omega_Y(note) = rho * dt^dx/(2y+txy... ) and torus period Phi0 = rho*(2 pi)^2*a(tau0)^2*kappa,
# then 2T = |Phi0| (tau0 = i sqrt2) or 4T = |Phi0| (tau0 = i/sqrt2).  Prints |Phi0|/(pi^2 a^2) under the candidate D.
# usage: uv run --with mpmath python m3_prediction.py
import mpmath as mp
mp.mp.dps=50
D=mp.gamma(mp.mpf(1)/8)*mp.gamma(mp.mpf(3)/8)/(6*mp.pi*mp.gamma(mp.mpf(5)/8)*mp.gamma(mp.mpf(7)/8))
T=mp.pi**2*D/20
def a(q): return mp.nsum(lambda m,n: q**(m*m+m*n+n*n),[-mp.inf,mp.inf],[-mp.inf,mp.inf])
for name,tau,mult in (('i*sqrt2',mp.sqrt(2),2),('i/sqrt2',1/mp.sqrt(2),4)):
    A=a(mp.exp(-2*mp.pi*tau)); val=mult*T/(mp.pi**2*A**2)
    print(name,'|Phi0| = %dT'%mult,' |Phi0|/(pi^2 a^2) =',mp.nstr(val,30),' minpoly(deg<=8):',mp.findpoly(val,8,maxcoeff=2000,tol=1e-30),' of square:',mp.findpoly(val**2,4,maxcoeff=10**6,tol=1e-30))
# closed forms: the candidate D is equivalent to d5 = (4/25)(3 sqrt3 - sqrt2) a(i sqrt2)^2 = (4/25)(3 sqrt3 - sqrt2) 3F2(1/3,1/2,2/3;1,1;z0)
s2,s3,s6=mp.sqrt(2),mp.sqrt(3),mp.sqrt(6)
A1=a(mp.exp(-2*mp.pi*s2)); z0=(12501-4914*s6)/31250
F=mp.hyp3f2(mp.mpf(1)/3,mp.mpf(1)/2,mp.mpf(2)/3,1,1,z0)
k=s2-1; K=mp.ellipk(k*k)
print('D - (4/25)(3sqrt3-sqrt2) a^2   =',mp.nstr(D-mp.mpf(4)/25*(3*s3-s2)*A1**2,5))
print('a(i sqrt2)^2 - 3F2(z0)         =',mp.nstr(A1**2-F,5))
print('D - 16(sqrt2-1)K^2/(3pi^2)     =',mp.nstr(D-16*k*K**2/(3*mp.pi**2),5))
x0=(68-27*s6)/500
print('algebraic identity (4/25)(3sqrt3-sqrt2)*sqrt((1-k^2k\'^2)/(1+8x0))*4/pi^2... ratio check:',mp.nstr((mp.mpf(4)/25*(3*s3-s2))*mp.sqrt((1-k*k*(1-k*k))/(1+8*x0))*4*3/(16*k),30))
print('P0 = D/16; (3sqrt3-sqrt2) a^2/(100 P0) =',mp.nstr((3*s3-s2)*A1**2/(100*D/16),30))
