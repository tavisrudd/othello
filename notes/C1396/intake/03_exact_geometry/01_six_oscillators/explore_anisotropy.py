import numpy as np
C=np.array([[0,1,1,1,1,1],[1,0,1,-1,-1,1],[1,1,0,1,-1,-1],[1,-1,1,0,1,-1],[1,-1,-1,1,0,1],[1,1,-1,-1,1,0]])
ang=np.array([0,-1,-1,0,1,1])*np.pi/3
for t in np.linspace(1,(1+np.sqrt(5))/2,12):
 d=6-2*(t-1/t);r=2/(d+np.sqrt(d*d+4));k=(r+1/r)/2-(t+1/t);q=(t*t-1)/(t*t-r*r);p=r*r*q; a,b=np.sqrt([p,q]);w=np.array([a,b,-a,-b,-a,b]);A=np.sqrt(1-w*w);X=np.array([A*np.cos(ang),A*np.sin(ang),w]).T
 Z=np.array([[-np.sin(ang),np.cos(ang),np.zeros(6)],[-w*np.cos(ang),-w*np.sin(ang),A]]).transpose(2,0,1);h=np.einsum('ij,ij->i',X,C@X)-k*w*w
 H=np.zeros((12,12));
 for i in range(6):
  H[2*i:2*i+2,2*i:2*i+2]=h[i]*np.eye(2)+k*np.diag([0,A[i]**2]);
  for j in range(6):
   if i!=j:H[2*i:2*i+2,2*j:2*j+2]=-C[i,j]*(Z[i]@Z[j].T)
 print(t,k,np.round(np.linalg.eigvalsh(H)[:5],9))
