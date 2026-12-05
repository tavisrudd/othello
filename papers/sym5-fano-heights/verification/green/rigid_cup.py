#!/usr/bin/env python3
"""Exact Laurent recurrence with a certified 11-adic truncation."""
import argparse
import json
from pathlib import Path
from flint import fmpq, fmpq_series, ctx

P = 11
from periods import SOURCE_COEFFICIENTS


def series(coeffs, n):
    return fmpq_series(coeffs,prec=n)


def evaluate_poly(coeffs,x):
    out=series([],x.prec)
    for c in reversed(coeffs): out=out*x+c
    return out


def v11(n):
    n=abs(int(n)); assert n
    k=0
    while n%P==0: n//=P;k+=1
    return k


def modq(q, modulus):
    num=int(q.numerator); den=int(q.denominator)
    if num==0:return 0
    vn=v11(num);vd=v11(den);assert vn>=vd,(vn,vd)
    num//=P**vd;den//=P**vd
    return (num*pow(den,-1,modulus))%modulus


def sqrtmod(a, initial, k):
    root=initial; modulus=P
    for _ in range(1,k):
        root += (((a-root*root)//modulus)*pow(2*root,-1,P)%P)*modulus
        modulus*=P
    assert (root*root-a)%modulus==0
    return root


def compute(k, sheet=1):
    # For j >= J, j-v11((2j+5)!) >= (8j-5)/10 >= k.
    J=(10*k+14)//8
    n=J+7
    ctx.cap=n
    x=series([0,1],n); one=1-x
    z=(5+27*x)/one
    assert z.prec == n and z[n-1] == 32
    C=evaluate_poly(SOURCE_COEFFICIENTS,z)
    reciprocal=sum(fmpq(c)*729**i*z**(5-i) for i,c in enumerate(SOURCE_COEFFICIENTS))
    zprime_over_y=64/one**2
    # ∇e = a e + b f; ∇f = c e − a f, with a,b,c odd in y.
    a=-(zprime_over_y/12)*(3/z-4/(z+27))
    b=-zprime_over_y/z
    A=-(z+243)/(48*(z+27)); c=A*b/3
    norm=fmpq(-24*64,32**7)
    sourceA=norm*C*one**5
    sourceB=norm*reciprocal*one**5/(3**7)
    assert all(v.prec == n for v in (one,z,C,reciprocal,a,b,c,sourceA,sourceB))
    mats=[a,b,c]
    F=[[fmpq(0) for _ in range(n)] for _ in range(6)]
    for m in range(n):
        for i in range(6):
            rhs=sourceA[m] if i==0 else fmpq(0)
            for ell in range(m):
                j=m-1-ell
                rhs-=(5-2*i)*a[j]*F[i][ell]
                if i: rhs-=(6-i)*b[j]*F[i-1][ell]
                if i<5: rhs-=(i+1)*c[j]*F[i+1][ell]
            F[i][m]=rhs/(2*m-5)
    for i in range(5): assert all(F[i][j]==0 for j in range(i))
    assert all(F[5][j]==0 for j in range(5))
    aa_residue = -(series(F[5],n)*sourceA)[5]/2
    assert aa_residue == 67500
    combined=series(F[5],n)*sourceB
    assert combined.prec == n
    power=series([1],n); binom=fmpq(1); scale=fmpq(1); total=fmpq(0)
    observed=[]
    for j in range(J):
        term=-binom*scale*(combined*power)[j+5]
        if term:
            val=v11(term.numerator)-v11(term.denominator)
            assert val>=j-sum((2*j+5)//(P**r) for r in range(1,10))
            observed.append(val)
        total+=term
        power*=one
        binom*=fmpq(-7-2*j,2*(j+1))
        scale*=fmpq(-22,5)
    M=P**k
    sq5=sqrtmod(5,7,k);sq27=sqrtmod(27,7,k)
    residue=(modq(total/2,M)*pow(sq5,-7,M)*sheet)%M
    II=(-4860*pow(sq27,-1,M)*sheet)%M
    result=(residue+II)%M
    return {'precision':k,'modulus':str(M),'terms':J,'branch':sheet,
            'aa_residue':str(aa_residue),
            'sqrt5':str(sq5),'sqrt27':str(sq27),'chordal_residue':str(residue),
            'type_ii_residue':str(II),'cup':str(result),'cup_mod_11':result%P,
            'min_observed_term_valuation':min(observed) if observed else None}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--precision',type=int,default=30)
    ap.add_argument('--output');a=ap.parse_args()
    pos=compute(a.precision);neg=compute(a.precision,-1)
    assert pos['cup_mod_11']==1 and neg['cup_mod_11']==10
    assert (int(pos['cup'])+int(neg['cup']))%int(pos['modulus'])==0
    overlap=compute(min(25,a.precision))
    assert int(pos['cup']) % int(overlap['modulus']) == int(overlap['cup'])
    result={'positive':pos,'negative':neg,'overlap':overlap}
    text=json.dumps(result,indent=2)+'\n'
    if a.output: Path(a.output).write_text(text)
    else: print(text,end='')

if __name__=='__main__':main()
