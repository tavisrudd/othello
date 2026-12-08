import itertools as it, numpy as np, sympy as s
C=np.array([[0,1,1,1,1,1],[1,0,1,-1,-1,1],[1,1,0,1,-1,-1],[1,-1,1,0,1,-1],[1,-1,-1,1,0,1],[1,1,-1,-1,1,0]])
G=[]
for p in it.permutations(range(6)):
 A=C[np.ix_(p,p)]; d=A[0]*C[0]; d[0]=1
 if np.array_equal(A*d[:,None]*d[None,:],C):G.append((p,d))
print('group',len(G))
ix=[None]+list(it.permutations(range(6),2)); N=len(ix); mp={t:i for i,t in enumerate(ix)}
perms=[np.array([0]+[mp[(p[i],p[j])] for i,j in ix[1:]]) for p,d in G]; perms += [np.array([0]+[mp[(p[j],p[i])] for i,j in ix[1:]]) for p,d in G]
seen=set(); mats=[]
for i in range(N):
 for j in range(i,N):
  if (i,j) in seen:continue
  o={tuple(sorted((p[i],p[j]))) for p in perms}; seen|=o
  M=np.zeros((N,N),int)
  for a,b in o:M[a,b]=M[b,a]=1
  mats.append(M)
print('orbits',len(mats))
# monomial exponents
exp=np.zeros((N,6),int); c=np.ones(N,int)
for k,(i,j) in enumerate(ix[1:],1):exp[k,j]=1;exp[k,i]=-1;c[k]=C[i,j]
coefs={}
for i,j in it.product(range(N),repeat=2):
 k=tuple(exp[j]-exp[i]); coefs.setdefault(k,np.zeros(len(mats),int)); coefs[k]+=c[i]*c[j]*np.array([M[i,j] for M in mats])
target={tuple(np.zeros(6,int)):12}
for k in range(1,N):target[tuple(exp[k])]=-c[k]
rows=[list(v)+[int(target.get(k,0))] for k,v in coefs.items()]
# exact vanishing at one minimizer
phase=np.array([0,-1,-1,0,1,1]); rr=np.array([2,1,-1,-2,-1,1]); ii=np.array([0,1,1,0,-1,-1]); p=(exp@phase)%6
for vec in (rr[p]*c,ii[p]*c):
 A=np.array([M@vec for M in mats]).T
 rows.extend([list(v)+[0] for v in A])
sol=s.linsolve((s.Matrix(rows)[:,:-1],s.Matrix(rows)[:,-1])); print(sol)
if sol is not s.EmptySet:
 sol=next(iter(sol)); params=set.union(*[x.free_symbols for x in sol]); print('parameters',params)
 if not params:
  Q=sum((x*s.Matrix(M) for x,M in zip(sol,mats)),s.zeros(N)); print(Q.eigenvals())
 else:
  import scipy.optimize as opt
  params=sorted(params,key=str); coeffs=s.lambdify([params],sol,'numpy'); getQ=lambda x:np.einsum('i,ijk->jk',np.asarray(coeffs(x),float),mats)
  def fun(x):return min(np.linalg.eigvalsh(getQ(x)))
  a=opt.minimize(lambda x:-fun(x),np.zeros(len(params)),method='Powell',options={'maxiter':500});print(a.x,fun(a.x)); print(np.linalg.eigvalsh(getQ(a.x)))
  print('coeffs',coeffs(a.x))
