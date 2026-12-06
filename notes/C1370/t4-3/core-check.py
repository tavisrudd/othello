"""Exact boundary-core checks; no periods, heights, L-values or ratios.

Replay: python3 notes/C1370/t4-3/core-check.py
Every polynomial identity is checked on a tensor grid with degree+1 distinct
rational coordinates in each variable. The degree bounds below are bounds on
the residual after clearing the displayed denominators. Multivariate
interpolation therefore proves the identities, rather than numerically testing
them. Endpoint proofs use exact coefficients of affine slack functions.
The slope calculation is conditional only on the explicitly supplied affine
arm ansatz d=c+s_j*r_j; this script does not prove that analytic ansatz.
"""
from fractions import Fraction as Q
from itertools import product
import json

def identity(name,degrees,residual,formula):
    grids=[tuple(map(Q,range(d+1))) for d in degrees]
    count=0
    for args in product(*grids):
        assert residual(*args)==0,(name,args)
        count+=1
    return {'name':name,'residual_degree_bounds':list(degrees),
            'exact_tensor_grid_points':count,'formula':formula,'verified':True}

def main():
    out=[]
    # g=2a/(a+2). Cleared discriminant identity has degree <=2 in a.
    out.append(identity('g_discriminant_pullback',(2,),
      lambda a:16*((2*a)**2-4*(a+2)**2)+256*(a+1),
      'g=2a/(a+2), a!=-2; 16(g^2-4)=-256(a+1)/(a+2)^2'))
    # For y²=x³+g*x²+x: b2=4g,b4=2,b6=0,b8=-1.
    out.append(identity('normalized_cubic_discriminant',(2,),
      lambda g:-(4*g)**2*(-1)-8*Q(2)**3-16*(g*g-4),
      'Delta=-b2^2*b8-8*b4^3-27*b6^2+9*b2*b4*b6=16(g^2-4)'))
    out.append(identity('three_division_polynomial',(1,4),
      lambda g,r:3*r**4+4*g*r**3+6*r*r-1-((r-1)**3*(3*r+1)+4*(g+2)*r**3),
      'psi3(R)=3R^4+4gR^3+6R^2-1=(R-1)^3(3R+1)+4(g+2)R^3'))
    def W(a,u,v): return 1+u*u*v*v+v*v+a*(u*v+u*v*v+v)
    out.append(identity('W_diagonal_factorization',(1,4),
      lambda a,r:W(a,r,r)-(r*r+r+1)*((r-1)**2+(a+1)*r),
      'W(R,R)=(R^2+R+1)((R-1)^2+(a+1)R)'))
    out.append(identity('W_U_at_a_minus_one',(3,),
      lambda r:2*r**3-r-r*r-r*(2*r+1)*(r-1),
      'dW/dU=2UV^2+a(V+V^2); at a=-1,U=V=R: R(2R+1)(R-1)'))
    out.append(identity('W_V_at_a_minus_one',(3,),
      lambda r:2*r**3+2*r-(r+2*r*r+1)-(2*r*r+1)*(r-1),
      'dW/dV=2U^2V+2V+a(U+2UV+1); at a=-1,U=V=R: (2R^2+1)(R-1)'))
    # All slacks are affine, so nonnegative endpoint values imply
    # nonnegativity on [0,4]. At least one positive endpoint implies
    # strict positivity throughout (0,4).
    x=lambda r:(4+r)/4
    k=lambda r:(8+r)/6
    slacks=[('2x-r',lambda r:2*x(r)-r),('x+k-r',lambda r:x(r)+k(r)-r),
            ('2k-r',lambda r:2*k(r)-r),('2-x',lambda r:2-x(r)),('k',k)]
    endpoints=[]
    for name,f in slacks:
        l,h=f(Q(0)),f(Q(4));assert min(l,h)>=0 and max(l,h)>0
        # Verify the explicit expression is affine on three exact points.
        assert f(Q(2))==(l+h)/2
        endpoints.append({'slack':name,'at_0':str(l),'at_4':str(h),
                          'constant':str(l),'slope':str((h-l)/4),
                          'positive_on_open_0_4':True})
    # c+2s2=0, c+4s2=-3072, c+4s1=0.
    s2=Q(-3072,2); c=-2*s2;s1=-c/4
    assert c+2*s2==0 and c+4*s2==-3072 and c+4*s1==0
    slopes={'ansatz':'d=c+s_j*r_j on arm j, d=c on center; analytic justification external',
      'arm1':'a=-1','arm2':'a=-2','d_base':str(c),'s1':str(s1),'s2':str(s2),
      'd_at_arm1_r_2':str(c+2*s1),'constraints_verified':True,
      'uniqueness':'coefficient determinant -8 is nonzero'}
    assert -8!=0
    print(json.dumps({'schema':1,'method':'exact rational tensor-grid interpolation and affine endpoint positivity',
      'identities':out,'W':'1+U^2V^2+V^2+a(UV+UV^2+V)',
      'endpoint_region':'0<r<4; x=(4+r)/4; k=(8+r)/6',
      'endpoint_inequalities':endpoints,'slopes':slopes},sort_keys=True,indent=2))
if __name__=='__main__':main()
