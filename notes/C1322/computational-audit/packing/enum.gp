\\ Fresh full enumeration of {y in O_M : G(y) <= 707*2^20} with a relative-norm filter.
\\ G = round(2^20 T2) - 25 I recomputed in gram.gp; tau = unique involution of Aut(M) from nfgaloisconj.
read("pol.gp");
default(parisizemax, 8*10^9);
nf = nfinit(pol); zk = nf.zk;
A = nfgaloisconj(nf);
ord(a)=my(b=a,k=1); while(b!=x, b=lift(subst(a,x,Mod(b,pol))); k++); k;
inv = [a | a<-A, ord(a)==2]; if(#inv!=1, error("involutions ", #inv)); tau = inv[1];
G = readvec("Gvec.txt")[1]; U = qflllgram(G); if(abs(matdet(U))!=1, error("U")); Gl = U~*G*U;
B = 707*2^20;
\\ residue rows: two primes (not 65731) splitting completely, two tau-pairs each
P = [67033, 88607];  \\ test primes (not the archive prime 65731), checked to split completely
dz = lcm(apply(z->denominator(content(z)), zk));
foreach(P, p, if(#polrootsmod(pol,p)!=48 || dz%p==0, print("guard failed at prime ", p); quit(1)));
print("primes ", P, " split completely and do not divide the lcm of the zk denominators");
Ev = []; Pr = [];
{
for(t=1,2, my(p=P[t], r=polrootsmod(pol,p), used=List(), cnt=0);
  for(i=1,48, if(cnt==2, break); my(a=r[i], b=subst(tau,x,a));
    if(polcoef(lift(subst(pol,x,b)),0)!=0 && subst(pol,x,b)!=0, error("tau(root) not root"));
    if(b!=a && !setsearch(Set(Vec(used)),lift(a)), listput(used,lift(b)); listput(used,lift(a)); cnt++;
      Ev = concat(Ev, [vector(48,j, lift(subst(zk[j],x,a)))]); Ev = concat(Ev, [vector(48,j, lift(subst(zk[j],x,b)))]); Pr = concat(Pr,[p,p]))));
}
E = matconcat(Ev~)*U;
print("residue matrix ", matsize(E));
cnt = 0; surv = List();
t0 = getabstime();
forqfvec(v, Gl, B, cnt++; my(w = E*v, ok=1); forstep(k=1,7,2, if((w[k]*w[k+1]-1)%Pr[k], ok=0; break)); if(ok, listput(surv, v)));
print("forqfvec pairs (one per +-v) = ", cnt, " => vectors incl 0 and both signs = ", 2*cnt+1, "   ms ", getabstime()-t0);
print("survivors ", #surv);
foreach(Vec(surv), v, my(y=U*v, u=Mod(zk*y, pol), tu=Mod(subst(lift(u),x,tau),pol)); print("  u=", lift(u), "  u*tau(u)==1: ", u*tu==1, "  G=", qfeval(Gl,v)));
t0=getabstime(); c = qfminim(Gl, B, 0); print("qfminim count (both signs, excl 0) = ", c[1], "  ms ", getabstime()-t0);
print("DONE");
quit(0);
