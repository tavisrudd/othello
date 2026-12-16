from mpmath import *
import numpy as np
mp.dps=60
def herm(M):
    # probabilists' Gauss-Hermite via numpy start + Newton
    x0=np.polynomial.hermite_e.hermegauss(M)[0]; xs=[];ws=[]
    for x in x0:
        x=mpf(float(x))
        for _ in range(8):
            a,b=mpf(1),x
            # normalized recurrence
            for k in range(1,M): a,b=b,(x*b-sqrt(mpf(k))*a)/sqrt(mpf(k+1))
            d=sqrt(mpf(M))*a; dx=b/d; x-=dx
            if abs(dx)<mpf(10)**-50: break
        xs.append(x); ws.append(1/(M*a*a))   # a = normalized h_{M-1}
    return xs,ws
def R(n,m):
    N=2*m; nodes=3*m+2
    xs,ws=herm(nodes); tot=mpf(0)
    n=mpf(n)
    for x,w in zip(xs,ws):
        if x<0: continue
        T=mpc(0,x)  # variance -1
        u=T/sqrt(n)
        # moments of (W+T)^j = n^{j/2} E(g+u)^j, recurrence mu_{j+1}=u mu_j + j mu_{j-1}
        mu=[mpf(1),u]
        for j in range(1,3*N): mu.append(u*mu[j]+j*mu[j-1])
        a=[mu[3*k]*n**(mpf(k)/2)/factorial(k) for k in range(N+1)]  # (n^{3/2}/n)^k
        # p = a^n
        p=[mpf(1)]
        for k in range(1,N+1):
            p.append(sum(((n+1)*i-k)*a[i]*p[k-i] for i in range(1,k+1))/k)
        tot+= (1 if x==0 else 2)*w*re(p[N])
    b1=3*(n-1)*(n-2)
    return factorial(m)*tot/b1**m
print('sanity R_1=',nstr(R(50,1),15))
ts=findroot(lambda t:-log(1-t)-2*t,0.8); cs=(18*ts*(1-ts))**-0.5
print('t*',nstr(ts,8),'c*',nstr(cs,8))
for n,m in((400,12),(400,10),(1600,23),(1600,21),(6400,47),(6400,43),(14400,70),(14400,64)):
    c=m/sqrt(mpf(n)); t=(1+sqrt(1-4/(18*c*c)))/2
    F=-log(1-t)-2*t; A=exp(-1+15*c*c*((1-t)**2-1))/sqrt(2*t-1); r=n*A*exp(m*F)
    v=R(n,m); pred=exp(15*c*c)*(1+r)
    print(n,m,'c',nstr(c,5),'r',nstr(r,5),'R exact',nstr(v,8),'pred',nstr(pred,8),'ratio',nstr(v/pred,6),'(ratio-1)*sqrt m',nstr((v/pred-1)*sqrt(m),4),flush=True)
