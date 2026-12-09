# Pinardin-Zhang (6.3)/(6.4) in their coordinates x1..x5 on the quadric sum_{i<=j} x_i x_j (x6=-sum)
import sympy as sp
x=sp.symbols('x1:6'); x6=-sum(x)
f1=(x[0]**2*x[1]+x[0]*x[1]**2+2*x[0]*x[1]*x[2]+x[1]**2*x[2]+x[1]*x[2]**2+2*x[1]*x[2]*x[3]+x[2]**2*x[3]+x[2]*x[3]**2
    +x[0]**2*x[4]+2*x[0]*x[1]*x[4]+2*x[0]*x[3]*x[4]+2*x[2]*x[3]*x[4]+x[3]**2*x[4]+x[0]*x[4]**2+x[3]*x[4]**2)
f2=(x[0]**2*x[2]+x[0]*x[2]**2+x[0]**2*x[3]+2*x[0]*x[1]*x[3]+x[1]**2*x[3]+2*x[0]*x[2]*x[3]+x[0]*x[3]**2+x[1]*x[3]**2
    +x[1]**2*x[4]+2*x[0]*x[2]*x[4]+2*x[1]*x[2]*x[4]+x[2]**2*x[4]+2*x[1]*x[3]*x[4]+x[1]*x[4]**2+x[2]*x[4]**2)
s=sp.expand(sum(v**3 for v in x)+x6**3)
P=lambda e: sp.Poly(sp.expand(e),*x)
a,b,t=sp.symbols('a b t')
# s in span(f1,f2)?
sol=sp.solve(sp.Poly(sp.expand(s-a*f1-b*f2),*x).coeffs(),[a,b]); print("s =",sol)
# frame-singular member: gradient (mod constant vector) at frame point 1-6e_1 in 6 coords
def grad_ok(F,pt):
    g=[sp.diff(F,v).subs(dict(zip(x,pt[:5]))) for v in x]   # derivatives in x1..x5 of restricted poly
    return g
fr=(1-6,1,1,1,1,1)
g1=grad_ok(f1,fr); g2=grad_ok(f2,fr)
sol2=sp.solve([g1[i]+t*g2[i] for i in range(5)],t); print("member f1+t f2 singular at frame point 1-6e_1: t =",sol2)
c=sp.expand(f1+sol2[0][t]*f2 if isinstance(sol2,list) else f1+sol2[t]*f2)
node=(1,1,1,-1,-1)  # x6 = -(1) => (1,1,1,-1,-1,-1)
cv=c.subs(dict(zip(x,node))); sv=s.subs(dict(zip(x,node)))
print("c_raw(node)=",cv," s(node)=",sv)
cn=sp.expand(8*c/cv)   # normalize |c(node)|=8
r5=sp.sqrt(5)
for k in [(3+r5)/2,(3-r5)/2]:
    R=sp.expand(k*f1+f2)
    A,Bc=sp.symbols('A Bc')
    so=sp.solve(sp.Poly(sp.expand(R-A*s-Bc*cn),*x).coeffs(),[A,Bc])
    print("PZ chordal coeff %s: = A s + B c with (B/A)^2 ="%sp.nsimplify(k), sp.radsimp((so[Bc]/so[A])**2))
