\\ Exact residue-symbol certificate: no class group or bnf input.
default(parisizemax,4000000000);
{
b=nfinit(read("notes/C1332/character-polynomial.txt"));
u=read("notes/C1332/saturation-units.txt");
if(#u!=13,error("Expected unit rank 13"));
for(j=1,#u,if(denominator(nfalgtobasis(b,u[j]))!=1,error("Nonintegral unit"));if(abs(nfeltnorm(b,u[j]))!=1,error("Nonunit norm")));
R=matrix(0,#u);
forprime(q=11,2000,if(q%5!=1,next);ds=idealprimedec(b,q,1);for(i=1,#ds,pr=nfmodprinit(b,ds[i]);a=nfmodpr(b,u[1],pr);g=ffprimroot(a)^((q-1)/5);v=vector(#u,j,fflog(nfmodpr(b,u[j],pr)^((q-1)/5),g,5));S=matconcat([R;Mat(v)]);if(matrank(Mod(S,5))>matsize(R)[1],R=S;print("rank=",matsize(R)[1]," rational-prime=",q," prime-index=",i));if(matsize(R)[1]==#u,break(2))));
if(matsize(R)[1]!=13,error("Residue symbols did not certify saturation"));
print("unit-subgroup-index-prime-to-five=1");
}
quit
