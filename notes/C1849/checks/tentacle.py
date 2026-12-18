# Split-square reduced energy, units s^2=1, equal mobility: E = tau(x^2+y^2)+z^2+xyz (descent).
# Prediction: with p=x+y, q=x-y, a start at height z0>0 multiplies p by e^{-z0/2}, q by e^{+z0/2}
# before z relaxes. So the (x,y)-area of the basin at height z0 is constant (= area of the 2D basin)
# until z0 ~ log(1/tau), then decays. Basin volume ~ 2*Area*log(1/tau): mostly in the arms.
import numpy as np
rng=np.random.default_rng(8)
def two_d(u,v):                      # u'=-u+u v^2, v'=-v+u^2 v ; basin of 0
    st=np.zeros(len(u),int)
    for _ in range(6000):
        a=st==0
        if not a.any(): break
        U,V=u[a],v[a]; m=np.maximum(np.abs(U),np.abs(V)); h=.02/(1+m*m)
        f=lambda U,V:(-U+U*V*V,-V+U*U*V)
        k1=f(U,V);k2=f(U+h/2*k1[0],V+h/2*k1[1]);U=U+h*k2[0];V=V+h*k2[1];u[a],v[a]=U,V
        s=np.zeros(a.sum(),int);P=U*U+V*V;s[P<.5]=1;s[(P-U*U*V*V<0)]=-1;st[a]=s
    return st==1
def basin(x,y,z,tau):
    alive=np.ones(len(x),bool);t=0.;T=14+np.abs(z).max()/2
    X=np.c_[x,y,z].copy()
    f=lambda P:-np.c_[2*tau*P[:,0]+P[:,1]*P[:,2],2*tau*P[:,1]+P[:,0]*P[:,2],2*P[:,2]+P[:,0]*P[:,1]]
    tl=np.zeros(len(x));act=np.arange(len(x))
    while len(act):
        P=X[act];h=(.05/(2+np.abs(P).max(1)))[:,None]
        k1=f(P);k2=f(P+h/2*k1);k3=f(P+h/2*k2);k4=f(P+h*k3);P=P+h/6*(k1+2*k2+2*k3+k4);X[act]=P;tl[act]+=h[:,0]
        E=tau*(P[:,0]**2+P[:,1]**2)+P[:,2]**2+P.prod(1);dead=E<0;alive[act[dead]]=False
        act=act[~dead&(tl[act]<T)]
    ok=np.flatnonzero(alive);r=np.zeros(len(x),bool)
    r[ok]=two_d(X[ok,0]/(2*tau**.5),X[ok,1]/(2*tau**.5));return r
N=40000
u=rng.uniform(-5,5,(400000,2));A0=two_d(u[:,0].copy(),u[:,1].copy()).mean()*100;print('2D basin area A0 (units u,v)',round(A0,3))
for tau in (1e-2,1e-3,1e-4):
    L=np.log(1/tau);row=[]
    zs=np.array([0,1,2,4,6,8,10,12,14,17,20.])
    for z0 in zs:
        g=2*tau**.5;Pm=min(8*g*np.exp(z0/2),3*z0+8*g);Qm=8*g*np.exp(-z0/2)
        p=rng.uniform(-Pm,Pm,N);q=rng.uniform(-Qm,Qm,N)
        row.append(basin((p+q)/2,(p-q)/2,np.full(N,z0),tau).mean()*4*Pm*Qm/2/(4*tau*A0))
    row=np.array(row);vol=2*np.trapezoid(row,zs)
    print('tau',tau,'log(1/tau)',round(L,2),'area/area_2D by z0',dict(zip(zs.tolist(),row.round(2).tolist())),'arm length (both sides)',round(vol,2))
