import numpy as np, sys
rng=np.random.default_rng(11)
F={5:None,6:None}
for n in (5,6):
    res={}
    for b in (0,2):
        cnt=tot=0;ab=0;s2=0;R=40 if b else 60;h=.004
        for _ in range(R):
            N=100000
            if b==0:x=rng.normal(size=(N,n))
            else:
                A=rng.normal(size=(N,n,n))+1j*rng.normal(size=(N,n,n));x=np.linalg.eigvalsh((A+np.conj(np.swapaxes(A,1,2)))/2)
            x-=x.mean(1,keepdims=True);x/=np.linalg.norm(x,axis=1)[:,None];t=(x**3).sum(1)
            cnt+=(abs(t)<h).sum();tot+=N;ab+=abs(t).sum();s2+=(t*t).sum()
        res[b]=(cnt/tot/(2*h),(cnt**.5)/tot/(2*h),ab/tot,s2/tot)
    print(n,'beta:(f(0),se,E|T|,ET^2)',res)
