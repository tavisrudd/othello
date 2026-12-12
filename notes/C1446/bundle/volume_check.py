# C1446: numerical test of I4 = 6 T^2, I4 = int_{C^2} d^2b d^2c / |Disc(b,c)| (volume identity).
# usage: uv run --with numpy python volume_check.py N   (Gauss-Legendre order per panel)
import numpy as np, sys
def agm(a,b):
    for _ in range(40):
        a,b=(a+b)/2, np.sqrt(a*b)
        # choose sqrt branch closest to a
        b=np.where(np.abs(a-b)>np.abs(a+b),-b,b)
    return a
def A(b):
    beta=-(8000*b**2-900*b+27)/8
    gam=b**3*(1-16*b)**2
    s=np.sqrt(beta**2-4*3125*gam+0j)
    C1=(-beta+s)/6250; C2=(-beta-s)/6250
    sw=np.abs(C1)<np.abs(C2)
    Cp=np.where(sw,C2,C1); Cm=gam/(3125*Cp)  # product of roots; avoids cancellation near b=0
    k=np.sqrt(Cm/Cp); k=np.where(k.real<0,-k,k)
    kp=np.sqrt(1-k*k); kp=np.where(kp.real<0,-kp,kp)
    K=np.pi/(2*agm(np.ones_like(k),kp)); Kp=np.pi/(2*agm(np.ones_like(k),k))
    return 4*np.abs((K*np.conj(Kp)).real)/(3125*np.abs(Cp))
def gl(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return (a+b)/2+(b-a)/2*x, (b-a)/2*w
n=int(sys.argv[1])
tot=0
# upper half plane, polar; theta panels refined near 0 and pi via substitution theta = pi*(3t^2-2t^3)
t,wt=gl(0,1,n); th=np.pi*(3*t**2-2*t**3); wth=wt*np.pi*6*t*(1-t)
edges=[0,0.05,0.0625,0.1125,0.3,1.0]
for a,b in zip(edges[:-1],edges[1:]):
    # endpoint-clustering substitution in r too
    u,wu=gl(0,1,n); r=a+(b-a)*(3*u**2-2*u**3); wr=wu*(b-a)*6*u*(1-u)
    R,TH=np.meshgrid(r,th,indexing='ij')
    tot+=np.sum(A(R*np.exp(1j*TH))*R*np.outer(wr,wth))
# tail r>1: r=s^-2, s in (0,1)
s,ws=gl(0,1,n); R,TH=np.meshgrid(s**-2,th,indexing='ij')
tot+=np.sum(A(R*np.exp(1j*TH))*np.outer(2*s**-5*ws,wth))
I4=2*tot
T=np.pi**2*0.6061151963646198/20
print(n,I4,I4/T**2)
