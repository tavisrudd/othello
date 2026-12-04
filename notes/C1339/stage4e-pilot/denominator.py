#!/usr/bin/env python3
"""Nonrigorous principal theta denominator pilot for the six-axis lattice."""
import itertools
import os
import time
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from lattice import build, check_other_sheet

TAU = .5 + .131733450952141295j

def reduce_period(z):
    z=z.copy()
    for iteration in range(500):
        changed=False
        # Unimodular transformations of the a-cycles, reducing Im(z).
        for i in range(5):
            for j in range(5):
                if i == j: continue
                m=round(z.imag[i,j]/z.imag[i,i])
                if m:
                    U=np.eye(5); U[i,j]=-m
                    z=U.T@z@U; changed=True
        for i in range(5):
            for j in range(i,5):
                m=round(z.real[i,j])
                z[i,j]-=m
                if i != j: z[j,i]-=m
        for i in range(5):
            if abs(z[i,i]) < 1-1e-10:
                w=z.copy(); d=z[i,i]
                for j in range(5):
                    for k in range(5):
                        if j!=i and k!=i: w[j,k]=z[j,k]-z[j,i]*z[i,k]/d
                for j in range(5):
                    if j!=i: w[i,j]=w[j,i]=z[i,j]/d
                w[i,i]=-1/d
                z=w; changed=True
        if not changed: return z, iteration+1
    raise RuntimeError('reduction did not settle')

def vals(z, points, cutoff):
    n=np.array(list(itertools.product(range(-cutoff,cutoff+1),repeat=5)),float)
    X,Y=z.real,z.imag
    phase0=np.pi*np.einsum('ni,ij,nj->n',n,X,n)
    out=[]
    for x,y in points:
        ny=n+y
        amp=np.exp(-np.pi*np.einsum('ni,ij,nj->n',ny,Y,ny))
        phase=phase0+2*np.pi*(n@(x+X@y))
        v=np.sum(amp*np.exp(1j*phase))
        out.append(-12*np.log(abs(v)))
    return np.array(out)

def run_fibre(name, tau, three_line):
    print("fibre", name)
    B=np.array(build(three_line=three_line),dtype=float)
    P=B[:5,:]+tau*B[5:,:]
    z=np.linalg.solve(P[:,:5],P[:,5:])
    assert np.max(abs(z-z.T))<1e-10
    z,iterations=reduce_period(z)
    print('other_exotic_sheet_isometric',check_other_sheet())
    print('reduction_iterations',iterations)
    print('period_matrix:')
    for row in z: print(' '.join(f'{v.real:+.9f}{v.imag:+.9f}j' for v in row))
    print('imaginary_eigenvalues',np.linalg.eigvalsh(z.imag))
    rng=np.random.default_rng(1339); pts=rng.random((1024,2,5))
    t=time.perf_counter(); v=vals(z,pts,4); elapsed=time.perf_counter()-t
    check=vals(z,pts[:64],5)
    U=np.eye(5); U[0,1]=1
    z2=U.T@z@U
    transformed=np.array([[U.T@x,np.linalg.solve(U,y)] for x,y in pts[:4]])
    invariant=np.max(abs(vals(z,pts[:4],6)-vals(z2,transformed,6)))
    print('sheared_basis_max_abs_first_4',invariant)
    print('samples',len(v),'seed',1339)
    print('mean',v.mean(),'sample_variance',v.var(ddof=1),'sd',v.std(ddof=1))
    print('nominal_95pct_margin',1.96*v.std(ddof=1)/np.sqrt(len(v)))
    print('cutoff_4_5_max_abs_first_64',np.max(abs(v[:64]-check)))
    print('seconds',elapsed,'microseconds_per_point',elapsed/len(v)*1e6)
    need=(1.96*v.std(ddof=1)/1e-6)**2
    print('nominal_absolute_1e-6_samples',need,'serial_years',need*elapsed/len(v)/(365.25*86400))

if __name__ == '__main__':
    run_fibre('z', TAU, 'a')
    run_fibre('w', 3*TAU, 'b')
