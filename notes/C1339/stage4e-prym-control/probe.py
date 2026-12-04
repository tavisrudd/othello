import sympy as s
import warnings
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)
from itertools import combinations
p=23
v=s.symbols('u v a b c');u,vv,a,b,c=v
M=s.Matrix

def cubic(t, coord):
 a,b,x,y,w=coord
 return t*(a**3+a*a*b-2*a*b*b-b**3)-3*a*b*(a+b)+(3*a-t*b)*x*x+(t*a+(t+3)*b)*y*y+2*t*x*y*w-((t+3)*a+3*b)*w*w

def probe(name,t,h,rows):
 line=[r+[(-sum(i*j for i,j in zip(r,h)))%p] for r in rows]
 for comb in combinations(range(5),3):
  basis=M.hstack(*[M(x) for x in line],*[s.eye(5)[:,i] for i in comb])
  if int(basis.det())%p:break
 coeff=basis*M(v); poly=s.Poly(cubic(t,coeff),*v,modulus=p)
 mat=M(3,3,lambda i,j:0)
 mat[0,0]=poly.as_expr().coeff(u,2);mat[1,1]=poly.as_expr().coeff(vv,2);mat[0,1]=mat[1,0]=poly.as_expr().coeff(u,1).coeff(vv,1)*12
 mat[0,2]=mat[2,0]=poly.as_expr().coeff(u,1).subs(vv,0)*12
 mat[1,2]=mat[2,1]=poly.as_expr().coeff(vv,1).subs(u,0)*12
 mat[2,2]=poly.as_expr().subs({u:0,vv:0})
 mat=mat.applyfunc(lambda x:s.Poly(x,a,b,c,modulus=p).as_expr())
 reconstructed=(M([[u,vv,1]])*mat*M([u,vv,1]))[0]
 assert s.Poly(poly.as_expr()-reconstructed,*v,modulus=p).is_zero
 d=s.Poly(s.expand(mat.det()),a,b,c,modulus=p).as_expr(); print(name,'basis',basis.tolist(),'D',d,flush=True)
 P=mat.subs({a:0,b:8,c:1}).applyfunc(lambda x:int(x)%p)
 expected={'z':[8,0,19,0,10,17,19,17,1], 'w':[17,12,20,12,4,10,20,10,4]}
 assert list(P)==expected[name]
 print('degenerate_fibre_at_0_8_1',list(P))
 assert int(d.subs({a:0,b:0,c:1}))%p != 0
 print('line_intersection_not_on_quintic',int(d.subs({a:0,b:0,c:1}))%p)
 for label,linear in [('a',a),('b',b)]:
  restricted=s.Poly(d.subs(linear,0).subs(c,1),b if linear==a else a, modulus=p)
  inf=int(d.subs({a:0 if linear==a else 1,b:1 if linear==a else 0,c:0}))%p
  assert restricted.degree()==5 and s.gcd(restricted,restricted.diff()).degree()==0 and inf!=0
  print('line',label,'degree',restricted.degree(),'squarefree',s.gcd(restricted,restricted.diff()).degree()==0,'infinity_nonzero',inf!=0,'factorization',s.factor_list(restricted)[1])
 q=a*b+c*c
 for var in [a,b,c]:
  subs={var:1}; args=[x for x in [a,b,c] if x!=var]
  cross=[s.diff(d,a)*s.diff(q,b)-s.diff(d,b)*s.diff(q,a),s.diff(d,a)*s.diff(q,c)-s.diff(d,c)*s.diff(q,a),s.diff(d,b)*s.diff(q,c)-s.diff(d,c)*s.diff(q,b)]
  g=s.groebner([d.subs(subs),q.subs(subs)]+[x.subs(subs) for x in cross],*args,modulus=p)
  assert list(g)==[1]
  print('smooth_conic_transverse_patch',var,list(g)==[1])
 for var in [a,b,c]:
  subs={var:1};args=[x for x in [a,b,c] if x!=var]
  ideal=[d.subs(subs)]+[s.diff(d,x).subs(subs) for x in [a,b,c]]
  g=s.groebner(ideal,*args,modulus=p)
  assert list(g)==[1]
  print('patch',var,'smooth',list(g)==[1],flush=True)
if __name__ == '__main__':
 for case in [('z',18,[18,0,12,18],[[1,0,21,6],[0,1,22,17]]),('w',3,[22,2,22,20],[[1,0,4,1],[0,1,11,18]])]:probe(*case)
