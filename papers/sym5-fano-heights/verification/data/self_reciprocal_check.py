"""Finite-field Jacobian certificate for the self-reciprocal marked cubic."""
from itertools import product
from fractions import Fraction as Q
import json

P = 23
N = 5
ZERO = (0,)*N

def add(a,b):
    out=a.copy()
    for k,v in b.items():
        out[k]=(out.get(k,0)+v)%P
    return {k:v for k,v in out.items() if v}

def scale(a,c):
    return {k:v*c%P for k,v in a.items() if v*c%P}

def mul(a,b):
    out={}
    for k,v in a.items():
        for l,w in b.items():
            m=tuple(x+y for x,y in zip(k,l))
            out[m]=(out.get(m,0)+v*w)%P
    return {k:v for k,v in out.items() if v}

def monomials(d,n=N):
    if n==1:
        return [(d,)]
    return [(i,)+r for i in range(d+1) for r in monomials(d-i,n-1)]

# Label infinity by 5; the other labels are the elements of F_5.
def action(a,b,c,d,x):
    num,den=(a,c) if x==5 else ((a*x+b)%5,(c*x+d)%5)
    return 5 if den==0 else num*pow(den,-1,5)%5

group={tuple(action(a,b,c,d,x) for x in range(6))
       for a,b,c,d in product(range(5),repeat=4) if (a*d-b*c)%5==1}
orbit={tuple(sorted(g[x] for x in (5,0,1))) for g in group}
assert len(group)==60 and len(orbit)==10
coords=[{tuple(int(j==i) for j in range(N)):1} for i in range(N)]
last={}
for x in coords:
    last=add(last,scale(x,-1))
coords.append(last)
p3={}
for x in coords:
    p3=add(p3,mul(mul(x,x),x))
g3={}
for i,j,k in sorted(orbit):
    g3=add(g3,mul(mul(coords[i],coords[j]),coords[k]))

def rank(rows):
    pivots={}
    for row in rows:
        row=row[:]
        while any(row):
            j=next(j for j,x in enumerate(row) if x)
            if j in pivots:
                c=row[j]
                row=[(x-c*y)%P for x,y in zip(row,pivots[j])]
            else:
                c=pow(row[j],-1,P)
                pivots[j]=[x*c%P for x in row]
                break
    return len(pivots)

basis=monomials(6)
position={m:i for i,m in enumerate(basis)}
rows_out=[]
for s in (2,21):
    assert s*s%P==27%P
    t=6*pow(s-1,-1,P)%P
    cubic=add(p3,scale(g3,t))
    rows=[]
    for i in range(N):
        derivative={}
        for m,c in cubic.items():
            if m[i]:
                lower=list(m)
                lower[i]-=1
                derivative[tuple(lower)]=c*m[i]%P
        for multiplier in monomials(4):
            row=[0]*len(basis)
            for m,c in derivative.items():
                target=tuple(x+y for x,y in zip(m,multiplier))
                row[position[target]]=c
            rows.append(row)
    r=rank(rows)
    # Independent column reduction, storing sparse normalized column vectors.
    columns=[{i:row[j] for i,row in enumerate(rows) if row[j]}
             for j in range(len(basis))]
    pivot_columns={}
    for column in columns:
        while column:
            i=min(column)
            if i not in pivot_columns:
                inv=pow(column[i],-1,P)
                pivot_columns[i]={k:v*inv%P for k,v in column.items()}
                break
            factor=column[i]
            for k,v in pivot_columns[i].items():
                column[k]=(column.get(k,0)-factor*v)%P
                if column[k]==0:
                    del column[k]
    assert len(pivot_columns)==r==len(basis)==210
    rows_out.append({'s_mod_23':s,'t_mod_23':t,'jacobian_degree_6_rank':r,
                     'matrix_shape':[len(rows),len(basis)]})
z=Q(27)
u2=(5*z-729)/(z-5)
c2=9*u2/z**2
j=(z+27)*(z+243)**3/z**3
assert (u2,c2,j)==(Q(-27),Q(-1,3),Q(54000))
d=z-5
root_a=-27*d**2*(z+3)*(z+27)
root_b=54*d**3*(z+27)*(z*z+18*z-27)
target_a=-27*d**2*(z+27)*(z+243)
target_b=54*d**3*(z+27)*(z*z-486*z-19683)
assert root_a==c2**2*target_a and root_b==c2**3*target_b
root_j=1728*4*root_a**3/(4*root_a**3+27*root_b**2)
target_j=1728*4*target_a**3/(4*target_a**3+27*target_b**2)
assert root_j==target_j==j
assert 27/u2==-1  # The reciprocal u-involution exchanges the two lifts.
assert c2**-5==-243

print(json.dumps({'prime':P,'PSL2_order':len(group),'triple_orbit':sorted(orbit),
 'smoothness_checks':rows_out,'u_squared':str(u2),'c_squared':str(c2),
 'j':str(j),'root_short_coefficients':[str(root_a),str(root_b)],
 'target_short_coefficients':[str(target_a),str(target_b)],
 'twist_coefficients_verified':True,'AJ_endomorphism_square':-243,
 'certifies_complex_AJ_nonvanishing':False},indent=2,sort_keys=True))
