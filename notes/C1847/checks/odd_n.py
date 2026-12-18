# Exact (rational) moments of T^2, T = sum x_i^3 on centred unit sphere; unique recurrence of the width
# and degree guaranteed by skewness-distribution thm:moments; dual ODE; bilinear concomitant.
import sys
from flint import fmpq_poly, fmpq, fmpq_mat, fmpz
import sympy as sp
n=int(sys.argv[1]); w=(n-1)//2; r=-(-n//3)-(-n//2)-2
N=(w+1)*(r+1)+8; K=N+w; S=2*K; D=3*S+4
fact=[fmpz(1)]
for i in range(1,3*S+9): fact.append(fact[-1]*i)
df=[fmpz(1)]
for m in range(1,2*S+9): df.append(df[-1]*(2*m-1))
c=[fmpq(0)]*((S+1)*D)
for j in range(S+1):
    for m in range(3*j//2+1): c[j*D+3*j-2*m]=fmpq(fact[3*j]*df[m],fact[2*m]*fact[3*j-2*m]*fact[j])
mu=fmpq_poly(c); tr=lambda f: fmpq_poly(f.coeffs()[:(S+1)*D])
F=mu
for _ in range(n-1): F=tr(F*mu)
C=F.coeffs(); C+= [fmpq(0)]*((S+1)*D-len(C))
mom=[]; poch=fmpq(1); a=fmpq(n-1,2)
for k in range(K+1):
    g=sum((C[2*k*D+2*m]*df[m]*fmpq(-1,n)**m for m in range(3*k+1)),fmpq(0))
    mom.append(g*fact[2*k]/poch)
    for _ in range(3): poch*=2*a; a+=1
M=fmpq_mat([[mom[k+i]*fmpq(k)**e for i in range(w+1) for e in range(r+1)] for k in range(N)])
R,rk=M.rref(); cols=(w+1)*(r+1); print('n',n,'width',w,'degree',r,'unknowns',cols,'rank over Q',rk,'E T^2',mom[1])
assert rk==cols-1
v=[-R[i,cols-1] for i in range(cols-1)]+[fmpq(1)]
k=sp.symbols('k'); t=sp.symbols('t')
P=[sum(sp.Rational(int(v[i*(r+1)+e].p),int(v[i*(r+1)+e].q))*k**e for e in range(r+1)) for i in range(w+1)]
for i,p in enumerate(P): print(' P%d ='%i,sp.factor(p))
# dual ODE: sum_i P_i(-(theta+1)/2)(t^{2i} f)=0, coefficients on f^(j)
def op(p,i):
    co={0:t**(2*i)}; out={}; q=sp.Poly(p,k).all_coeffs()[::-1]
    for a in q:
        for j,x in co.items(): out[j]=out.get(j,0)+a*x
        nx={}
        for j,x in co.items():
            nx[j]=nx.get(j,0)-(t*sp.diff(x,t)+x)/2; nx[j+1]=nx.get(j+1,0)-t*x/2
        co=nx
    return out
L={}
for i,p in enumerate(P):
    for j,x in op(p,i).items(): L[j]=sp.expand(L.get(j,0)+x)
g=0
for x in L.values(): g=sp.gcd(g,x)
L=[sp.cancel(L.get(j,0)/g) for j in range(r+1)]
print('leading',sp.factor(L[r]),' gcd removed',g)
W=sp.factor(sp.cancel(sp.Rational(2,r)*L[r-1]/L[r])); wt=sp.exp(sp.integrate(sp.apart(W,t),t))
wt=sp.factor(sp.simplify(wt)); A=[sp.factor(sp.simplify(wt*x/L[r])) for x in L]
adj=[sp.simplify(sum((-1)**i*sp.binomial(i,j)*sp.diff(A[i],t,i-j) for i in range(j,r+1))+A[j]) for j in range(r+1)]
print('multiplier',wt,' L*+L =',adj)
import pickle; pickle.dump((n,w,r,P,A),open('/tmp/claude-1000/s/071458952631/scratchpad/odd%d.pkl'%n,'wb'))
