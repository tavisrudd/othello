\\ Check coefficient extraction against the finite difference of a determinant.
read("trace-ideal.gp");

mixedDeterminant(multiplication, indices) = {
  my(e=#indices, value=0, M=multiplication);
  for(mask=1,2^e-1,
    my(I=select(i->bittest(mask,i-1),[1..e]), s=#I);
    value+=(-1)^(e-s)*matdet(sum(i=1,s,M[indices[I[i]]])));
  value
};
contentControl(pol) = {
  my(e=poldegree(pol), basis=vector(2*e-1,k,lift(Mod(x^(k-1),pol))));
  my(M=vector(e,k,matrix(e,e,i,j,polcoef(basis[k+j-1],i-1))), direct=0);
  forvec(indices=vector(e,i,[1,e]), direct=gcd(direct,mixedDeterminant(M,indices)),1);
  my(coefficients=polarizedContent(M));
  require(direct==coefficients,"coefficient extraction disagrees with mixed determinant");
  print(pol," content=",coefficients);
};
runContentControls() = {
  contentControl(x^4-4*x^2+2);
  contentControl(x^5+2);
  foreach(quartics,f,print(permanentContent(f)))
};
iferr(runContentControls(),e,print(e);quit(1));
quit;
