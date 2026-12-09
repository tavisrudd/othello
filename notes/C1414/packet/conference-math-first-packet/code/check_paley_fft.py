#!/usr/bin/env python3
import json
import numpy as np


def kernel(p):
    squares={a*a%p for a in range(1,p)}
    delta=next(a for a in range(1,p) if a not in squares)
    a,b=np.indices((p,p))
    norm=(a*a-delta*b*b)%p
    chi=np.where(norm==0,0,np.where(np.isin(norm,list(squares)),1,-1))
    return chi


def check(p,rng):
    chi=kernel(p);q=p*p;n=q+1
    coords=np.array(list(np.ndindex(p,p)))
    d=(coords[:,None,:]-coords[None,:,:])%p
    C=np.ones((n,n),dtype=np.int64);C[0,0]=0
    C[1:,1:]=chi[d[:,:,0],d[:,:,1]]
    assert np.array_equal(C@C,q*np.eye(n,dtype=np.int64))
    kh=np.fft.fftn(chi)
    assert np.max(np.abs(kh.imag))<1e-10
    assert abs(kh[0,0])<1e-10
    assert np.max(np.abs(np.abs(kh[np.nonzero(chi)])-p))<1e-10
    def apply(z):
        tail=z[1:].reshape(p,p)
        return np.r_[tail.sum(), (z[0]+np.fft.ifftn(kh*np.fft.fftn(tail))).ravel()]
    err=[];gerr=[];herr=[]
    for _ in range(20):
        z=np.exp(1j*rng.uniform(-np.pi,np.pi,n));u=rng.normal(size=n)
        dense=C@z;fast=apply(z)
        err.append(np.max(np.abs(dense-fast)))
        gerr.append(np.max(np.abs(np.imag(z*np.conj(dense))-np.imag(z*np.conj(fast)))))
        h0=u*np.real(np.conj(z)*dense)-np.real(np.conj(z)*(C@(z*u)))
        h1=u*np.real(np.conj(z)*fast)-np.real(np.conj(z)*apply(z*u))
        herr.append(np.max(np.abs(h0-h1)))
    return dict(p=p,n=n,trials=20,max_matvec_abs_error=max(err),max_gradient_abs_error=max(gerr),max_hessian_vector_abs_error=max(herr))

if __name__=='__main__':
    rng=np.random.default_rng(20261209)
    print(json.dumps([check(p,rng) for p in (3,5,7,11,13)],indent=2))
