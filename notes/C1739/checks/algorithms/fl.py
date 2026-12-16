# independent FLINT comparison through python-flint: whole-integer route + modular; parity only
import time
from flint import fmpq_poly, fmpq, fmpz, fmpz_poly
from math import factorial
def run(n,M):
    s=(0x9e3779b97f4a7c15%2**13)|1; b=[2**13+(i*s)%2**13 for i in range(n)]
    t=time.perf_counter()
    import flint
    ps=[sum(x**(2*k) for x in b) for k in range(M+1)]
    U=fmpq_poly([fmpq(1,factorial(j)**2) for j in range(M+1)]); flint.ctx.cap=M+1
    from flint import fmpq_series
    L=fmpq_series(U,M+1).log(); G=fmpq_series([L[k]*ps[k] for k in range(M+1)],M+1).exp(); A=[G[j]*factorial(j)**2 for j in range(M+1)]
    dt=time.perf_counter()-t
    h=0xcbf29ce484222325
    for a in A:
        a=int(a.p); bs=a.to_bytes(max(1,(a.bit_length()+7)//8),'little')
        for c in len(bs).to_bytes(8,'little')+bs: h=((h^c)*0x100000001b3)%2**64
    print(n,M,'%.4fs'%dt,'%016x'%h)
run(8,128);run(512,128)
