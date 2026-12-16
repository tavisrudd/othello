import random, sys, itertools
from math import ceil
random.seed(5)
NEG=-10**9
class Env:
    def __init__(s,V,S,R): s.V=V;s.S=S;s.R=R;s.lists=0;s.q=None
    def new(s): s.lists+=1; return [[0]*(s.R+1) for _ in range(s.S+1)]
    def app(s,g,menu): # menu list of (x,y,reward*q)
        S,R=s.S,s.R; n=[r[:] for r in g]
        for a,b,w in menu:
            assert a+b>0 and w>=s.q
            for x in range(a,S+1):
                gx=g[x-a]; nx=n[x]
                for y in range(b,R+1):
                    t=gx[y-b]+w
                    if t>nx[y]: nx[y]=t
        return n
    def read(s,g): return max(s.q*s.V[x][y]+g[s.S-x][s.R-y] for x in range(s.S+1) for y in range(s.R+1))
def rnd(S,R):
    h=sorted((random.randint(0,R+1) for _ in range(S+1)),reverse=True)
    if random.random()<.3: h=[max(0,min(R+1,random.randint(R//2,R+1)-x)) for x in range(S+1)]; h=sorted(h,reverse=True)
    V=[[int(y>=h[x]) for y in range(R+1)] for x in range(S+1)]; V[0][0]=0; return V
def adaptive(env,q):
    S,R=env.S,env.R; env.q=q
    d=0
    while (q+1)*d+q*(q+1)//2<=S: d+=1
    L=ceil(d/q); assert L==int(S/(q*(q+1))+.5) or abs(S/(q*(q+1))+.5-L)<1e-9
    F=[[None]*(R+1) for _ in range(S+1)]
    VB=env.V[S][R]; F[0][0]=VB; F[S][R]=0
    g=env.new(); 
    for i in range(1,S+1):
        g=env.app(g,[(1,0 if i<=d else 1,q)])
        x=i;y=max(0,i-d)
        F[x][y]=env.read(g)//q*1-i if (env.read(g)%q==0) else 1/0
    blocks=[list(range(d))[i*q:(i+1)*q] for i in range(L)]
    for bl in blocks:
        g=env.new(); l=bl[0]; p={x:q+(x-l) for x in bl}
        g=env.app(g,[(x,1,p[x]) for x in bl])
        for j in range(R):
            if j: g=env.app(g,[(0,1,q)])
            r=env.read(g)-j*q; suc=[x for x in bl if r==q+p[x] and r>max(q,p[bl[-1]])]
            for x in bl: F[x][1+j]=int(bool(suc) and x<=suc[0])
    if F[d][0]==0:
        for x in range(d,S+1):
            for y in range(R+1): F[x][y]=0
    else:
        t=max(i for i in range(S-d+1) if F[d+i][i])
        for x in range(d,S+1):
            for y in range(R+1):
                if x<=d+t and y<=t: F[x][y]=1
                elif x>d+t and y>t: F[x][y]=0
        for side in ('r','u'):
            w,hh=(S-d-t,t+1) if side=='r' else (t+1,R-t)
            if w<=0 or hh<=0: continue
            g=env.new(); j=h=0; 
            def menu(j): return [(1,0,q),(d+t+1-j,t-j,q+1)] if side=='r' else [(0,1,q),(d+t-j,t+1-j,q+1)]
            g=env.app(g,menu(0)); jobs=1
            while True:
                x,y=(d+t+1+h,t-j) if side=='r' else (d+t-j,t+1+h)
                ok=env.read(g)-jobs*q>q
                assert ok==bool(env.V[S-x][R-y]),('misread',S,R,q,side,j,h)
                if side=='r':
                    if ok:
                        for yy in range(y+1): F[x][yy]=1
                    else:
                        for xx in range(x,S+1): F[xx][y]=0
                else:
                    if ok:
                        for xx in range(d,x+1): F[xx][y]=1
                    else:
                        for yy in range(y,R+1): F[x][yy]=0
                if ok: h+=1; new=[(1,0,q)] if side=='r' else [(0,1,q)]
                else: j+=1; new=menu(j) if j<=t else None
                if j>t or (side=='r' and d+t+1+h>S) or (side=='u' and t+1+h>R): break
                g=env.app(g,new); jobs+=1
    for x in range(S+1):
        for y in range(R+1): assert F[x][y]==env.V[S-x][R-y],(S,R,q,x,y,F[x][y])
    return env.lists,L
mx={}
for S in range(1,15):
    for R in {S,S+1,S+4}:
        for q in range(1,8):
            for _ in range(12):
                n,L=adaptive(Env(rnd(S,R),S,R),q); assert n<=L+3; mx[(S,q)]=max(mx.get((S,q),0),n)
print('adaptive correct; max lists minus L:',max(v-int(S/(q*(q+1))+.5) for (S,q),v in mx.items()))
for n in (5,):
    r=max(adaptive(Env(rnd(n*n,n*n),n*n,n*n),n)[0] for _ in range(25)); print('s=r=n^2,q=n',n,'lists',r)
