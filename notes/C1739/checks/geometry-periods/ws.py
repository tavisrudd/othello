import numpy as np
g=np.array([[2,6,15,20,15],[6,6,15,30,30],[15,15,10,20,30],[20,30,20,10,15],[15,30,30,15,6]],dtype=np.int64)
u=np.array([-2,3,-2,1,0]);v0=np.array([-2,-1,1,0,0]);Q=lambda x:int(x@g@x)//2
v=v0-Q(v0)*u
M=np.array([e-int(e@g@v)*u-int(e@g@u)*v for e in np.eye(5,dtype=np.int64)])
import itertools
out=[]
for target,div in ((9,9),(-9,9),(-15,15),(15,15),(-3,3),(3,3),(5,5),(-5,5)):
    C=np.stack(np.meshgrid(*[np.arange(div)]*5,indexing='ij'),-1).reshape(-1,5); m=C@M
    ok=~((m@g)%div).any(1); m=m[ok]; q=(np.einsum('ij,jk,ik->i',m,g,m))//2
    m=m[(target-q)%(div*div)==0][:4]
    for x in m:
        w=x+div*u+((target-Q(x))//div)*v; assert Q(w)==target; out.append(w.tolist())
    print('#',target,len(m))
open('W.g','w').write('W:='+str(out)+';;\n')
