import numpy as np
rng=np.random.default_rng(1)
off=lambda A:A-np.diag(np.diag(A))
def val(Z): 
    w=np.linalg.eigvalsh(Z); return np.log1p(w).sum() if w[0]>-1 else -np.inf
for n in (4,5,6,8):
    ok=0;bad=[];viol=0.
    for _ in range(40):
        A=off(rng.normal(size=(n,n)));Z=(A+A.T);Z/=np.linalg.norm(Z)
        f=val(Z);h=.02
        for it in range(40000):
            w,V=np.linalg.eigh(Z);G=off((V/(1+w))@V.T);G=(G+G.T)/2;G-=np.sum(G*Z)*Z
            g=np.linalg.norm(G)
            if g<1e-8:break
            # forward step along the gradient, halved until log det increases
            while True:
                Y=Z+h*G;Y/=np.linalg.norm(Y);fy=val(Y)
                if fy>=f-1e-14 or h<1e-12:break
                h/=2
            Z,f=Y,fy;h=min(1.5*h,.2)
        s=np.where(Z[0]>=0,1,-1);s[0]=1
        e=np.linalg.norm(Z-off(np.outer(s,s))/np.sqrt(n*(n-1)))
        ok+=e<1e-5
        if e>=1e-5:bad.append((round(e,4),it,float(g),np.round(np.linalg.eigvalsh(Z),3).tolist()))
    print(n,ok,"of 40; first other:",bad[:1])
