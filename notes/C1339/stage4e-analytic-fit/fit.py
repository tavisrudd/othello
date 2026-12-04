#!/usr/bin/env python3
"""Fit level-three theta sections from centered Fano points; exploratory only."""
import argparse
import os
import time
from itertools import combinations_with_replacement, product
from pathlib import Path
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np
from scipy.stats import qmc

class Theta:
 def __init__(self,Z,a,b,radius):
  self.Z=np.array(Z,complex);self.X=self.Z.real;self.Y=self.Z.imag
  self.a=np.asarray(a,float);self.b=np.asarray(b,float);self.radius=radius
  assert self.Z.shape==(5,5) and np.max(abs(self.Z-self.Z.T))<1e-8
  assert np.linalg.eigvalsh(self.Y).min()>0
  assert all(np.min(abs(np.array([0,.5])-v))<1e-10 for v in [*self.a,*self.b])
  t=np.arange(-radius,radius+1,dtype=np.int16)
  self.n=np.array(list(product(t,repeat=5)),dtype=np.float64)
  self.ny=self.n@self.Y; self.nx=self.n@self.X
  self.yy=np.einsum('ij,ij->i',self.ny,self.n)
  self.xx=np.einsum('ij,ij->i',self.nx,self.n)
 def reduce(self,z):
  y=np.linalg.solve(self.Y,np.imag(z));x=np.real(z)-self.X@y
  return x-np.floor(x), y-np.floor(y+.5)
 def level3(self,z):
  x,y=self.reduce(z); center=-np.rint(3*(y+self.a)).astype(int)
  v=center+3*self.a; w=v+3*y
  qy=self.yy+2*self.ny@w+w@self.Y@w
  qx=self.xx+2*self.nx@v+v@self.X@v
  phase=np.pi*qx/3+2*np.pi*(self.n+v)@(x+self.X@y+self.b)
  summand=np.exp(-np.pi*qy/3+1j*phase)
  mod=(self.n.astype(np.int16)+center)%3
  groups=81*mod[:,0]+27*mod[:,1]+9*mod[:,2]+3*mod[:,3]+mod[:,4]
  return np.bincount(groups,weights=summand.real,minlength=243)+1j*np.bincount(groups,weights=summand.imag,minlength=243)
 def level1(self,z):
  x,y=self.reduce(z);center=-np.rint(y+self.a).astype(int)
  v=center+self.a;w=v+y
  qy=self.yy+2*self.ny@w+w@self.Y@w
  qx=self.xx+2*self.nx@v+v@self.X@v
  phase=np.pi*qx+2*np.pi*(self.n+v)@(x+self.X@y+self.b)
  return np.exp(-np.pi*qy+1j*phase).sum()

def load(path):
 data=np.load(path,allow_pickle=False)
 Z=data['Z']; a=data['a']; b=data['b']; points=np.asarray(data['points'],complex)
 if points.ndim!=2 or points.shape[1]!=5:raise ValueError('points must have shape (N,5)')
 return Z,a,b,points

def main():
 parser=argparse.ArgumentParser();parser.add_argument('input',type=Path)
 parser.add_argument('--radius',type=int,default=4);parser.add_argument('--check-radius',type=int,default=5)
 parser.add_argument('--samples',type=int,default=128);parser.add_argument('--seed',type=int,default=1339)
 parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
 Z,a,b,points=load(args.input); theta=Theta(Z,a,b,args.radius)
 pairs=np.array(list(combinations_with_replacement(range(len(points)),2)),int)
 rng=np.random.default_rng(args.seed);rng.shuffle(pairs)
 train=pairs[:int(.8*len(pairs))];test=pairs[int(.8*len(pairs)):]
 if len(train)<243:raise SystemExit(f'need >=243 training pairs; found {len(train)}')
 t0=time.perf_counter()
 def matrix(rows):
  arr=np.array([theta.level3(points[i]+points[j]) for i,j in rows])
  scale=np.linalg.norm(arr,axis=1)
  if np.min(scale)==0:raise ValueError('zero row')
  return arr/scale[:,None]
 A=matrix(train);B=matrix(test)
 _,sing,Vh=np.linalg.svd(A,full_matrices=False);coeff=Vh[-1,:].conj()
 resid=abs(B@coeff)
 print('points',len(points),'training_pairs',len(train),'heldout_pairs',len(test))
 print('train_smallest_singular_values',sing[-5:])
 print('gap',sing[-2]/sing[-1],'train_residual',np.linalg.norm(A@coeff)/np.sqrt(len(A)))
 print('heldout_rms',np.sqrt(np.mean(resid**2)),'heldout_max',resid.max())
 print('fit_elapsed_seconds',time.perf_counter()-t0)
 reference=Theta(Z,a,b,args.check_radius)
 trunc=[]
 for i,j in test[:min(8,len(test))]:
  z=points[i]+points[j]; lhs=theta.level3(z);rhs=reference.level3(z)
  trunc.append(np.linalg.norm(lhs-rhs)/max(np.linalg.norm(rhs),1e-300))
 print('relative_basis_truncation_check',max(trunc))
 sampler=qmc.Sobol(d=10,scramble=True,seed=args.seed)
 coords=sampler.random_base2(int(np.ceil(np.log2(args.samples))))[:args.samples]
 nums=[];dens=[];times=time.perf_counter()
 for row in coords:
  z=row[:5]+Z@row[5:]
  p=theta.level3(z)@coeff; m=theta.level3(-z)@coeff; den=theta.level1(z)
  nums.append(2*np.log(abs(p))+2*np.log(abs(m)))
  dens.append(-12*np.log(abs(den)))
 nums=np.array(nums);dens=np.array(dens);tot=nums+dens
 elapsed=time.perf_counter()-times
 print('sampling_points',len(tot),'mean_ratio_arbitrary_scale',tot.mean(),'ratio_variance',tot.var(ddof=1))
 print('numerator_variance',nums.var(ddof=1),'denominator_variance',dens.var(ddof=1),'covariance',np.cov(nums,dens,ddof=1)[0,1])
 print('microseconds_per_point',elapsed/len(tot)*1e6)
 trunc_log=[]
 for row in coords[:min(8,len(coords))]:
  z=row[:5]+Z@row[5:]
  rp=reference.level3(z)@coeff;rm=reference.level3(-z)@coeff;rd=reference.level1(z)
  exact=2*np.log(abs(rp))+2*np.log(abs(rm))-12*np.log(abs(rd))
  trunc_log.append(exact-tot[len(trunc_log)])
 print('haar_log_truncation_max',max(abs(x) for x in trunc_log))
 print('seed',args.seed,'radius',args.radius,'check_radius',args.check_radius)
 args.output.parent.mkdir(parents=True,exist_ok=True)
 np.savez_compressed(args.output,coeff=coeff,singular_values=sing,training_pairs=train,heldout_pairs=test,heldout_abs=resid,numerator=nums,denominator=dens,ratio=tot)

if __name__=='__main__':main()
