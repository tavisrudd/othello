\\ Check the archive's marked sigma-orbits of places above 65731 (residue_markings.json) against Aut(M) from nfgaloisconj.
read("pol.gp"); read("orbits.gp");
nf = nfinit(pol); A = nfgaloisconj(nf); p = 65731;
ord(a)=my(b=a,k=1); while(b!=x, b=lift(subst(a,x,Mod(b,pol))); k++); k;
print("Aut orders ", vector(#A,i,ord(A[i])));
tau = [a | a<-A, ord(a)==2][1];
r = polrootsmod(pol,p); print("roots mod p: ", #r);
ok3 = 1; okall = 1;
foreach(orb, o, if(#o!=6, okall=0); for(k=1,6, if(lift(subst(tau,x,Mod(o[k],p)))!=o[(k+2)%6+1], ok3=0)); if(#Set(o)!=6 || #setminus(Set(o),Set(lift(r)))!=0, okall=0));
print("orbits are sets of 6 distinct roots: ", okall, "   tau(sigma^k v)=sigma^(k+3) v for all lines: ", ok3);
\\ also: some order-6 automorphism maps each listed place to the next one
s6 = [a | a<-A, ord(a)==6]; okg = vector(#s6, j, my(g=s6[j], f=1); foreach(orb, o, for(k=1,6, if(lift(subst(g,x,Mod(o[k],p)))!=o[k%6+1], f=0))); f);
print("order-6 automorphisms realizing place-shift k->k+1 on all lines: ", okg);
