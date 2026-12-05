\\ Screen stated local prerequisites only; no line or graph evaluation.
read("notes/C1349/scan/model.gp");
modq(x,p)=Mod(numerator(x),p)/Mod(denominator(x),p);
regular(v,p) = {
 if(denominator(v)%p==0,return(0));
 my(x=modq(v,p));
 x!=0 && x!=1 && x!=5 && x!=-27
};
{
foreach([3/2,3],u,
 my(z=parameter(u),w=729/z,E=ellminimalmodel(curve(z)),N=ellglobalred(E)[1],hits=0);
 print("u=",u," z=",z," w=",w," N=",N," minimal=",E[1..5]);
 forprime(p=11,251,
  if(hits<2 && N%p && (p%7==2 || p%7==6) && regular(z,p) && regular(w,p) && kronecker(lift(modq(z,p)),p)==1,
   my(n=ellcard(ellinit(E,p)));
   if(valuation(n,7)==1,
    my(s=lift(sqrt(modq(z,p))),r=lift(27/Mod(s,p)));
    print(" graph-screen p=",p," #E=",n," z-markings=±",s," w-markings=±",r," p mod 7=",p%7); hits++;
   );
  );
 );
 if(hits<2,print(" only ",hits," eligible primes through 251"));
 if(u==3/2,
  print(" a17=",ellap(E,17)," a29=",ellap(E,29)," v29(minimal discriminant)=",valuation(E.disc,29));
 );
 forprime(p=11,251,
  if(N%p && p!=7,
   my(a=ellap(E,p), d=Mod(p,7), t=Mod(a,7), S=vector(6), f=Mod(1,7), M, matrixdet, x='x);
   S[1]=2; S[2]=t;
   for(k=2,5,S[k+1]=t*S[k]-d*S[k-1]);
   for(j=0,2,f*=1-d^(j-2)*S[6-2*j]+d);
   \\ Independent action of [[0,-p],[1,a]] on homogeneous quintics.
   M=matrix(6,6,row,col,polcoef((-d*x+t)^(col-1),6-row)/d^2);
   matrixdet=matdet(matid(6)-M);
   if(f!=matrixdet,error("symmetric-fifth determinant cross-check failed"));
   if(f!=0,print(" torsion-test p=",p," a_p=",a," det(1-F) mod 7=",lift(f));break);
  );
 );
);
}
quit;
