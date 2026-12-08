import sympy as s,itertools as it
C=s.Matrix([[0,1,1,1,1,1],[1,0,1,-1,-1,1],[1,1,0,1,-1,-1],[1,-1,1,0,1,-1],[1,-1,-1,1,0,1],[1,1,-1,-1,1,0]])
P=[]
for S in it.combinations(range(6),2):
 for T in it.combinations(set(range(6))-set(S),2):
  if C.extract(S,T).det()==0:P.append((S,T))
print('boundary pairs',len(P))
G=[]
for p in it.permutations(range(6)):
 d=(1,)+tuple(int(C[p[0],p[j]]) for j in range(1,6))
 if all(d[i]*d[j]*C[p[i],p[j]]==C[i,j] for i in range(6) for j in range(i+1,6)):G.append((p,d))
print('orbit of pair',len({(tuple(sorted(p[i] for i in P[0][0])),tuple(sorted(p[i] for i in P[0][1]))) for p,d in G}))
S,T=P[0]; print(S,T)
z0=s.zeros(6,1);w0=s.zeros(6,1)
for i,v in zip(S,C.extract(T,S).nullspace()[0]):z0[i]=v
for i,v in zip(T,C.extract(S,T).nullspace()[0]):w0[i]=v
z0=z0/z0[S[0]]; w0=w0/w0[T[0]]
print('point',list(z0),list(w0))
u=s.symbols('u:10');z=s.Matrix([1 if i==S[0] else u[list(set(range(6))-{S[0]}).index(i)] for i in range(6)])
w=s.Matrix([1 if i==T[0] else u[5+list(set(range(6))-{T[0]}).index(i)] for i in range(6)])
F=s.Matrix([z[i]*w[i]-z[0]*w[0] for i in range(1,6)]+[z[i]*(C*w)[i]-w[i]*(C*z)[i] for i in range(1,6)])
point=dict(zip(u,[z0[i] for i in range(6) if i!=S[0]]+[w0[i] for i in range(6) if i!=T[0]]))
assert F.subs(point)==s.zeros(10,1)
J=F.jacobian(u).subs(point);print('rank',J.rank()); print(J)
vs=J.nullspace(); ls=J.T.nullspace();print('right',vs,'left',ls)
t=s.symbols('t'); v=vs[0]; l=ls[0]; Ft=F.subs({k:point[k]+t*v[i] for i,k in enumerate(u)}, simultaneous=True);print('quadratic',s.expand((l.T*Ft)[0]));print('F_t',list(Ft.applyfunc(s.expand)))
