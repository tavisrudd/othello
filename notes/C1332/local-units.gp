default(parisizemax,4000000000); default(parisize,500000000);
b=read("notes/C1332/work/bnf.txt"); nf=b.nf;
print("prime-types=",apply(P->[P.e,P.f],idealprimedec(nf,5)));
a=nfgaloisconj(nf); print("automorphisms=",#a);
for(i=1,#a,if(Mod(subst(a[i],y,a[i]),nf.pol)!=Mod(y,nf.pol),s=a[i];break));
U=b.fu; C=matrix(#U,#U,i,j,bnfisunit(b,nfgaloisapply(nf,s,U[j]))[i]);
print("charpoly=",charpoly(C));
P=select(P->P.e*P.f==4,idealprimedec(nf,5))[1];
for(k=2,3,V=lift(matker(Mod(C-k*matid(#U),5))); print("eigenvalue=",k," dim=",matsize(V)[2]); for(j=1,matsize(V)[2],u=prod(i=1,#U,U[i]^V[i,j]); print("valuation=",nfeltval(nf,u^24-1,P))));
quit
