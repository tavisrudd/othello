\\ Independent of bnfinit, its units, and its class-group assumptions.
default(parisize,100000000);
w=read("notes/C1332/unit-witnesses.gp"); p=w[1]; s=Mod(w[2],p); nf=nfinit(p);
if(subst(p,y,s)!=0 || subst(lift(s),y,s)==Mod(y,p),error("automorphism order"));
P=select(P->P.e==2 && P.f==2,idealprimedec(nf,5))[1]; J=idealpow(nf,P,3);
for(j=1,2,k=w[3][j][1]; u=Mod(w[3][j][2],p); z=Mod(w[3][j][3],p); if(abs(norm(u))!=1 || denominator(nfalgtobasis(nf,u))!=1,error("unit")); if(subst(lift(u),y,s)/u^k!=z^5,error("eigenvector")); a=nfalgtobasis(nf,u^24-1); if(denominator(J^-1*a)==1,error("local row vanishes")); print("eigenvalue ",k,": exact unit and fifth-power identity; nonzero modulo P^3"));
print("independent witness checks passed"); quit
