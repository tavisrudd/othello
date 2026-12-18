# Independent check: n=8 square (4 groups of 2, complete within and to adjacent groups),
# dth_i = sum_j A_ij sin(th_j-th_i) dt + sqrt(2T) dB. Prediction: mean time to synchrony 1.99 (8T)^(-1/3).
import numpy as np
rng=np.random.default_rng(2024)
g=np.repeat(np.arange(4),2);A=((g[:,None]-g[None])%4!=2).astype(float);np.fill_diagonal(A,0)
def run(T,paths=3000):
    th=np.tile(g*np.pi/2,(paths,1)).astype(float);t=np.zeros(paths);done=np.zeros(paths,bool);tt=0.
    scale=(8*T)**(-1/3);dt=min(.01,scale/2000)
    while not done.all() and tt<40*scale:
        a=~done;x=th[a];s,c=np.sin(x),np.cos(x)
        x=x+dt*(c*(s@A)-s*(c@A))+np.sqrt(2*T*dt)*rng.normal(size=x.shape);th[a]=x;tt+=dt
        r=np.abs(np.exp(1j*x).mean(1));idx=np.flatnonzero(a)[r>.9];t[idx]=tt;done[idx]=True
    return t[done],done.mean(),scale
for T in (1e-3,1e-4,1e-5):
    t,f,s=run(T);print('T',T,'reached',f,'mean/(8T)^(-1/3) =',round(t.mean()/s,3),'+-',round(t.std()/len(t)**.5/s,3))
