\\ Run at repository root. The C1416 kernel counts all smooth parameters.
read("notes/C1416/bundle/common.gp");
default(nbthreads, 4);

atprime(p,dmax)=
{
  my(rows=familytraces(p,5,dmax,[1,5,7]),tr=vector(dmax,i,rows[3*i-1][6]),c=vector(11),P,h=p^3,R);
  if(kronecker(5,p)!=-1,error("nonsplit cusp required"));
  c[1]=1;
  for(k=1,dmax,
    c[k+1]=-sum(i=1,k,tr[i]*c[k-i+1])/k);
  if(dmax>=5 && c[6]!=0,error("middle coefficient"));
  if(dmax==6 && c[7]!=-h^2*c[5],error("holdout"));
  for(k=1,5,c[12-k]=-h^(2*(6-k))*c[k]);
  P=sum(i=0,10,c[i+1]*x^(10-i));
  R=P/(x^2-h^2);
  if(type(R)!="t_POL" || !subst(R,x,h) || !subst(R,x,-h),error("unit roots"));
  if(poldegree(gcd(R,lift(Mod(x,R)^5040)-h^5040))>0,error("cyclotomic root"));
  kv(Str("p",p),[rows,Vec(P),subst(deriv(P),x,h),factor(abs(subst(deriv(P),x,h)))[,1]~]);
}
jsonprint([atprime(17,4),atprime(23,4),atprime(7,6)]);
