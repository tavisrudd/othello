import itertools as it
import sympy as s
C=s.Matrix([[0,1,1,1,1,1],[1,0,1,-1,-1,1],[1,1,0,1,-1,-1],[1,-1,1,0,1,-1],[1,-1,-1,1,0,1],[1,1,-1,-1,1,0]])
x,t=s.symbols('x t',real=True); I=s.I
f=x**4+2*x**3+x**2-2*x-1; b=x**3+x**2-1
assert s.Poly(f,x,modulus=5).is_irreducible
red=lambda y,m:s.rem(s.expand(y),m,x,domain=s.QQ_I)
G=[]; A=[]
for p in it.permutations(range(6)):
 for e,group in [(1,G),(-1,A)]:
  d=(1,)+tuple(e*int(C[p[0],p[j]]) for j in range(1,6))
  if all(d[i]*d[j]*C[p[i],p[j]]==e*C[i,j] for i in range(6) for j in range(i+1,6)): group.append((p,d))
assert len(G)==len(A)==60
for z,w,m,count,E in [([1,(1-I*x)/2,(1-I*x)/2,1,(1+I*x)/2,(1+I*x)/2],[1,(1+I*x)/2,(1+I*x)/2,1,(1-I*x)/2,(1-I*x)/2],x*x-3,20,-6),([1,I,-1,-I,x-I*b,x+I*b],[1,-I,-1,I,x+I*b,x-I*b],f,30,-4*x**3-6*x*x-4*x+5)]:
 z,w=s.Matrix(z),s.Matrix(w)
 assert all(red(z[i]*w[i]-1,m)==0 for i in range(6))
 assert all(red(z[i]*(C*w)[i]-w[i]*(C*z)[i],m)==0 for i in range(6))
 assert red(-(w.T*C*z)[0]/2,m)==E
 orb={tuple(red(d[i]*d[0]*w[p[0]]*z[p[i]],m) for i in range(6)) for p,d in G};assert len(orb)==count
 print('orbit, stationarity, energy:',count,E)
 W=s.Matrix(6,6,lambda i,j:red(C[i,j]*(w[i]*z[j]+w[j]*z[i])/2,m)); L=s.diag(*(W*s.ones(6,1)))-W
 P=t*(t-4)*(t*t-4*t+s.Rational(3,2))**2 if count==20 else t*(t-(2*x-2))*(t-(2*b+2))*(t*t-4*(x+b)*t+12*x*b)*(t-(2*x*x-2*b*b+2*x+2*b))
 char=L.charpoly(); expr=char.as_expr().subs(char.gen,t)
 assert all(red(v,m)==0 for v in s.Poly(expr-P,t).all_coeffs())
assert s.resultant(f,t-(-4*x**3-6*x*x-4*x+5),x)==t**4-26*t*t-343
print('quartic irreducibility and energy resultant, Hessian identities passed')
pairs=[(S,T) for S in it.combinations(range(6),2) for T in it.combinations(set(range(6))-set(S),2) if C.extract(T,S).det()==0]; assert len(pairs)==30
u=s.symbols('u:10')
for S,T in pairs:
 iz=[i for i in range(6) if i!=S[0]];iw=[i for i in range(6) if i!=T[0]]
 z0,w0=s.zeros(6,1),s.zeros(6,1)
 for i,v in zip(S,C.extract(T,S).nullspace()[0]):z0[i]=v
 for i,v in zip(T,C.extract(S,T).nullspace()[0]):w0[i]=v
 z0/=z0[S[0]];w0/=w0[T[0]]
 z=s.Matrix([1 if i==S[0] else u[iz.index(i)] for i in range(6)]);w=s.Matrix([1 if i==T[0] else u[5+iw.index(i)] for i in range(6)])
 F=s.Matrix([z[i]*w[i]-z[0]*w[0] for i in range(1,6)]+[z[i]*(C*w)[i]-w[i]*(C*z)[i] for i in range(1,6)])
 pt=s.Matrix([z0[i] for i in iz]+[w0[i] for i in iw]); sub=dict(zip(u,pt)); assert F.subs(sub)==s.zeros(10,1)
 J=F.jacobian(u).subs(sub);assert J.rank()==9
 v=J.nullspace()[0]; h=J.T.nullspace()[0]; obs=s.expand((h.T*F.subs(dict(zip(u,pt+t*v)),simultaneous=True))[0]);assert obs!=0 and obs==obs.coeff(t,2)*t*t
print('30 boundary points: rank-nine Jacobians and nonzero quadratic obstructions')
assert 32+40+120+60==252
q=s.symbols('q',nonzero=True);D=C.copy()
for i in (2,5):
 for j in (3,4):D[i,j]*=q;D[j,i]/=q
assert (D*D-5*s.eye(6)).applyfunc(s.simplify)==s.zeros(6)
U=s.zeros(6)
for k,(i,j) in enumerate([(0,1),(2,5),(3,4)]):U[i,2*k]=U[j,2*k]=U[i,2*k+1]=1;U[j,2*k+1]=-1
assert U.T*D*U/2==s.Matrix([[1,0,2,0,0,0],[0,-1,0,0,2,0],[2,0,-1,0,0,0],[0,0,0,1,0,2*q],[0,2,0,0,1,0],[0,0,0,2/q,0,-1]])
assert sum(s.simplify(D.extract(T,S).det())==0 for S,T in pairs)==6
print('pair block decomposition; six persistent boundary points; all checks passed')
