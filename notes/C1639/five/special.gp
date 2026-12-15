\\ Replay only the C1416 limiting fifth. Run from repository root.
read("notes/C1416/bundle/common.gp");
default(nbthreads, 2);
{
  my(rows=familytraces(5,5,4,[5]),tr=vector(4,i,rows[i][6]),c=vector(6),h=5^3,P);
  c[1]=1;
  for(k=1,4,c[k+1]=-sum(i=1,k,tr[i]*c[k-i+1])/k);
  if(!c[3] || c[4]!=-h*c[3] || c[5]!=-h^3*c[2],error("reciprocity"));
  c[6]=-h^5;
  P=sum(i=0,5,c[i+1]*x^(5-i));
  if(P!=(x-h)*(x^4+270*x^3+38050*x^2+270*h^2*x+h^4),error("factorization"));
  if(subst(deriv(P),x,h)!=h^2*7200*19,error("derivative"));
  jsonprint([kv("coefficients",c),kv("derivative",subst(deriv(P),x,h)),kv("rows",rows)]);
}
