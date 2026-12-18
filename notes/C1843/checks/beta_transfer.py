# Evaluate the transfer q(k) m2(k) = sum_i r_i(k) m0(k+i) at k = -1/2.
# E|T|^z has a simple pole at z=-1 with residue 2 f(0), so if q(-1/2) != 0 and the
# r_i are finite there, f_beta2(0) = r_0(-1/2)/q(-1/2) f_beta0(0)  (Carlson continuation).
import sys
exec(open('beta_moments.py').read())
def rr(x):                                   # rational reconstruction
    a,b,u,v=P,x%P,0,1
    while b*b*2>P: q=a//b;a,b,u,v=b,a-q*b,v,u-q*v
    return (b,v) if v>0 else (-b,-v)
for w in range(1,7):
    for deg in range(0,60):
        z=nullity([m2]+[sh(m0,i) for i in range(w)],deg)
        if z is None or z: break
    if z: break
print('w',w,'deg',deg,'nullity',z)
seqs=[m2]+[sh(m0,i) for i in range(w)]
rows=min(map(len,seqs))
M=nmod_mat([[pow(k,e,P)*s[k]%P for s in seqs for e in range(deg+1)] for k in range(rows)],P)
X,r=M.nullspace(); v=[int(X[i,0]) for i in range(M.ncols())]
def ev(i,k): return sum(v[i*(deg+1)+e]*pow(k,e,P) for e in range(deg+1))%P
h=P-inv(2); q=ev(0,h); rs=[P-ev(i+1,h) if ev(i+1,h) else 0 for i in range(w)]
print('q(-1/2)=0?',q==0,' r_i(-1/2)/q:',[rr(x*inv(q)%P) if q else x for x in rs])
def dev(i,k): return sum(e*v[i*(deg+1)+e]*pow(k,e-1,P) for e in range(1,deg+1))%P
if q==0 and w==2:
    dq=inv(dev(0,h)); a=(P-dev(1,h))*dq%P; b=(P-ev(2,h))*dq%P
    print('r0(-1/2)=0?',rs[0]==0,'a,b =',rr(a),rr(b))
    m1=lambda m:rr(m[1]); print('E T^2 (p3 on unit sphere): beta0',rr(m0[1]),'beta2',rr(m2[1]))
