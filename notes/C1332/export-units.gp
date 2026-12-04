default(parisizemax,4000000000); default(parisize,500000000);
b=read("notes/C1332/work/bnf.txt"); nf=b.nf; a=nfgaloisconj(nf);
for(i=1,#a,if(Mod(subst(a[i],y,a[i]),nf.pol)!=Mod(y,nf.pol),s=a[i];break));
U=b.fu; C=matrix(#U,#U,i,j,bnfisunit(b,nfgaloisapply(nf,s,U[j]))[i]);
P=select(P->P.e*P.f==4,idealprimedec(nf,5))[1];
W=List(); for(k=2,3,V=lift(matker(Mod(C-k*matid(#U),5))); v=V[,1]; u=prod(i=1,#U,U[i]^v[i]); w=(C*v-k*v)/5; z=prod(i=1,#U,U[i]^w[i]); if(nfgaloisapply(nf,s,u)/u^k != z^5,z=-z); if(nfgaloisapply(nf,s,u)/u^k != z^5,error("eigen identity")); listput(W,[k,lift(u),lift(z)]));
out=fileopen("notes/C1332/unit-witnesses.gp","w"); filewrite(out,Str([nf.pol,s,Vec(W)])); fileclose(out); print("written two exact witnesses"); quit
