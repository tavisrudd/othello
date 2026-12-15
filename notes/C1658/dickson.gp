\\ C1658. Models from the Dickson recurrence, plus direct point counts.
L=2; M=1;
for(i=2,8, [L,M]=[M,M-x*L]);
P=(1-M^2)/x;
D=P*(P+4*x^7);
R=x*(x+4)*(16*x^3+68*x^2+16*x+1);
E=(1-4*x)*D;
S=(4*x-27)*R;
p=5;
{
if(prod(i=1,4,poldisc([D,E,R,S][i]))%p==0,error("bad model"));
[d,e,r,s]=apply(f->hyperellcharpoly(Mod(1,p)*f),[D,E,R,S]);
if(d%r!=0 || e%s!=0 || d/r!=e/s,error("split mismatch"));
H=d/r;
if(poldegree(H)!=8 || !polisirreducible(H) || polcoef(H,7)==0,error("witness failed"));
print("p=",p," plus=",r," minus=",s);
print("std=",H," irreducible=",polisirreducible(H)," trace=",-polcoef(H,7));
}
\\ Independent reconstruction of H by brute-force counts. Both odd-degree
\\ models have one point at infinity. Evaluate D via the quotient map.
{
C=vector(4);
for(k=1,4,
  q=p^k;
  a=ffgen([p,k],'a);
  nd=q+1; nr=q+1;
  for(j=0,q-1,
    u=sum(i=0,k-1,((j\p^i)%p)*a^i);
    v=1-u;
    b=16*v^9+68*u^2*v^6+16*u^4*v^3+u^6;
    w=16*v*(v^3+4*u^2)*b;
    z=u*(u+4)*(16*u^3+68*u^2+16*u+1);
    nd+=if(w==0,0,if(issquare(w),1,-1));
    nr+=if(z==0,0,if(issquare(z),1,-1));
  );
  C[k]=nr-nd;
  print("q=",q," #D=",nd," #plus=",nr," stdPowerSum=",C[k]);
);
A=vector(5); A[1]=1;
for(k=1,4, A[k+1]=-sum(i=1,k,A[k-i+1]*C[i])/k);
T=sum(i=0,4,A[i+1]*x^(8-i))+sum(i=0,3,p^(4-i)*A[i+1]*x^i);
if(T!=H,error("independent check failed"));
print("direct reconstruction agrees");
}
quit;
